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

C123: list[tuple[int, int]] = [
  (47,30,), (29,59,), (56,35,)
]
START: int = 2026

def part12():
  g: Graph = _read("day06.input")
  front: set[int] = {n for n in g if len(g[n]) < 4}
  seen: set[int] = set(front)
  while len(front) > 1:
    front = {n for s in front for n in g[s] if n not in seen}
    seen |= front
  print("Part 1:", next(iter(front)), sep="\t")
  dists: dict[int, int] = {START: 0}
  queue: list[int] = [START]
  while queue:
    curr_id: int = queue.pop(0)
    next_dist: int = dists[curr_id] + 1
    for out in g[curr_id]:
      if out not in dists or dists[out] > next_dist:
        queue.append(out)
        dists[out] = next_dist
  d123: list[int] = [dists[i] for i in (1, 2, 3,)]
  def _mntn(x: int, y: int, orig: tuple[int, int]) -> int:
    return abs(orig[0] - x) + abs(orig[1] - y)
  def _check_dists(x: int, y: int) -> bool:
    # print("Check", x, y, [_mntn(x, y, c) for c in C123])
    for d, c in zip(d123, C123):
      if _mntn(x, y, c) != d:
        return False
    print("Part 2: ", x, ",", y, sep="")
    return True
  print("Distances", d123)
  for i in range(3):
    if d123[i] == min(d123):
      orig_x, orig_y = C123[i]
      print("Origin", C123[i])
      dist = d123[i]
      for dx in range(-dist, dist + 1):
        dy: int = dist - abs(dx)
        assert abs(dx) + abs(dy) == dist
        _check_dists(orig_x + dx, orig_y + dy)
        _check_dists(orig_x + dx, orig_y - dy)


if __name__ == "__main__":
  part12()
