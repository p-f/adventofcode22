#include <ctype.h>
#include <errno.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define IN_BUFFER_LEN 512

typedef void(*LineProcess)(char *buff, void *ctx);

static int read_input(const char *restrict filename, LineProcess processor,
  void *ctx) {
  FILE *handle = fopen(filename, "r");
  if (!handle) return errno;
  char buffer[IN_BUFFER_LEN];
  while (fgets(buffer, IN_BUFFER_LEN, handle)) {
    if (buffer[0] == '\0') continue; // skip empty lines
    processor(buffer, ctx);
  }
  return fclose(handle);
}

#define UNKNOWN '?'

int len_trimmed(char *line) {
  // Trim whitespaces and ? from the end, they don't matter
  int len = strlen(line);
  while (len && (isspace(line[len - 1]) || line[len - 1] == UNKNOWN))
    len--;
  line[len] = 0;
  return len;
}

bool can_build_from_repeats(char *target, int target_len, int repeat_len) {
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

void part1_line(char *buff, void *ctx) {
  int *res = (int *) ctx;
  int len = len_trimmed(buff);
  if (len <= 1) {
    (*res)++;
    return;
  }
  for (int enc_len = 1; enc_len <= len - 1; enc_len++) {
    if (can_build_from_repeats(buff, len, enc_len)) {
      *res += enc_len;
      return;
    }
  }
  *res += len;
}

int part1(const char *restrict file_path) {
  int res = 0;
  read_input(file_path, part1_line, (&res));
  return res;
}

void append_str(char *line, void *target) {
  char *target_str = (char *) target;
  // Trim whitespaces
  int llen = strlen(line);
  while (llen && isspace(line[llen -1])) llen--;
  line[llen] = 0;
  strcat(target_str, line);
}

int part2(const char *restrict file_path) {
  const int buff_len = 50000;
  char all_buff[buff_len];
  all_buff[0] = 0;
  read_input(file_path, append_str, all_buff);
  int res = 0;
  part1_line(all_buff, &res);
  return res;
}

int main() {
  printf("Part 1:\t%d\n", part1("day04.input"));
  printf("Part 2:\t%d\n", part2("day04.input"));
}