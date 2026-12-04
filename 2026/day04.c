#include <ctype.h>
#include <errno.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define IN_BUFFER_LEN 512

#define UNKNOWN '?'

static inline bool can_build_from_repeats(char *target, int target_len, int repeat_len) {
  // Can the target be built from a repeated segment of chars
  // Just check each character of the segment individually
  for (int start = 0; start < repeat_len; start++) { // Index in segment
    char c = target[start]; // Single repeated char
    for (int next = start + repeat_len; next < target_len; next += repeat_len) {
      char n = target[next];
      if (c == UNKNOWN) {
        c = n;
      } else if (n != UNKNOWN && n != c) {
        return false;
      }
    }
  }
  return true;
}

static int process_code(char *buff, int len) {
  // Trim ?
  while (len && buff[len -1] == UNKNOWN) len--;
  if (len <= 1) {
    return 1;
  }
  for (int enc_len = 1; enc_len <= len - 1; enc_len++) {
    if (can_build_from_repeats(buff, len, enc_len)) {
      return enc_len;
    }
  }
  return len;
}

static char GBUF[25600];

typedef struct {
  int part1;
  int part2;
} Res;

static Res process_input(const char *restrict filename) {
  int glen = 0;
  int res1 = 0;
  Res r = {-1, -1};
  FILE *handle = fopen(filename, "r");
  if (!handle) r;
  char buffer[IN_BUFFER_LEN];
  while (fgets(buffer, IN_BUFFER_LEN, handle)) {
    if (buffer[0] == '\0') continue; // skip empty lines
    int llen = strlen(buffer);
    while (llen && isspace(buffer[llen -1])) llen--;
    buffer[llen] = 0;
    strcpy(&GBUF[glen], buffer);
    glen += llen;
    res1 += process_code(buffer, llen);
  }
  fclose(handle);
  r.part1 = res1;
  r.part2 = process_code(GBUF, glen);
  return r;
}

int main() {
  struct timespec before;
  struct timespec after;
  clock_gettime(CLOCK_MONOTONIC, &before);
  Res r = process_input("day04.input");
  clock_gettime(CLOCK_MONOTONIC, &after);
  printf("Part 1:\t%d\nPart2:\t%d\n",
    r.part1,
    r.part2);
  printf("Time %llds, %lldns\n",
    after.tv_sec - before.tv_sec,
    after.tv_nsec - before.tv_nsec
  );
}