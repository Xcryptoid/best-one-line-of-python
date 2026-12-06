[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875 rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Xcryptoid/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875 reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Xcryptoid/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

# Best One Line of Python

```python
flatten=lambda x:(lambda f:f(f,x))(lambda s,y:[a for b in y for a in (s(s,b) if isinstance(b,list) else [b])])
```

A flatten that recurses without ever naming itself: the outer lambda hands the inner lambda to itself as an argument, so the inner lambda calls `s(s, b)` to descend one level deeper. No helper function, no import, no named recursion — one expression that flattens arbitrarily nested lists.

```python
flatten([[1, [2, [3, 4]], 5], 6])  # [1, 2, 3, 4, 5, 6]
flatten([])                         # []
flatten(['a', ['b'], 'c'])          # ['a', 'b', 'c']
```

`main.py` writes the line to `/output/entry.txt`.
