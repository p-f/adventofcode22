from collections import defaultdict

type Graph = dict[int, set[int]]

def _read(infile: str) -> Graph:
  g: Graph = defaultdict(set)
  with open(infile, "r") as h:
    while l := h.readline():
      s, d = l.strip().split("-")
      s = int(s)
      for dd in d.split(","):
        dd = int(dd)
        g[s].add(dd)
        g[dd].add(s)
  return g


def part1():
  g: Graph = _read("day06.input")
  front: set[int] = {n for n in g if len(g[n]) < 4}
  seen: set[int] = set(front)
  while len(front) > 1:
    front = {n for s in front for n in g[s] if n not in seen}
    seen |= front
  print("Part 1:", next(iter(front)), sep="\t")


if __name__ == "__main__":
  part1()
