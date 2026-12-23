# Santa's Funniest Excuse for the Wrong Gift

A [make.fun](https://make.fun) bounty entry: one funny line in English,
Santa's excuse for delivering the wrong gift.

## The line

> I checked my list twice, but the elves checked it once — and they'd already started on the eggnog.

The joke riffs on Santa's signature habit — checking his list twice —
and the twist pays off in the last few words: the elves, who only checked
once, had already started on the eggnog. On-topic as Santa's excuse first,
a fast laugh second, and unmistakably Santa's cheerful, flustered voice.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt`, creating `/output` if needed. It is fully
deterministic: every run writes the exact same bytes.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
