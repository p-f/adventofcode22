from enum import Enum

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

def part1():
  f: Field = _read("day09.input")
  _infer_basic(f)
  print("Part 1:", _cost(f), sep="\t")

if __name__ == "__main__":
  part1()