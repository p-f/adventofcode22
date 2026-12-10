from enum import Enum
from itertools import product
import sys

type Field = list[list[str]]

def _read(path: str) -> Field:
  with open(path, "r") as handle:
    return [list(l.strip()) for l in handle.readlines()]

class Dir(Enum):
  TOP = (-1, 0)
  BOTTOM = (1, 0)
  LEFT = (0, -1)
  RIGHT = (0, 1)

  def __neg__(self):
    match self:
      case Dir.TOP:
        return Dir.BOTTOM
      case Dir.BOTTOM:
        return Dir.TOP
      case Dir.LEFT:
        return Dir.RIGHT
      case Dir.RIGHT:
        return Dir.LEFT

  def __add__(self, other: tuple[int, int]) -> tuple[int, int]:
    x: int
    y: int
    x, y = other
    dx, dy = self.value
    return x + dx, y + dy

CLOSES: dict[str, tuple[Dir, ...]] = {
  "|": (Dir.LEFT, Dir.RIGHT,),
  "-": (Dir.TOP, Dir.BOTTOM,),
  "F": (Dir.TOP, Dir.LEFT,),
  "7": (Dir.TOP, Dir.RIGHT,),
  "L": (Dir.BOTTOM, Dir.LEFT,),
  "J": (Dir.BOTTOM,Dir.RIGHT,),
  "#": tuple(Dir)
}

CLOSES_R: dict[tuple[Dir, ...], str] = {v: k for k, v in CLOSES.items()}

CONNECTED: dict[str, tuple[Dir, ...]] = {
  s: tuple(d for d in Dir if d not in c) for s, c in CLOSES.items()
}
del CONNECTED['#']

CONNECTED_R: dict[tuple[Dir, ...], str] = {v: k for k, v in CONNECTED.items()}

def _infer_basic(f: Field):
  rows: int = len(f)
  cols: int = len(f[0])
  def _closed(pos: tuple[int, int], dir: Dir) -> bool:
    rr, cc = pos
    if rr < 0 or rr >= rows or cc < 0 or cc >= cols: return True
    cell = f[rr][cc]
    return cell != "." and dir in CLOSES[cell]
  def _open(pos: tuple[int, int], dir: Dir) -> bool:
    rr, cc = pos
    if rr < 0 or rr >= rows or cc < 0 or cc >= cols: return False
    cell = f[rr][cc]
    return cell != '#' and cell != '.' and dir in CONNECTED[cell]
  changed: bool = True
  while changed:
    changed = False
    for r in range(rows):
      for c in range(cols):
        if f[r][c] != '.': continue
        closes: tuple[Dir, ...] = tuple(
          d for d in Dir if _closed(d + (r, c,), -d)
        )
        if len(closes) == 2:
          f[r][c] = CLOSES_R[closes]
          changed = True
          continue
        connects: tuple[Dir, ...] = tuple(
          d for d in Dir if _open(d + (r, c,), -d)
        )
        if len(connects) == 2:
          f[r][c] = CONNECTED_R[connects]
          changed = True
    # print("After iter")
    # print(*f, sep="\n")

COSTS: dict[str, int] = {
  "|": 2,
  "-": 3,
  "F": 5,
  "7": 7,
  "L": 11,
  "J": 13,
  "#": 0,
  ".": 0
}

def _cost(f: Field):
  cost: int = 0
  for ri, r_data in enumerate(f):
    for ci, cell in enumerate(r_data):
      cost += COSTS[cell] * (ri + 1 + ci * 1000)
  return cost

def _init_possible() -> dict[tuple[bool, bool, bool, bool], set[str]]:
  res: dict[tuple[bool, bool, bool, bool], set[str]] = {}
  for opens in product((True, False,), repeat=4):
    dirs_open: set[Dir] = {d for i, d in enumerate(Dir) if opens[i]}
    possible_here: set[str] = {s for s, o in CONNECTED.items()
                               if all(oo in dirs_open for oo in o)}
    res[opens] = possible_here # type: ignore
  return res

# If these directions are open: which connections are possible?
POSSIBLE: dict[tuple[bool, bool, bool, bool], set[str]] = _init_possible()

def _infer_remaining(f: Field):
  rows: int = len(f)
  cols: int = len(f[0])
  sys.setrecursionlimit(max(sys.getrecursionlimit(), rows * cols + 100))
  total_cells: int = 0
  for row in f:
    for cell in row:
      if cell != '#':
        total_cells += 1
  def _bt(r: int, c: int, in_d: Dir, seen: int) -> bool:
    if r == 0 and c == 0:
      return seen == total_cells
    if r < 0 or c < 0 or r >= rows or c >= cols or f[r][c] == '#':
      return False
    if f[r][c] == '.':
      # Try to fill in
      for can, opens in CONNECTED.items():
        if in_d not in opens:
          continue
        f[r][c] = can
        other_dir: Dir = opens[0] if opens[1] == in_d else opens[1]
        if _bt(*(other_dir + (r, c,)), -other_dir, seen + 1):
          return True
      # backtrack
      f[r][c] = '.'
      return False
    else:
      # Can just walk
      possible_connections: tuple[Dir, ...] = CONNECTED[f[r][c]]
      if in_d == possible_connections[0]:
        other_dir: Dir = possible_connections[1]
        return _bt(*(other_dir + (r, c,)), -other_dir, seen + 1)
      elif in_d == possible_connections[1]:
        other_dir: Dir = possible_connections[0]
        return _bt(*(other_dir + (r, c,)), -other_dir, seen + 1)
      else:
        return False
  _c = _bt(0, 1, Dir.LEFT, 1)
  if not _c:
    print("Not fulfilled")
    print(*f, sep="\n")
    assert False

def part12():
  f: Field = _read("day09-test.input")
  # print(*("".join(l) for l in f), sep="\n")
  _infer_basic(f)
  # print(*("".join(l) for l in f), sep="\n")
  print("Part 1:", _cost(f), sep="\t")
  _infer_remaining(f)
  print("Part 2:", _cost(f), sep="\t")

if __name__ == "__main__":
  part12()