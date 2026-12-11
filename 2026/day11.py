def _read_program(path: str) -> list[str]:
  code: list[str] = []
  with open(path, "r") as h:
    while l := h.readline():
      code.append(l.strip())
  return code

def _eval_program(code: list[str], acc: int) -> int:
  for l in code:
    parts = l.split()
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

type Interval = tuple[int, int]

def _trim_max(interval: Interval, max_value: int) -> Interval | None:
  # Interval to at most max
  if interval[0] <= max_value:
    return (interval[0], min(max_value, interval[1]))

def _trim_min(interval: Interval, min_value: int) -> Interval | None:
  # Interval from at least min
  if interval[1] >= min_value:
    return (max(min_value, interval[0]), interval[1])

def _consolidate_intervals(intervals: list[Interval]):
  intervals.sort()
  left = 0
  while left < len(intervals):
    low, high = intervals[left]
    right = left + 1
    while right < len(intervals):
      low_r, high_r = intervals[right]
      if low_r <= high + 1:
        right += 1
        high = high_r
      else:
        break
    yield low, high
    left = right

def _rev_programm(code: list[str], goal: int) -> int:
  goals: set[Interval] = {(goal, goal)}
  for line in reversed(code):
    next_goals: list[Interval] = []
    parts = line.split()
    condition: str | None = None
    cond_val: int = -999
    if len(parts) == 9:
      # Had condition
      condition = parts[7]
      cond_val = int(parts[8])
    is_add: bool = parts[3] == "+"
    operand: int = int(parts[4]) if is_add else int(parts[2])
    for low, high in goals:
      new_low: int
      new_high: int
      if is_add:
        new_low = low - operand
        new_high = high - operand
      else:
        # new = operand - old
        # old = operand - new
        new_low = operand - low
        new_high = operand - high
      if new_high < new_low:
        new_low, new_high = new_high, new_low
      if not condition:
        next_goals.append((new_low, new_high,))
        continue
      if condition == "<":
        # Part of interval < cond_val
        range_matching = _trim_max((new_low, new_high), cond_val - 1)
        if range_matching:
          next_goals.append(range_matching)
        # Part of target interval not matching
        range_not = _trim_min((low, high), cond_val)
        if range_not:
          next_goals.append(range_not)
      else:
        # Part of interval > cond_val
        range_matching = _trim_min((new_low, new_high), cond_val + 1)
        if range_matching:
          next_goals.append(range_matching)
        # Part of target interval not matching
        range_not = _trim_max((low, high), cond_val)
        if range_not:
          next_goals.append(range_not)
    goals = set(_consolidate_intervals(next_goals))
    # for l, h in goals:
    #   for n in range(l, h + 1):
    #     if _eval_program(code[l_nr:], n) != 2026:
    #       raise ValueError(f"Invalid number {n} in ({l}, {h})")
  return sum(r - l + 1 for l, r in goals)

def part1():
  code: list[str] = _read_program("day11.input")
  print("Part 1:", _eval_program(code, 2026))
  print("Part 2:", _rev_programm(code, 2026))

if __name__ == "__main__":
  part1()