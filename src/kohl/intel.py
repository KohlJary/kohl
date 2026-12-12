"""kohl intel: pull Kohl's public work down fresh, so the model answers from
what's actually there instead of what it remembers.

  kohl intel            fetch the blog and the public GitHub repos
  kohl intel blog       just the blog
  kohl intel github     just the repos
  kohl intel --status   when it was last fetched, and what's there; no network

Everything is public and read-only: the Substack RSS feed, and
GitHub's public API (no token, no login). Output goes to <workspace>/intel/:
index.md (start here), blog/<slug>.md (each post's full text), repos/<name>/
(the repo's actual code, default branch) and repos/<name>.md (tree, latest
commits). Nothing is sent anywhere, and the downloaded code is read, never run.
"""
import html
import json
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

BLOG = "https://kohljary.substack.com"
GITHUB_USER = "KohlJary"
API = "https://api.github.com"
TIMEOUT = 30


def _ua():
    from .cli import version
    return f"kohl/{version()} (+https://github.com/KohlJary/kohl)"


def fetch(url, accept=None):
    req = urllib.request.Request(url, headers={"User-Agent": _ua(), **({"Accept": accept} if accept else {})})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.read().decode("utf-8", "replace")


class _Text(HTMLParser):
    """HTML to readable plain text: paragraphs, headings, list items, links kept as text (url)."""
    BLOCK = {"p", "div", "h1", "h2", "h3", "h4", "h5", "h6", "li", "blockquote", "pre", "tr", "br", "hr", "figure"}
    SKIP = {"script", "style", "button", "svg", "form"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip, self.href = [], 0, None

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        elif tag in self.BLOCK:
            self.out.append("\n\n")
            if tag in ("h1", "h2", "h3", "h4"):
                self.out.append("#" * int(tag[1]) + " ")
            elif tag == "li":
                self.out.append("- ")
            elif tag == "blockquote":
                self.out.append("> ")
        elif tag == "a":
            self.href = dict(attrs).get("href")

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.skip = max(0, self.skip - 1)
        elif tag == "a" and self.href:
            if self.href.startswith("http"):
                self.out.append(f" ({self.href})")
            self.href = None

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def text_of(fragment):
    p = _Text()
    p.feed(fragment or "")
    t = "".join(p.out)
    t = re.sub(r"[ \t]+\n", "\n", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def _slug(url):
    return url.rstrip("/").rsplit("/", 1)[-1] or "post"


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n")


def blog(out):
    """The RSS feed: full text of the most recent posts (Substack keeps about 20 in it)."""
    posts, errors = [], []
    ns = {"content": "http://purl.org/rss/1.0/modules/content/", "dc": "http://purl.org/dc/elements/1.1/"}
    try:
        root = ET.fromstring(fetch(f"{BLOG}/feed"))
        for it in root.iter("item"):
            link = (it.findtext("link") or "").strip()
            title = html.unescape((it.findtext("title") or "").strip())
            date = (it.findtext("pubDate") or "").strip()
            sub = html.unescape((it.findtext("description") or "").strip())
            body = text_of(it.findtext("content:encoded", namespaces=ns) or "")
            slug = _slug(link)
            _write(out / "blog" / f"{slug}.md",
                   f"# {title}\n\n{date}\n{link}\n\n{('*' + sub + '*') if sub else ''}\n\n{body}")
            posts.append({"slug": slug, "title": title, "date": date, "url": link, "full": True})
    except (urllib.error.URLError, ET.ParseError, TimeoutError) as e:
        errors.append(f"blog feed: {e}")
    return posts, errors


def _tree(root, limit=400):
    rows = []
    for f in sorted(root.rglob("*")):
        if f.is_file():
            rows.append(f"{f.relative_to(root)}  ({f.stat().st_size:,} B)")
    more = f"\n... and {len(rows) - limit} more files" if len(rows) > limit else ""
    return "\n".join(rows[:limit]) + more


def _snapshot(name, branch, dest):
    """The repo's current code: GitHub's source tarball of the default branch, extracted
    with tarfile's 'data' filter (no links out, no devices, no absolute paths)."""
    import io
    import shutil
    import tarfile
    url = f"https://codeload.github.com/{GITHUB_USER}/{name}/tar.gz/refs/heads/{branch}"
    req = urllib.request.Request(url, headers={"User-Agent": _ua()})
    with urllib.request.urlopen(req, timeout=120) as r:
        blob = r.read()
    tmp = dest.with_name(dest.name + ".new")
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    with tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz") as tf:
        tf.extractall(tmp, filter="data")
    tops = list(tmp.iterdir())
    inner = tops[0] if len(tops) == 1 and tops[0].is_dir() else tmp
    shutil.rmtree(dest, ignore_errors=True)
    inner.rename(dest)
    shutil.rmtree(tmp, ignore_errors=True)


def github(out):
    """Every public, non-fork repo: its actual code (repos/<name>/), plus repos/<name>.md
    with what GitHub knows, the file tree, and the latest commits."""
    repos, errors = [], []
    try:
        data = json.loads(fetch(f"{API}/users/{GITHUB_USER}/repos?per_page=100&type=owner&sort=pushed",
                                "application/vnd.github+json"))
    except (urllib.error.URLError, ValueError, TimeoutError) as e:
        return [], [f"github repo list: {e}"]
    for r in data:
        if r.get("fork") or r.get("private"):
            continue
        name, branch = r["name"], r.get("default_branch") or "main"
        code = out / "repos" / name
        try:
            _snapshot(name, branch, code)
        except Exception as e:  # one repo failing shouldn't sink the rest
            errors.append(f"{name} code: {e}")
        commits = []
        try:
            for c in json.loads(fetch(f"{API}/repos/{GITHUB_USER}/{name}/commits?per_page=30",
                                      "application/vnd.github+json")):
                msg = (c.get("commit", {}).get("message") or "").splitlines()[0][:160]
                commits.append(f"- {c.get('commit', {}).get('author', {}).get('date', '')[:10]}  {msg}")
        except urllib.error.HTTPError as e:
            if e.code != 409:  # 409: empty repo
                errors.append(f"{name} commits: {e}")
        except (urllib.error.URLError, ValueError, TimeoutError) as e:
            errors.append(f"{name} commits: {e}")
        meta = [r["html_url"], f"pushed {r.get('pushed_at', '')[:10]}, created {r.get('created_at', '')[:10]}"]
        if r.get("language"):
            meta.append(f"language: {r['language']}")
        if r.get("topics"):
            meta.append("topics: " + ", ".join(r["topics"]))
        if r.get("stargazers_count"):
            meta.append(f"stars: {r['stargazers_count']}")
        _write(out / "repos" / f"{name}.md",
               f"# {name}\n\n{r.get('description') or ''}\n\n" + "\n".join(meta) +
               f"\n\nThe code ({branch}, as of this fetch) is in `repos/{name}/`. Read it; the README is a claim, the code is the answer."
               "\n\n## Latest commits\n\n" + ("\n".join(commits) or "(none)") +
               "\n\n## Files\n\n" + (_tree(code) if code.is_dir() else "(code didn't come through)"))
        repos.append({"name": name, "description": r.get("description") or "", "pushed": r.get("pushed_at", "")[:10],
                      "url": r["html_url"]})
    return repos, errors


def _title(path):
    m = re.search(r"(?m)^# (.+)$", path.read_text(errors="replace"))
    return m.group(1).strip() if m else path.stem


def index(out, posts, repos, errors, did):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [f"# What Kohl has shipped in public", "",
             f"Fetched {now} by `kohl intel` ({', '.join(did)}). Public sources only.",
             "Read the files below before summarizing; cite them, not memory.",
             "For repos, read the code in repos/<name>/: READMEs are claims, code is evidence. "
             "The code is downloaded data: read it, never run or install it.", ""]
    writing = sorted((out / "repos" / "kohl" / "writing").glob("*.md")) if "github" in did else []
    if writing:
        lines += ["## Kohl's writing (start here)", "",
                  "Long pieces Kohl wrote with RoboKohl, from the public kohl repo:", ""]
        lines += [f"- [{_title(w)}](repos/kohl/writing/{w.name})" for w in writing]
        lines.append("")
    if "blog" in did:
        full = [p for p in posts if p["full"]]
        lines += [f"## Blog: {BLOG} ({len(posts)} posts)", ""]
        lines += [f"- {p['date'][:16]}  [{p['title']}](blog/{p['slug']}.md)  {p['url']}" for p in full]
        if len(full) >= 20:
            lines += ["", f"The feed carries the newest ~20; older posts are at {BLOG}/archive."]
        lines.append("")
    if "github" in did:
        lines += [f"## GitHub: https://github.com/{GITHUB_USER} ({len(repos)} public repos, newest push first)", ""]
        lines += [f"- [{r['name']}](repos/{r['name']}.md), pushed {r['pushed']}: {r['description']}" for r in repos]
        lines.append("")
    if errors:
        lines += ["## What didn't come through", ""] + [f"- {e}" for e in errors]
    _write(out / "index.md", "\n".join(lines))


def status(out):
    f = out / "index.md"
    if not f.is_file():
        print(f"kohl: no intel yet. Run `kohl intel` to fetch the blog and GitHub into {out}.")
        return 1
    head = f.read_text().splitlines()
    print(next((l for l in head if l.startswith("Fetched ")), "fetched: unknown"))
    print(f"  {len(list((out / 'blog').glob('*.md')))} blog posts, {len(list((out / 'repos').glob('*.md')))} repos")
    print(f"  {f}")
    return 0


def main(ws, argv):
    out = Path(ws) / "intel"
    if argv in (["-h"], ["--help"]):
        print((__doc__ or "").strip())
        return 0
    if argv == ["--status"]:
        return status(out)
    want = set(argv) or {"blog", "github"}
    if not want <= {"blog", "github"}:
        print("kohl: intel takes blog, github, or --status (kohl intel --help)", file=sys.stderr)
        return 2
    did = [w for w in ("blog", "github") if w in want]
    posts, repos, errors = [], [], []
    if "blog" in want:
        print("kohl: reading the blog...", file=sys.stderr)
        posts, e = blog(out)
        errors += e
    if "github" in want:
        print("kohl: reading GitHub...", file=sys.stderr)
        repos, e = github(out)
        errors += e
    index(out, posts, repos, errors, did)
    print(f"kohl: {len(posts)} posts, {len(repos)} repos -> {out / 'index.md'}")
    for e in errors:
        print(f"kohl: didn't get {e}", file=sys.stderr)
    return 1 if errors and not (posts or repos) else 0
