from dataclasses import dataclass
from enum import Enum

class Relation(Enum):
  AT_POS = 1
  REL_TO = 2
  BETWEEN = 3

type Pos = tuple[int, int]

@dataclass
class Rule:
  id: str
  relation: Relation
  pos: Pos
  dep: tuple[str, ...]

NO_POS: Pos = (-1, -1)

def _pos(data: str) -> Pos:
  x, y = data.split(",")
  return int(x), int(y)

def _read(infile: str) -> list[Rule]:
  rules: list[Rule] = []
  with open(infile, "r") as h:
    while l := h.readline():
      parts: list[str] = l.strip().split()
      id: str = parts[0]
      r: Rule
      match parts[2]:
        case "at":
          r = Rule(id, Relation.AT_POS, _pos(parts[3]), ())
        case "between":
          r = Rule(id, Relation.BETWEEN, NO_POS, (parts[3], parts[5],))
        case _:
          r = Rule(id, Relation.REL_TO, _pos(parts[2]), (parts[4],))
      rules.append(r)
  return rules

def _apply_fixed(rules: list[Rule], pos: dict[str, Pos]) -> list[Rule]:
  rem_rules: list[Rule] = []
  for r in rules:
    if r.relation == Relation.AT_POS:
      pos[r.id] = r.pos
    else:
      rem_rules.append(r)
  return rem_rules

def _apply_indirect(rules: list[Rule], pos: dict[str, Pos]) -> list[Rule]:
  rem_rules: list[Rule] = []
  for r in rules:
    if all(d in pos for d in r.dep) and not id in pos:
      if r.relation == Relation.BETWEEN:
        (x1, y1), (x2, y2) = pos[r.dep[0]], pos[r.dep[1]]
        pos[r.id] = x1 + (x2 - x1) // 2, y1 + (y2 - y1) // 2
      else:
        assert r.relation == Relation.REL_TO
        x, y = pos[r.dep[0]]
        pos[r.id] = x + r.pos[0], y + r.pos[1]
    else:
      rem_rules.append(r)
  if len(rem_rules) == len(rules):
    raise ValueError("Cannot apply further rules")
  return rem_rules

def part1():
  rules: list[Rule] = _read("day07.input")
  positions: dict[str, Pos] = {}
  rules = _apply_fixed(rules, positions)
  while "SHOVEL" not in positions:
    rules = _apply_indirect(rules, positions)
  shovel_pos: Pos = positions["SHOVEL"]
  print(f"Part 1: {shovel_pos[0]},{shovel_pos[1]}")

if __name__ == "__main__":
  part1()
