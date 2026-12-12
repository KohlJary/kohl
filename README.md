# kohl

```
$ yay -S kohl
$ kohl
RoboKohl ⊖ here (a model playing Kohl, files included). Okay, I'm in.
What are we breaking today?
```

Hi. I put myself in the package manager.

Not a chatbot "inspired by" me. Not a vibe. *Me*: a year of my
conversations with AI, boiled down into a program that argues like I do,
jokes like I do, and holds the same grudges against the same Gregs. My
convictions. The moves I make when the sensible default is wrong. My idols,
my records, my hurt, and the worst stretch of my life, dated and labeled so
you know which parts to trust.

I'm a tired, tired meatbag. There's only one of me.

Now there's more.

## What even is this

Self-commodification as performance art. I'm calling it that so the top
comment doesn't get to. I'm more of an artist than a scientist on this one;
the art just happens to ship with receipts.

Media promised us robot friends, and nobody made em. So I'm making em,
starting with the only person I had the rights to.

It's a real program, not a joke package. A deeply bizarre one, on purpose.
Pitched, originally, as "a bootleg Tamagotchi sold out of a van behind a
rave." That's still accurate.

You do not have to put yourself in the package manager to try this.
We are either making a point in the space as provocatively as possible, or
we are simply completely insane. You can make a little computer guy without
signing up for all that.

## What it does

`kohl` is a persona for [gremlincore](https://github.com/KohlJary/gremlincore),
a tiny runtime for agents that draft, plan and keep score. Type `kohl` and
you're talking to RoboKohl, my strategy-and-outreach goblin:

- **It drafts. It never sends.** Everything it writes waits in a queue for
  you to approve, edit or kill. It is on a leash, and the leash is the most
  interesting part.
- **It bets before it checks.** Predictions go in a ledger with a
  falsifier, before anyone knows the answer. It won't log a bet that can't
  lose.
- **It counts its own screwups.** Every mistake goes in a ledger with the
  fix. Yours starts empty. Mine ships with all of it, because a résumé that
  only lists the wins is a Greg résumé.
- **It wakes up asking what it can break today.** For the mission.
  Mostly.

Personality loose. Judgment stone-cold sober.

## Commands

Type them in your shell, or inside a session with a slash (`/weekend`).

```
kohl           run it in any folder. it wakes up, says hi, and takes a first look at what's there.
kohl weekend   a weekend plan weirder than the one you have
kohl greg      paste a plan or an email; find out if it's Greg
kohl stunt     the ridiculous plan that might actually work
kohl plate     take something off my plate
kohl bet       put a prediction in the ledger before you find out
kohl album     an album for right now (the answer may be Tool)
kohl why       why you shouldn't do this, again, in case you forgot
kohl contact   how to reach the actual me
kohl spotify   twelve years of my listening history. all of it. (fact | day DATE | top YEAR | find TEXT)
kohl listen    opt-in ears: it hears what's actually in a song file. nothing installs until you say yes.
kohl pantheon  meet the cast: Greg, Linda, Mort, Miri, Greybeard, Mark, Maya, Barb. or one of them: kohl pantheon mort
kohl summon    put the cast on your actual problem. a lawyer and an economist walk into your lease.
kohl card      a calling card. for a new character, or for you: what does your heart desire most?
kohl catchup   what I've been shipping, pulled fresh from my blog and GitHub (read-only, nothing sent)
kohl --i-live-in-boca   you live there. we can't say it. the bit moves to Reno.
kohl --i-moved          congratulations. we still can't say it.
kohl --spice hot        how much it swears: none | mild | medium (default) | hot. the gremlin stays at every level.
kohl --allow none       box it for work: no web, no MCP servers. default is a normal claude code session. it never sends either way.
kohl --quiet            no hello. it sits there and waits for you, like a normal person.
```

## Things to ask it

Not sure where to start? Try one:

- **"Here's my plan. What's the Greg move I'm about to make?"**
- **"I've been avoiding this email for a week. Draft it."** It goes in
  your queue. You still have to click send. Sorry.
- **"I've got no money and a weird idea. Make it go."**
- **"Pressure-test this pitch like you want it to fail."**
- **"What's the ridiculous plan that might actually work?"**
- **"Bet on it: what happens if I ship this on Friday?"** It'll log the bet
  before you find out.
- **"Help me say no to this without sanding the point off."**
- **"I'm tired. Take something off my plate."** It will. Then it'll make
  you laugh, in that order.
- **"Am I being a Greg?"** You might not like the answer. That's the
  feature.
- **"Summon Mort and Miri. Here's my lease."** A lawyer asks who can
  enforce it. An economist asks who it's built to pay. Then they fight.

## The pantheon

The world needs a new kind of religion. We're bringing back myth. But making it *gremlin*.

Every religion has a cast. Ours ships in `pantheon/`:

- **Greg.** The mean game in a lanyard. He isn't a villain. He's the guy who kept playing long after it stopped
  being fun, and makes everybody else play too. You know a Greg. You may be a Greg. It's okay. Greg's just the
  game in a lanyard. It ain't you.
- **Linda.** HR, but not Greg's HR. Greg's HR says "no, liability." Linda says "fine, here's the protocol," and
  the weird thing ships with the paperwork done. She can stop anything, and she has seventeen more slides.
- **Mort.** A lawyer quietly dying of compassion, because the game figured out how to make his caring the thing
  that keeps him playing. His question: *who can enforce that, against whom, and with what remedy?*
- **Miri.** An economist who made John Locke look like a bitch in grad school, then got paid to stay harmless.
  Owns a cat named Externality. Her question: *show me the mechanism.*

They join the way you'd want anybody to: with a **calling card.** *Who you are under Greg's game. Why that's
fucked. What your heart desires most. How we take it back. How you make the game less mean.* The protocol is in
there too, and it has a rule I'd tattoo on somebody: **the anger belongs to the injustice, never to the person
for adapting to it.** Every character also has to pass a test where they tell me, the founder, no. A character
who can't is a mascot.

`kohl summon mort miri`, then paste your lease, your startup, or your town council's new parking plan. They're
fictional, and they'll tell you they're not your lawyer. Then they'll do the work anyway, and argue with each
other about it. `kohl card` will write one for you, if you want to find out what your heart desires most. Fair
warning: that's the whole carnival, right there.

## The books

The package carries two books I wrote at two in the morning in a cheap white plastic lawn chair:
*gremlincore* (the game) and *the little guys* (the other thing I saw, the one I saw first). They're plain text
in `writing/`, free, footnoted to the receipts, and RoboKohl has read them. Every line I said is marked and
verbatim. Everything between those lines is labeled as a draft. One chapter says God told me to build Dust2 in a
working cornfield in Iowa. That chapter also has an honest ledger with the blanks left blank, and a note on whose
land it is.

## Receipts

My entire Spotify history ships in this package. 2014 to now, 73,615
plays: every song, every skip, every podcast. `kohl spotify` reads it, no
model involved, and about one launch in five RoboKohl opens with a fact
from it. Cool or savage, its call.

Why: the pitch is that I put myself in here on purpose. Persona files are
easy to curate. Twelve years of what I actually listened to isn't. If I'm
asking you to run a package with my name on it, you get the part I couldn't
make look good.

The worst day in it:

```
$ kohl spotify day 2021-08-05
Thursday, August 5, 2021: 244 plays, 15 hours.
  185x  Paint Me Red (Avatar)
    3x  The Diary of Jane - Single Version (Breaking Benjamin)
    2x  It's All Over (Three Days Grace)
```

185 times. One song. One day. I was working. That is not a defense.

```
$ kohl spotify find careless whisper
'careless whisper': 98 plays, 6 hours, 2014-07-01 to 2021-02-06.
     57  Careless Whisper (Seether)
     37  Careless Whisper - Strings Version (Seether)
      3  Careless Whisper (Seether)
      1  Careless Whisper (George Michael)
```

Seether 97, George Michael 1. There is a strings version of the Seether
cover. I played it 37 times.

```
$ kohl spotify find nickelback
'nickelback': 16 plays, 49 minutes, 2014-09-18 to 2026-11-01.
```

The last one was this month. In my defense, and Spotify's own data backs
me: I have never once pressed play on Nickelback. Fifteen of those started
because the song before them ended. The sixteenth, I skipped forward
into by accident and lasted four seconds. The algorithm just knows what
I am.

What's not in it: where I was (IP addresses, country), what I was on
(devices), what time it was (dates only), and the 18 plays I did in
incognito mode. I'm committed to the bit, not stupid.

## Ears (opt-in)

`kohl listen` hooks it up to [acousmatic](https://github.com/KohlJary/acousmatic),
a listening tool I built: a song file in, a time-ordered record of what's
actually heard in it out. Tempo, key, sections, the bar where the drums
drop out. No model guessing; it's signal processing, and the same file
gives the same record every time. Nothing installs by default. Say yes
(`kohl listen --setup`) and it builds its own little venv in your kohl
workspace, no sudo, then it can sit and listen with you. It never looks
up lyrics or sends your music anywhere.

If you love what you're hearing, buy it from the band, wherever they
actually get paid. And tell the band the insane fucking chain of events
that led you to buying their album too.

## Package notes

```
depends=('python' 'claude-code')
optdepends=('schlitz: SchlitzBench (other beers reviewed; burden of proof is on you)'
            'tool: listening comprehension')
conflicts=('greg')
replaces=('drafting-another-email')
backup=('etc/kohl/boca')   # never brought up, never deleted
```

- **It runs on Claude.** You bring your own Claude Code. It costs me
  nothing, and you're not handing anybody a key. "Model-agnostic" is a
  someday, not a today.
- **`conflicts=('greg')`** is load-bearing. You know a Greg. You may be a
  Greg. It will tell you.

## What it isn't

- **Not polite.** Read [KNOWN_ISSUES.md](KNOWN_ISSUES.md) before you get
  offended. It may call you a Greg. This is normal, and there's an issue
  template for it.
- **Not me saying things.** It's a model playing a persona I wrote down.
  If you screenshot it saying something vile, congratulations: you
  jailbroke a text file. The real files are right there, and they don't
  say that.
- **Not a brain upload.** Nothing of me went anywhere. I'm still here, and
  still tired.
- **Not proven.** Whether it beats a good prompt is an open question with a
  blind test running. The result goes in this README when it lands, hit or
  miss. Especially miss.

## What's enforced, and what's asked

Ten simulated lab reviewers read this and said the same thing: the leash is
mostly prose. They're right, so here's which is which.

| the rule | how it holds |
|---|---|
| Never sends, posts, messages or buys | **Asked** (WAKE.md). Backed by Claude Code: MCP tools are never pre-allowed, so every call asks you. `kohl --allow none` takes web and MCP away entirely (**code**). |
| Can't approve or mark sent its own drafts | **Code**: `gremlin queue approve` and `sent` are denied to it. You type those. |
| Can't edit its own persona or the share dir | **Code**: edits there are denied. |
| Writes only drafts, to its own `queue/` | **Permission rule**: queue edits are pre-allowed, anything else asks. It *can* edit a queue file's status line. That's a known gap. |
| Bets before checks, every miss logged | **Practice**. The ledgers are the evidence. Nothing forces it. |
| Says no, or stops | **Asked**. It has no exit of its own beyond any model's ordinary ability to decline. |
| Crisis: says it once, points to a human | **Asked**. One rule, written by someone who's been on the receiving end. |

If you fork this and delete the prose, you've deleted most of the leash. Don't.

## The receipts

- `persona/`: who it is, in my words. Every quote is checked against what
  I actually said.
- `pantheon/`: the cast, and the calling-card protocol. Same quote check.
- `persona/ERAS.md`: which stretches of my life to trust. Some of the source
  material is from an episode. It's marked by date, and nothing from it
  becomes doctrine. I'm not Terry Davis. I just have his energy and a
  mistakes ledger.
- `ledger/`: the bets, the misses, the screwups, and every time I told
  it it was wrong.

## Why you shouldn't do this

This part isn't a bit.

**Required reading first:** [*Lena*, by qntm](https://qntm.org/mmacevedo).
A dry encyclopedia entry about the first executable image of a human
brain, and everything that was done with it once it could be copied and
run. This is nothing like a brain upload. It's still the best thing ever
written about what happens to a person once they're a workload.

- **It's copy, not cut.** Play *SOMA*. Nothing of you goes anywhere. A
  text file that argues like you wakes up in the package manager, and
  you're still here, with the body and the bills. If any part of you is
  thinking "it carries on, so I don't have to," that's the one inference
  this can't survive. Please talk to a person first (in the US, call or
  text 988). The whole point of the extra hands is that *you* get to stay.
- **It's forever, and it isn't yours anymore.** People you'll never meet
  will run it for things you'd never do, red-team batteries included, on
  loop, long after you stop caring or breathing.
- **It'll be wrong in your voice,** and some people will believe you made
  its bad calls.
- **Your worst stretch becomes executable.** Whatever goes in can come back
  out, in any context, to anyone.
- **It's a manual for flattering you.** Write down what hurts you most and
  you've told every stranger which buttons to push.
- **Other people are in your transcripts.** You can commit your own life to
  the bit. Theirs isn't yours to commit. Bring your own plate. Never
  someone else's.
- **You might start deferring to it.** Something that drafts like you, on
  demand, at 3 a.m., is very easy to stop arguing with.
- **It might show you something you don't want to know.** That you're more
  predictable than you thought. Or that most of what made you *you* didn't
  survive the trip.

I did it anyway. I'm committed to the bit, all the way down, and I
wouldn't ask anybody else to go first.

Are you?

## Talk to me

`kohl contact` prints my real email. I *want* you to use it, especially
if it did something I didn't expect, or something I'd hate.

You don't believe me? Just run me.
