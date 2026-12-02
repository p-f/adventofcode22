#!/bin/env python3

from collections import Counter

WAYPOINTS_LBL: str = "roygbv"
WAYPOINTS: dict[str, int] = {c: i for i, c in enumerate(WAYPOINTS_LBL)}
WNUM: int = len(WAYPOINTS)

def _read_input() -> str:
  with open("day02.input", "r") as handle:
    return handle.readline().strip()

def _part1(prog: str):
  pos: int = 0
  res: int = 0
  for p in prog:
    next = WAYPOINTS[p]
    res += (next + WNUM - pos) % WNUM or WNUM
    pos = next
  print("Part 1:", res, sep="\t")

def _part2(prog: str):
  freq: Counter[str] = Counter(prog)
  score: int = 0
  curr_idx: int = WAYPOINTS["r"]
  for _ in range(len(prog)):
    for next_idx in range(curr_idx + WNUM, curr_idx, -1):
      next_chr: str = WAYPOINTS_LBL[next_idx % WNUM]
      if freq[next_chr]:
          score += (next_idx - curr_idx) % WNUM or WNUM
          freq[next_chr] -= 1
          curr_idx = next_idx % WNUM
          break
    else:
      raise ValueError()
  print("Part 2:", score, sep="\t")


def main():
  prog: str = _read_input()
  _part1(prog)
  _part2(prog)

if __name__ == "__main__":
  main()