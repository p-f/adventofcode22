def _eval_program(path: str, acc: int) -> int:
  with open(path, "r") as h:
    while l := h.readline():
      parts = l.rstrip().split()
      if len(parts) == 9:
        # Has a condition
        con_val: int = int(parts[8])
        if parts[7] == "<":
          if acc >= con_val:
            continue
        else:
          assert parts[7] == ">"
          if acc <= con_val:
            continue
      if parts[3] == "+":
        acc += int(parts[4])
      else:
        acc = int(parts[2]) - acc
  return acc

def part1():
  print("Part 1:", _eval_program("day11.input", 2026))

if __name__ == "__main__":
  part1()