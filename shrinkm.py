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
