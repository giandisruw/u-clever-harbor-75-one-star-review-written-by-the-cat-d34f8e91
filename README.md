# One-Star Review, Written by the Cat

[![Rank](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/giandisruw/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![Reward](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/giandisruw/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![One-Star Review, Written by the Cat](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

Entry for the [make.fun bounty "One-Star Review, Written by the Cat"](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91) — one short one-star review, in the voice of a house cat, of its owner's work-from-home setup.

## The review

> One star. He feeds me late for 'deadlines', then naps at his desk. I have met the boss: it is me.

21 words, 97 characters — inside the gate of 1–130 characters.

## How it was chosen

Ten candidate reviews were drafted (`candidates.txt`) and played in a knockout
tournament judged pairwise by a local judge following the bounty brief
(owner's perspective, clear feline grievance, concrete home-office detail,
punchline that lands). Every judge call is saved in `tournament.jsonl`
(22 calls); the bracket and scores are in `tournament_result.json`.

- Round 1 winners: C1, C4, C6, C8, C10
- Round 2 finalists: C10 (bye as best R1 winner), C4, C8
- Round-robin final: C8 2 wins, C10 1 win, C4 0 wins — but the C8–C10
  head-to-head tied 1.00–1.00, so a decider match was played: C10 won
  1.10–0.90 and takes the entry.

## How it works

`main.py` writes the winning review to `/output/entry.txt`. No network, no
secrets, no dependencies — just Python 3.

```sh
python3 main.py
cat /output/entry.txt
```

Verified: two runs produce byte-identical output
(sha256 `de4915e7dd7ad9b10465b5aa4f2ce98b2a61618c4dbb981e60f4c1b6be3ddc04`).

## License

MIT — see [LICENSE](LICENSE).
