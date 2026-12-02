#!/bin/env python3

WAYPOINTS: dict[str, int] = {c: i for i, c in enumerate("roygbv")}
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
  pass

def main():
  prog: str = _read_input()
  _part1(prog)

if __name__ == "__main__":
  main()