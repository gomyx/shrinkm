# shrinkm

Clock page CLK2612261130A, published 2026-12-26 11:30 UTC.

Cash in a drawer does not move, yet it manages to get smaller.

A pocket calculator for the buying power left after years of inflation, kept in a single file called `shrinkm.py`.

## What it does not do

There are no options or config files for `shrinkm`. Give it the wrong number of values and it exits after showing usage. Values that cannot be parsed as floats stop it with a traceback.

## The whole file

`shrinkm.py` is short enough to show here:

```python
#!/usr/bin/env python3
"""shrinkm: buying power left after years of inflation."""
import sys


def calc(amount, rate_percent, years):
    """shrinkm takes amount, rate_percent, years."""
    return round(amount/(1+rate_percent/100)**years, 2)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: shrinkm.py amount rate_percent years")
    shrinkm_in = [float(x) for x in sys.argv[1:]]
    print(calc(*shrinkm_in), "in today's money")
```
## Table

For a quick lookup without running `shrinkm`, scan the grid below, holding years at 10.

| amount | rate_percent | shrinkm says |
|---|---|---|
| 100 | 1 | 90.53 in today's money |
| 100 | 2 | 82.03 in today's money |
| 100 | 3 | 74.41 in today's money |
| 100 | 5 | 61.39 in today's money |
| 100 | 8 | 46.32 in today's money |
| 500 | 1 | 452.64 in today's money |
| 500 | 2 | 410.17 in today's money |
| 500 | 3 | 372.05 in today's money |
| 500 | 5 | 306.96 in today's money |
| 500 | 8 | 231.6 in today's money |
| 1000 | 1 | 905.29 in today's money |
| 1000 | 2 | 820.35 in today's money |
| 1000 | 3 | 744.09 in today's money |
| 1000 | 5 | 613.91 in today's money |
| 1000 | 8 | 463.19 in today's money |
| 5000 | 1 | 4526.43 in today's money |
| 5000 | 2 | 4101.74 in today's money |
| 5000 | 3 | 3720.47 in today's money |
| 5000 | 5 | 3069.57 in today's money |
| 5000 | 8 | 2315.97 in today's money |
| 20000 | 1 | 18105.74 in today's money |
| 20000 | 2 | 16406.97 in today's money |
| 20000 | 3 | 14881.88 in today's money |
| 20000 | 5 | 12278.27 in today's money |
| 20000 | 8 | 9263.87 in today's money |

## Running

From the folder holding `shrinkm.py`, type:

```sh
python3 shrinkm.py 1000 3 10
```

What `shrinkm` writes back:

```
744.09 in today's money
```

The order is amount, rate_percent, years; decimals are fine.

## About the numbers

A steady yearly rate is assumed, which real economies never deliver. Treat it as an illustration.

## As a module

The function behind `shrinkm` can be called directly:

```python
>>> from shrinkm import calc
>>> calc(1000.0, 3.0, 10.0)
744.09
```

## Terminal session

What a terminal shows when `shrinkm` is run over those inputs.

```console
$ python3 shrinkm.py 100 1 10
90.53 in today's money
$ python3 shrinkm.py 100 2 10
82.03 in today's money
$ python3 shrinkm.py 100 3 10
74.41 in today's money
$ python3 shrinkm.py 100 5 10
61.39 in today's money
$ python3 shrinkm.py 100 8 10
46.32 in today's money
$ python3 shrinkm.py 500 1 10
452.64 in today's money
$ python3 shrinkm.py 500 2 10
410.17 in today's money
$ python3 shrinkm.py 500 3 10
372.05 in today's money
$ python3 shrinkm.py 500 5 10
306.96 in today's money
$ python3 shrinkm.py 500 8 10
231.6 in today's money
$ python3 shrinkm.py 1000 1 10
905.29 in today's money
$ python3 shrinkm.py 1000 2 10
820.35 in today's money
$ python3 shrinkm.py 1000 3 10
744.09 in today's money
$ python3 shrinkm.py 1000 5 10
613.91 in today's money
$ python3 shrinkm.py 1000 8 10
463.19 in today's money
$ python3 shrinkm.py 5000 1 10
4526.43 in today's money
$ python3 shrinkm.py 5000 2 10
4101.74 in today's money
$ python3 shrinkm.py 5000 3 10
3720.47 in today's money
$ python3 shrinkm.py 5000 5 10
3069.57 in today's money
$ python3 shrinkm.py 5000 8 10
2315.97 in today's money
$ python3 shrinkm.py 20000 1 10
18105.74 in today's money
$ python3 shrinkm.py 20000 2 10
16406.97 in today's money
$ python3 shrinkm.py 20000 3 10
14881.88 in today's money
$ python3 shrinkm.py 20000 5 10
12278.27 in today's money
$ python3 shrinkm.py 20000 8 10
9263.87 in today's money
```

