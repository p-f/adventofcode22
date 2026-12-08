#!/bin/env python3

from itertools import count

def _read(infile: str):
  with open(infile, "r") as handle:
    l = handle.readlines()
    return l[0].split()[1], int(l[1].split()[-1]), int(l[2].split()[-1])

def part1():
  seed, start, target_len = _read("day08.input")
  pw: str = seed
  for step in count(0):
    if len(pw) >= start + target_len:
      break
    pw += pw[step:step + step + 1][::-1]
  print("Part 1:", pw[start - 1:start + target_len - 1], sep="\t")

if __name__ == "__main__":
  part1()