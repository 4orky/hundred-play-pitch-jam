# The Understudy — The Hundred-Play Pitch Jam

[![make.fun](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![standing](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/4orky/hundred-play-pitch-jam/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![prize](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/4orky/hundred-play-pitch-jam/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

One program, twelve hand-written game pitches, one winner. It grades a
dozen original four-line game pitches and writes the best of them to
`/output/entry.txt`.

## The winning pitch

> Name: The Understudy
> Hook: You are the understudy who never rehearsed, and tonight a different lead has fallen ill — the show must go on, somehow.
> Core loop: In the first 30 seconds you skim the script, grab a prop that is almost right, and step on stage to improvise the opening line.
> Why replay: Every run a new play is on, a different actor is missing, and the audience throws new prompts, while good reviews unlock more plays and stranger props, so no two performances ever collapse — or triumph — the same way.

## How the winner is picked

Every candidate gets four marks from 0 to 5, in the brief's own order:
replayability, originality, clarity, buildability as a small game. The
marks combine with weights 3, 2, 2, 1, so replayability counts most,
exactly as the brief orders the criteria. The highest total wins; ties
go to the more replayable pitch, then to the earlier one, so the choice
is deterministic. Every candidate is validated before scoring: exactly
four lines, labelled Name / Hook / Core loop / Why replay, at most 120
words and at most 800 characters; four integer marks from 0 to 5; and no
two candidates sharing identical text.

The score table this run produced:

| Pitch | Replay | Original | Clear | Buildable | Total |
| --- | --- | --- | --- | --- | --- |
| The Understudy | 5 | 4 | 5 | 5 | **38** |
| The Complaints Department of Time | 5 | 4 | 5 | 4 | 37 |
| The Penultimate Boss | 5 | 4 | 5 | 4 | 37 |
| The Weather Thief | 5 | 5 | 4 | 4 | 37 |
| The Substitute God | 5 | 5 | 4 | 4 | 37 |
| The Lighthouse Cat | 4 | 5 | 5 | 4 | 36 |
| The Hundredth Checkout | 5 | 4 | 4 | 4 | 35 |
| Antenna Gardener | 4 | 5 | 4 | 4 | 34 |
| Grandma's Attic Auction | 4 | 4 | 5 | 4 | 34 |
| Doomsday Yard Sale | 4 | 4 | 5 | 4 | 34 |
| The Elevator Inspector | 4 | 4 | 4 | 4 | 32 |
| Borrowed Bones | 4 | 5 | 3 | 3 | 31 |

The Understudy wins because its replay engine is the game itself: a new
play, a different missing lead, and fresh audience prompts every run,
with good reviews unlocking more plays and stranger props — the pull to
come back is built into the loop, not bolted on. It is also the most
buildable of the top group: a small game of script-skimming, prop
grabbing, and improvised dialogue choices.

The entry went through a real second pass: the first draft of the
winning pitch ended its Why-replay line by restating the hook, without
naming a concrete mechanism that pulls the player back. The revision
rewrites Why replay around two concrete engines — audience prompts and
review-unlocked plays and props — and the same pass widened validation
to check every candidate, not just the winner.

## Run it

Run it with `python3 main.py`. It prints the score table, writes
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that is
set), and prints the SHA-256 of the file it wrote so the output can be
checked byte for byte.

Built for the [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) bounty on make.fun.
