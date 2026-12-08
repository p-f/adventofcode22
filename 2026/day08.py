#!/bin/env python3

def _read(infile: str):
  with open(infile, "r") as handle:
    l = handle.readlines()
    return l[0].split()[1], int(l[1].split()[-1]), int(l[2].split()[-1])

def _find(seed: str, start: int, target_len: int) -> str:
  idxs: list[int] = [start + i - 1 for i in range(target_len)]
  end_len: int = idxs[-1]
  curr_len = len(seed)
  step = 0
  while curr_len < end_len:
    step += 1
    curr_len += step
  while step:
    curr_segment_start: int = curr_len - step
    orig_segment_end: int = 2 * step - 1
    for i, idx in enumerate(idxs):
      if curr_segment_start <= idx < curr_len:
        in_segment_offset: int = idx - curr_segment_start
        idxs[i] = orig_segment_end - in_segment_offset - 1
    curr_len -= step
    step -= 1
  return "".join([seed[idx] for idx in idxs])

def part12():
  seed, start, target_len = _read("day08.input")
  print("Part 1:", _find(seed, start, target_len), sep="\t")
  print("Part 2:", _find(seed, 100000000000000 + start, target_len), sep="\t")


if __name__ == "__main__":
  part12()