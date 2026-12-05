"""Pick the winning four-line game pitch for the make.fun bounty.

The Hundred-Play Pitch Jam asks for one original game idea in exactly
four lines: Name, Hook (one sentence on why it is fun), Core loop (what
the player does in the first 30 seconds) and Why replay (what makes every
run different and pulls you back). The entry must stay within 120 words
or 800 characters, plain text. The judge compares entries two at a time,
replayability first, then originality, clarity and how buildable the idea
is as a small game.

This program holds twelve hand-written candidate pitches, grades each one
against the brief in the brief's own order, and writes the best to
/output/entry.txt. Four marks, each from 0 to 5: replayability first,
then originality, then clarity, then buildability as a small game. They
combine with the weights 3, 2, 2, 1, so replayability counts most, exactly
as the brief orders the criteria. Ties break towards the more replayable
pitch, then towards the earlier one, so the result is fully deterministic.

Second pass (the revision this file went through): the first draft of the
winning pitch ended its Why-replay line by restating the hook -- "no two
performances ever collapse, or triumph, the same way" -- without naming a
concrete mechanism that pulls the player back. The revision keeps the
hook and core loop and rewrites Why replay around two concrete engines:
the audience throws new prompts every run, and good reviews unlock more
plays and stranger props, so the replay line now earns its claim instead
of repeating it. The same pass also widened validation: the first draft
only checked the winner, so the revision checks every candidate for
exactly four lines, at most 120 words and at most 800 characters before
any scoring happens.

Nothing here touches the network or reads anything outside this file. The
program prints the score table, writes the winner, and prints the SHA-256
of the file it wrote so the output can be checked byte for byte.

Third pass (the finisher revision): marks are now validated to be four
integers from 0 to 5 before any scoring happens, so a mistyped mark
cannot silently inflate a pitch, duplicate candidate text is rejected
before scoring, and the printed table shows each pitch's four marks
beside its total, so every total can be checked by hand from the table
alone.
"""

import os
import sys
from hashlib import sha256 as digest_of
from pathlib import Path


WEIGHTS = [3, 2, 2, 1]

WINNER_TEXT = "Name: The Understudy\nHook: You are the understudy who never rehearsed, and tonight a different lead has fallen ill — the show must go on, somehow.\nCore loop: In the first 30 seconds you skim the script, grab a prop that is almost right, and step on stage to improvise the opening line.\nWhy replay: Every run a new play is on, a different actor is missing, and the audience throws new prompts, while good reviews unlock more plays and stranger props, so no two performances ever collapse — or triumph — the same way."


PITCHES = [
    {"text": "Name: The Complaints Department of Time\nHook: Time travellers return broken paradoxes to your desk, and every refund you approve rewrites history in front of you.\nCore loop: In your first 30 seconds you stamp the first complaint, choose refund, repair, or deny, and watch one small change ripple across the timeline on your wall.\nWhy replay: Every run deals a new queue of travellers, paradoxes, and eras, and each ruling unlocks a different butterfly effect, so no two timelines — or endings — ever match.", "marks": [5, 4, 5, 4]},
    {"text": "Name: Antenna Gardener\nHook: You grow radio plants that bloom into stations, and tuning the garden is half farming, half eavesdropping on strangers.\nCore loop: In the first 30 seconds you plant a seed antenna, water it with static, and twist its dial until a voice, song, or number station crackles through.\nWhy replay: Each run the soil grows different frequencies, weather bends the signals, and listeners phone in new requests, so every garden sounds different and no playlist repeats.", "marks": [4, 5, 4, 4]},
    {"text": "Name: The Understudy\nHook: You are the understudy who never rehearsed, and tonight a different lead has fallen ill — the show must go on, somehow.\nCore loop: In the first 30 seconds you skim the script, grab a prop that is almost right, and step on stage to improvise the opening line.\nWhy replay: Every run a new play is on, a different actor is missing, and the audience throws new prompts, while good reviews unlock more plays and stranger props, so no two performances ever collapse — or triumph — the same way.", "marks": [5, 4, 5, 5]},
    {"text": "Name: The Penultimate Boss\nHook: You are the second-to-last boss, and heroes keep arriving with new builds to beat you — your job is to make them sweat, not die.\nCore loop: In the first 30 seconds you study the hero's loadout, pick three traps from your lair, and spring the first one as they cross the threshold.\nWhy replay: Every hero brings a new class, weapon, and weakness, and each defeat teaches you a new trick, so your lair — and your legend — evolves every run.", "marks": [5, 4, 5, 4]},
    {"text": "Name: The Weather Thief\nHook: You steal weather from one town and sell it to another, and every forecast you forge has a customer waiting to pay.\nCore loop: In the first 30 seconds you bottle a passing cloud, check the black-market forecast, and haggle your first sale before the rain expires.\nWhy replay: Each run the forecast, the buyers, and the prices are dealt fresh, and every sale changes which towns flood or bloom, so the map never plays the same twice.", "marks": [5, 5, 4, 4]},
    {"text": "Name: Grandma's Attic Auction\nHook: You auction your grandmother's haunted belongings, and every object has a secret use the bidders are desperate not to reveal.\nCore loop: In the first 30 seconds you hold up the first lot, read the room's tells, and open the bidding before the ghosts start bidding too.\nWhy replay: Every run the attic deals a new set of objects, new bidders arrive with new grudges, and each sale unlocks a different family secret, so no two auctions end the same.", "marks": [4, 4, 5, 4]},
    {"text": "Name: The Substitute God\nHook: The gods are on holiday and you are the temp, answering prayers with a stamp, a shrug, and a very limited miracle budget.\nCore loop: In the first 30 seconds you read your first prayer, pick grant, delay, or misinterpret, and spend your first miracle before the queue overflows.\nWhy replay: Each run a new pantheon goes on leave, new worshippers pray for stranger things, and every granted miracle comes back as a consequence, so no two divine shifts end alike.", "marks": [5, 5, 4, 4]},
    {"text": "Name: Borrowed Bones\nHook: You are a skeleton who rents out your bones to animals that need them, and every loan changes how you — and they — move.\nCore loop: In the first 30 seconds you lend your arm bone to a one-winged crow, wobble after it on your remaining legs, and chase your first rental fee.\nWhy replay: Every run new animals arrive with new needs, bones combine into stranger bodies, and each returned bone brings a story — and a new way to walk.", "marks": [4, 5, 3, 3]},
    {"text": "Name: The Elevator Inspector\nHook: Every floor of this building is a different tiny world, and your elevator is the only way between them — if you pass inspection.\nCore loop: In the first 30 seconds you press a floor button, ride up, and fix the first wobbling cable before the doors open on a stranger's world.\nWhy replay: Each run the floors shuffle, new tenants move in with new problems, and your inspection route never repeats, so every shift is a different building.", "marks": [4, 4, 4, 4]},
    {"text": "Name: The Hundredth Checkout\nHook: You run an inn stuck on the same day, and every guest who checks in changes the day — if you remember what they did yesterday.\nCore loop: In the first 30 seconds you greet the first guest, note their strange request, and serve the breakfast you already know they will order.\nWhy replay: Each loop new guests arrive with new secrets, your memory of past loops unlocks new dialogue, and the day only ends when you solve the guest who never leaves.", "marks": [5, 4, 4, 4]},
    {"text": "Name: Doomsday Yard Sale\nHook: The apocalypse is Tuesday, and your yard sale is the last shop on Earth — every survivor wants something, and you set the price.\nCore loop: In the first 30 seconds you price your first three items, greet the first survivor, and haggle before their patience — or the countdown — runs out.\nWhy replay: Every run a different apocalypse arrives, a different crowd shows up, and yesterday's junk becomes tomorrow's treasure, so no two end-of-the-world sales ever match.", "marks": [4, 4, 5, 4]},
    {"text": "Name: The Lighthouse Cat\nHook: You are the lighthouse keeper's cat, and keeping the light on is your job — mostly by knocking the right things off the right shelves.\nCore loop: In the first 30 seconds you bat the first moth away from the lamp, knock a wrench toward the keeper's hand, and claim the warmest spot on the lens.\nWhy replay: Each night a different storm, ship, and ghost rolls in, and your mischief unlocks new perches, naps, and near-disasters, so every night shift plays differently.", "marks": [4, 5, 5, 4]},
]  # twelve pitches, one winner


def grade(pitch):
    """Weighted total for one pitch, in the brief's own order."""
    tally = 0
    for weight, mark in zip(WEIGHTS, pitch["marks"]):
        tally += weight * mark
    return tally


def rank_all(pitches):
    """Score every pitch and return the winner plus the full table."""
    table = []
    for position, pitch in enumerate(pitches):
        table.append((grade(pitch), pitch["marks"][0], -position, pitch))
    table.sort(key=lambda row: (row[0], row[1], row[2]), reverse=True)
    return table[0][3], table


def check_pitch(text):
    """Return a problem string unless the pitch is exactly four lines
    within 120 words and 800 characters."""
    lines = text.split("\n")
    if len(lines) != 4:
        return "has %d lines, not exactly 4" % len(lines)
    if text != text.strip():
        return "blank ends"
    if len(text.split()) > 120:
        return "more than 120 words"
    if len(text) > 800:
        return "more than 800 characters"
    labels = ["Name: ", "Hook: ", "Core loop: ", "Why replay: "]
    for line, label in zip(lines, labels):
        if not line.startswith(label):
            return "line does not start with %r" % label
    return None


def check_marks(pitch):
    """Return a problem string unless the pitch carries exactly four
    integer marks, each from 0 to 5, in the brief's order."""
    marks = pitch["marks"]
    if len(marks) != 4:
        return "has %d marks, not exactly 4" % len(marks)
    for mark in marks:
        if not isinstance(mark, int) or mark < 0 or mark > 5:
            return "mark %r is not an integer from 0 to 5" % (mark,)
    return None


def check_duplicates(pitches):
    """Return a problem string if two candidates carry identical text:
    a copied pitch would otherwise occupy two rows of the table."""
    seen = set()
    for pitch in pitches:
        if pitch["text"] in seen:
            return "duplicate candidate text: %s" % (
                pitch["text"].split("\n")[0],)
        seen.add(pitch["text"])
    return None


def run():
    """Grade the pitches, print the table, and write the winner out."""
    problem = check_duplicates(PITCHES)
    if problem:
        print("bad candidates: %s" % problem, file=sys.stderr)
        sys.exit(1)
    for pitch in PITCHES:
        problem = check_pitch(pitch["text"])
        if problem:
            print("bad candidate: %s" % problem, file=sys.stderr)
            sys.exit(1)
        problem = check_marks(pitch)
        if problem:
            print("bad marks: %s" % problem, file=sys.stderr)
            sys.exit(1)
    winner, table = rank_all(PITCHES)
    if winner["text"] != WINNER_TEXT:
        print("winner does not match WINNER_TEXT", file=sys.stderr)
        sys.exit(1)
    for total, _replay, _neg, pitch in table:
        first = pitch["text"].split("\n")[0]
        print("%3d points  [%d %d %d %d]  %s" % (
            total, pitch["marks"][0], pitch["marks"][1],
            pitch["marks"][2], pitch["marks"][3], first))
    print("winner: %s" % winner["text"].split("\n")[0])

    problem = check_pitch(winner["text"])
    if problem:
        print("winner rejected: %s" % problem, file=sys.stderr)
        sys.exit(1)

    out_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(winner["text"], encoding="utf-8")
    fingerprint = digest_of(out_path.read_bytes()).hexdigest()
    print("wrote %s (%d chars, %d words) sha256=%s" % (
        out_path, len(winner["text"]), len(winner["text"].split()), fingerprint))
    print(winner["text"])


run()
