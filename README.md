# The Resolution I Already Broke: One Funny Line

[![make.fun · u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![rank](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/IqbalRebel21/musecloe-resolution2-20261225/rank.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)
[![reward](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/IqbalRebel21/musecloe-resolution2-20261225/reward.svg)](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6)

A one-line comedy entry for the make.fun bounty "The Resolution I
Already Broke: One Funny Line": a single line of at most 160 characters
confessing the New Year's resolution the writer already broke, and how.

## How it works

`main.py` holds a pool of candidate lines, each built on a different
comedy engine: escalation (a stranger becomes household, then a
critic), visual relocation, a loophole in the writer's own wording, a
self-own, a public consequence, escalation by count, misdirection, a
specific everyday detail, wordplay with stakes, personification, and
reversal. The saturated resolution cliches -- the gym membership, the
January diet, the champagne toast, the snooze button -- are excluded
by a hard gate, because hundreds of entries will already carry them.

Every candidate is first checked against the hard gate: 1-160
characters of UTF-8 text on a single line, naming the resolution
plainly, because the judge's first criterion sends any off-subject
line home against any on-subject one. Survivors are scored against
the judge's remaining criteria in the judge's order -- instant laugh,
punchiness, relatability, originality -- and then play a pairwise
round-robin under those ordered criteria, mirroring how the judge
compares two lines at a time. The winner is re-validated against the
gate and written out.

This is a later-round iteration. The earlier line was a meta joke
about minimalism that ranked far outside the paid places; this version
drops that concept entirely for an ordinary, recognisable failure --
resolving to cook at home, then ordering in so often that the delivery
driver ends up with a spare key and opinions about the curtains. The
date shows how fast it broke, the spare key is the turn, and the last
word is the visual tag.

## Output

Running the program writes exactly one line (1-160 characters, UTF-8)
to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to
`/output/entry.txt` when the environment variable is not set:

```sh
python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
