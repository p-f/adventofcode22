from collections.abc import Generator
from typing import Callable

type Op = Callable[[int], int]

def _replacer(src: int, dst: int) -> Op:
  def _replace(num: int) -> int:
    if num == src: return dst
    res = 0
    base = 1
    while num:
      digit = num % 10
      res += base * (dst if src == digit else digit)
      num //= 10
      base *= 10
    return res
  return _replace

def _oct(num: int) -> int:
  return int(oct(num)[2:])

def _read(infile: str) -> Generator[Op, None, None]:
  with open(infile, "r") as h:
    while l := h.readline():
      for part in l.split():
        if part[1] == "*":
          p: int = int(part[2: -1])
          yield lambda n, p=p: n * p
        elif part[1] == "/":
          d: int = int(part[2: -1])
          yield lambda n, d=d: n // d
        elif "->" in part:
          sep_idx = part.index("->")
          yield _replacer(int(part[1:sep_idx]), int(part[sep_idx + 2: -1]))
        elif part[1] == "o":
          yield _oct
        elif part[1] == "b":
          yield lambda n: n // 10
        else:
          a = int(part[1:-1])
          yield lambda n, a=a: n * 10 + a

def part12():
  ops: list[Op] = list(_read("day05.input"))
  front: set[int] = {0}
  for _ in range(3):
    next_nums: set[int] = set(op(n) for n in front for op in ops)
    front |= next_nums
  print("Part 1:", sum(front), sep="\t")
  assert all(n < 10000 for n in front)
  while True:
    next_nums: set[int] = set()
    for op in ops:
      for f in front:
        next_num: int = op(f)
        if next_num < 10000 and next_num not in front:
          next_nums.add(next_num)
    if next_nums:
      front |= next_nums
    else:
      break
  print("Part 2:", sum(front), sep="\t")


if __name__ == "__main__":
  part12()
