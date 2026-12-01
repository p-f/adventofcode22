#!/bin/env python3

from collections import Counter
from functools import reduce
from operator import itemgetter, mul
from heapq import nsmallest

def _read_input():
  with open("day01.input", "r") as f:
    return map(int, f.readlines())


def part12():
  freq: Counter[int] = Counter(_read_input())
  print("Part 1: ", reduce(mul, map(itemgetter(0), freq.most_common(3))))
  smallest3: list[tuple[int, int]] = nsmallest(3, ((f, id,) for (id, f,) in freq.items()))
  print("Part 2: ", reduce(mul, map(itemgetter(1), smallest3)))

if __name__ == "__main__":
  part12()