#!/bin/env python3

from collections import Counter
from functools import reduce
from operator import itemgetter, mul

def _read_input():
  with open("day01.input", "r") as f:
    return map(int, f.readlines())


def part1():
  freq: Counter[int] = Counter(_read_input())
  print("Part 1: ", reduce(mul, map(itemgetter(0), freq.most_common(3))))

if __name__ == "__main__":
  part1()