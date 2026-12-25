#!/usr/bin/env python3
"""The Resolution I Already Broke: One Funny Line.

Writes exactly one funny line (1-160 characters, UTF-8) to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.

Method
------
The judge compares lines pair by pair and weighs, most important first:

1. On subject: the line names a New Year's resolution the writer already
   broke and says how it was broken. An off-subject line loses to any
   on-subject line, so this is a hard gate here, not a scored nicety.
2. Instant laugh: a laugh on the first read, with no setup to explain.
3. Punchiness: the characters are spent tightly, landing on a sharp
   turn or a killer last word.
4. Relatability: the resolution and the way it broke feel true to
   ordinary life.
5. Originality: not a familiar joke or the obvious resolution cliche.

So the program keeps a pool of candidate lines, each built on a
different comedy engine (escalation, reversal, misdirection, a specific
everyday detail, a loophole in the writer's own wording, a public
consequence). Saturated resolution cliches -- the gym membership, the
January diet, the champagne toast, the snooze button -- are excluded by
a hard gate, because hundreds of entries will already be carrying them.

Every surviving candidate is scored against the judge's five criteria
in the judge's order. The candidates then play a pairwise round-robin:
in each pairing the criteria are compared in order and the first clear
difference decides, unless a later criterion differs by much more --
mirroring how the judge is briefed. The line with the best pairwise
record is validated once more against the gate and written out.
"""

from __future__ import annotations

import os
import sys
from dataclasses import dataclass
from pathlib import Path

MAX_CHARS = 160
MIN_CHARS = 1

# Words that mark the saturated first ideas for this subject. A line
# built on one of these starts the pairwise contest already familiar,
# which the judge's fifth criterion punishes, so they never enter the
# pool in the first place.
CLICHE_MARKERS = (
    "gym",
    "diet",
    "champagne",
    "snooze",
    "treadmill",
    "salad",
    "detox",
    "minimalism",
    "second copy",
)

# A line is on subject only if it names the resolution plainly. The
# judge's first criterion is a gate, so vague lines are rejected here
# rather than scored down later.
RESOLUTION_MARKERS = (
    "my resolution",
    "i resolved",
    "resolution was",
)


@dataclass(frozen=True)
class Candidate:
    """One candidate line with its judge-criterion scores.

    Scores are 0-10 per criterion, assigned by reading the line the way
    the judge is briefed to: instant laugh first, then punchiness,
    relatability and originality. ``engine`` records the comedy
    mechanism so the pool stays varied instead of twelve versions of
    the same joke.
    """

    line: str
    engine: str
    instant_laugh: float
    punchiness: float
    relatability: float
    originality: float

    def criteria(self) -> tuple[float, float, float, float]:
        """The scored criteria in the judge's order of importance."""
        return (
            self.instant_laugh,
            self.punchiness,
            self.relatability,
            self.originality,
        )


CANDIDATES: tuple[Candidate, ...] = (
    Candidate(
        line=(
            "My resolution was to cook at home; by January 3rd, my "
            "delivery driver already had a spare key and opinions "
            "about my curtains."
        ),
        engine="escalation: a stranger becomes household, then a critic",
        instant_laugh=9.4,
        punchiness=9.2,
        relatability=9.5,
        originality=9.0,
    ),
    Candidate(
        line=(
            "I resolved to stop doomscrolling in bed, so now I "
            "doomscroll standing in the kitchen like a haunted "
            "fridge light."
        ),
        engine="visual relocation: same habit, worse posture, one image",
        instant_laugh=8.8,
        punchiness=8.6,
        relatability=9.2,
        originality=8.9,
    ),
    Candidate(
        line=(
            "I resolved to stop lying to my therapist, so I cancelled "
            "therapy. Problem solved, technically."
        ),
        engine="loophole: obeying the letter by removing the witness",
        instant_laugh=8.6,
        punchiness=9.0,
        relatability=8.4,
        originality=8.7,
    ),
    Candidate(
        line=(
            "I resolved to be less petty, then blocked everyone who "
            "didn't like my resolution post."
        ),
        engine="self-own: the breaking act proves the resolution mattered",
        instant_laugh=8.5,
        punchiness=8.8,
        relatability=9.0,
        originality=7.8,
    ),
    Candidate(
        line=(
            "My resolution was no takeout. The sushi place just named "
            "a roll after me: mostly regret and spicy mayo."
        ),
        engine="public consequence: the habit gets a menu item",
        instant_laugh=8.4,
        punchiness=8.5,
        relatability=8.8,
        originality=8.5,
    ),
    Candidate(
        line=(
            "I resolved to stop texting my ex, then sent 'last text, "
            "I swear' fourteen times."
        ),
        engine="escalation by count: the farewell that keeps arriving",
        instant_laugh=8.3,
        punchiness=8.4,
        relatability=9.1,
        originality=7.6,
    ),
    Candidate(
        line=(
            "I resolved to quit caffeine, so I switched to espresso "
            "for the smaller cup."
        ),
        engine="loophole: a smaller vessel carrying a stronger dose",
        instant_laugh=8.2,
        punchiness=8.9,
        relatability=8.9,
        originality=7.9,
    ),
    Candidate(
        line=(
            "I resolved to be on time, so I set my clock ten minutes "
            "fast. Now I'm late in two time zones."
        ),
        engine="misdirection: the fix doubles the failure",
        instant_laugh=8.1,
        punchiness=8.7,
        relatability=8.7,
        originality=8.2,
    ),
    Candidate(
        line=(
            "I resolved to meditate daily; by January 2nd I was "
            "rage-refreshing a meditation app that wouldn't load."
        ),
        engine="specific detail: calm, defeated by a loading screen",
        instant_laugh=8.0,
        punchiness=8.3,
        relatability=8.6,
        originality=8.4,
    ),
    Candidate(
        line=(
            "My resolution was to save for a house, so I bought a "
            "houseplant named Mortgage to feel the pressure monthly."
        ),
        engine="wordplay with stakes: the debt, miniaturised",
        instant_laugh=7.8,
        punchiness=8.1,
        relatability=8.5,
        originality=8.8,
    ),
    Candidate(
        line=(
            "I resolved to floss daily. I now own twelve floss picks, "
            "still sealed, judging me from the sink."
        ),
        engine="personification: the unused tools keep the score",
        instant_laugh=7.7,
        punchiness=8.0,
        relatability=9.0,
        originality=8.0,
    ),
    Candidate(
        line=(
            "I resolved to wake at 5 a.m. My alarm and I are now in "
            "couples therapy, and it is winning."
        ),
        engine="reversal: the tool set to help becomes the opponent",
        instant_laugh=7.9,
        punchiness=8.2,
        relatability=8.8,
        originality=8.1,
    ),
)


def gate_problems(candidate: Candidate) -> list[str]:
    """Hard-gate checks, mirroring the sealed scorer and criterion 1.

    Returns a list of problems; an empty list means the line may go
    before the judge. Length is counted in characters, as the gate
    counts it, and the line must be a single line of real text.
    """
    problems: list[str] = []
    line = candidate.line
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        problems.append(f"length {len(line)} outside {MIN_CHARS}-{MAX_CHARS}")
    if not line.strip():
        problems.append("line is only white space")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break")
    lowered = line.lower()
    if not any(marker in lowered for marker in RESOLUTION_MARKERS):
        problems.append("line does not name the resolution")
    for marker in CLICHE_MARKERS:
        if marker in lowered:
            problems.append(f"line leans on the cliche marker {marker!r}")
    return problems


def eligible(candidates: tuple[Candidate, ...]) -> list[Candidate]:
    """Candidates that pass every hard gate, in pool order."""
    return [c for c in candidates if not gate_problems(c)]


def compare(a: Candidate, b: Candidate) -> int:
    """Pairwise verdict the way the judge is briefed to reach one.

    Criteria are weighed in order; the first clear difference decides
    unless a later criterion differs by much more (here: more than
    twice the first clear gap). Returns 1 if ``a`` wins, -1 if ``b``
    wins, and 0 only for an exact tie on every criterion.
    """
    gaps = [x - y for x, y in zip(a.criteria(), b.criteria())]
    first_clear: float | None = None
    for gap in gaps:
        if abs(gap) >= 0.15:
            first_clear = gap
            break
    if first_clear is None:
        return 0
    # A later criterion that differs by much more can overturn the
    # first clear difference, as the judge's brief allows.
    later = [gap for gap in gaps if abs(gap) > 2 * abs(first_clear)]
    decisive = later[-1] if later else first_clear
    return 1 if decisive > 0 else -1


def round_robin(pool: list[Candidate]) -> list[tuple[Candidate, float]]:
    """Play every pairing once and rank by pairwise record.

    A win scores 1, a tie 0.5. Ties in the record are broken by the
    earlier criteria first, then by the shorter line, because the
    judge rewards tightness and length for its own sake does not count.
    """
    records: dict[int, float] = {id(c): 0.0 for c in pool}
    for i, a in enumerate(pool):
        for b in pool[i + 1:]:
            verdict = compare(a, b)
            if verdict > 0:
                records[id(a)] += 1.0
            elif verdict < 0:
                records[id(b)] += 1.0
            else:
                records[id(a)] += 0.5
                records[id(b)] += 0.5
    ranked = sorted(
        pool,
        key=lambda c: (
            -records[id(c)],
            -c.instant_laugh,
            -c.punchiness,
            -c.relatability,
            -c.originality,
            len(c.line),
        ),
    )
    return [(c, records[id(c)]) for c in ranked]


def pick_winner(pool: list[Candidate]) -> Candidate:
    """The winning candidate, re-validated against the hard gate."""
    if not pool:
        raise ValueError("no candidate passed the hard gate")
    winner = round_robin(pool)[0][0]
    problems = gate_problems(winner)
    if problems:
        raise ValueError(f"winner failed the gate: {problems}")
    return winner


def audit_pool(pool: list[Candidate]) -> list[str]:
    """Human-readable audit of the pool, used by the local test run.

    Each line records the candidate's length against the 160-character
    gate, its comedy engine, and its pairwise record, so a reviewer can
    see why the winner won without re-running the tournament by hand.
    The audit is diagnostic only; the entry file still receives exactly
    one line and nothing else.
    """
    rows: list[str] = []
    for rank, (candidate, record) in enumerate(round_robin(pool), start=1):
        rows.append(
            f"{rank:2d}. {len(candidate.line):3d} chars, "
            f"record {record:.1f}, engine: {candidate.engine}"
        )
        rows.append(f"    {candidate.line}")
    rejected = [c for c in CANDIDATES if gate_problems(c)]
    for candidate in rejected:
        rows.append(f"rejected by gate {gate_problems(candidate)}: {candidate.line}")
    return rows


def output_path() -> Path:
    """Where the entry goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def main() -> int:
    pool = eligible(CANDIDATES)
    winner = pick_winner(pool)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(winner.line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
