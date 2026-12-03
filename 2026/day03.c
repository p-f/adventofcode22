#include <ctype.h>
#include <errno.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define IN_BUFFER_LEN 512
#define FIELD_INIT_ROWS 5

typedef struct {
  char **data;
  int cols;
  int rows;
  size_t max_rows;
} Field;

static void init_field(Field *f) {
  f->data = malloc(sizeof(char *) * FIELD_INIT_ROWS);
  f->cols = 0;
  f->rows = 0;
  f->max_rows = FIELD_INIT_ROWS;
}

static int append_to_field(Field *f, char *line_buffer) {
  int llen = strlen(line_buffer);
  while (llen && isspace(line_buffer[llen - 1])) llen--;
  if (f->cols == 0) {
    f->cols = llen;
  } else if (f->cols != llen) {
    fprintf(stderr, "Unexpected line length, expected %d, got %d: %s\n",
      f->cols, llen, line_buffer);
    return -1;
  }
  char *line = malloc(sizeof(char) * llen);
  strncpy(line, line_buffer, llen);
  if (f->rows == f->max_rows) {
    size_t new_size = f->max_rows * 2;
    f->data = realloc(f->data, sizeof(char *) * new_size);
    if (!f->data) {
      fprintf(stderr, "Cannot resize field to %ld lines\n", new_size);
      return errno;
    }
    f->max_rows = new_size;
  }
  f->data[f->rows++] = line;
  return 0;
}

static int read_input(const char *restrict filename, Field *target) {
  FILE *handle = fopen(filename, "r");
  if (!handle) return errno;
  char buffer[IN_BUFFER_LEN];
  target->rows = 0;
  while (fgets(buffer, IN_BUFFER_LEN, handle)) {
    if (buffer[0] == '\0') continue; // skip empty lines
    if (append_to_field(target, buffer) != 0) return -1;
  }
  return fclose(handle);
}

#define min(a, b) (((a) < (b)) ? (a) : (b))

int part1(const Field *const f) {
  int squares = 0;
  for (int r = 0; r < f->rows; r++) {
    for (int c = 0; c < f->cols; c++) {
      if (f->data[r][c] != '#') continue;
      int max_square = min(f->rows - r, f->cols - c);
      for (int s = 1; s < max_square; s++) {
        if (f->data[r][c + s] == '#' &&
            f->data[r + s][c] == '#' &&
            f->data[r + s][c + s] == '#') {
          squares++;
        }
      }
    }
  }
  return squares;
}

static inline bool istree(const Field *const f, int r, int c) {
  if (r < 0 || c < 0 || r >= f->rows || c >= f->cols) {
    return false;
  } else {
    return f->data[r][c] == '#';
  }
}

int part2(const Field *const f) {
  int squares = 0;
  for (int r = 0; r < f->rows; r++) {
    for (int c = 0; c < f->cols; c++) {
      if (f->data[r][c] != '#') continue;
      // Find candidate for a top-right corner
      // Only search candidate below and to the right
      // Since the next corner cannot be on the same row, we can never find
      // squares... Just run part 1 for that
      for (int r_tr = r + 1; r_tr < f->rows; r_tr++) {
        for (int c_tr = c + 1; c_tr < f->cols; c_tr++) {
          if (f->data[r_tr][c_tr] != '#') continue;
          int shift_down = c_tr - c;
          int shift_right = r_tr - r;
          if (istree(f, r + shift_down, c - shift_right) &&
              istree(f, r_tr + shift_down, c_tr - shift_right)) {
            squares++;
          }
        }
      }
    }
  }
  return squares;
}

int main() {
  Field field;
  init_field(&field);
  if (read_input("day03.input", &field) != 0) return -1;
  int part1_res = part1(&field);
  printf("Part 1:\t%d\n", part1_res);
  printf("Part 2:\t%d\n", part1_res + part2(&field));
  return 0;
}