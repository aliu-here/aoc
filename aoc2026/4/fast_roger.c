#include "../eval.h"
#include "fft.c"
#include <iso646.h>
#include <math.h>
#include <stdint.h>
#include <sys/types.h>

typedef char *bool_arr;
char access(bool_arr arr, int idx) { return arr[idx / 8] >> (7 - idx % 8); }
void set(bool_arr arr, int idx, char value) {
  arr[idx / 8] |= (value ? 0x80 : 0x00) >> (idx % 8);
}

uint64_t smallest_gt_pow2(uint64_t val) {
  int x = val, pow2 = 0;
  while (x != 1) {
    val >>= 1;
    pow2++;
  }
  return 2 << pow2;
}

uint64_t last_calcd = 7, last_n = 0;
void dit_rad2_fft(bool_arr in, uint64_t size, uint64_t stride, uint64_t *out) {
  if (size == 1) {
    out[0] = access(in, 0);
  } else {
    dit_rad2_fft(in, size / 2, stride * 2, out);
    dit_rad2_fft(in + stride, size / 2, stride * 2, out + size / 2);
    for (int k = 0; k < (size / 2); k++) {
      uint64_t x = out[k];
    }
  }
}

char map[256] = {0};
int find_val(char *file, int max_len) {
  uint64_t size = smallest_gt_pow2(max_len);
  bool_arr contains[6], not_contains[6];
  for (int i = 0; i < 6; i++) {
    contains[i] = malloc(size / 8);
    not_contains[i] = malloc(size / 8);
  }

  for (int i = 0; i < max_len; i++) {
    if (file[i] == '?')
      continue;
    set(contains[map[file[i]]], i, 1);
    for (int idx = 0; idx < 6; idx++) {
      if (idx == map[file[i]])
        continue;
      set(not_contains[idx], i, 1);
    }
  }

  char *test_substr = alloca(max_len);
  for (int possible_length = 1; possible_length <= max_len; possible_length++) {
    char possible = 1;
    for (int i = 0; i < possible_length; i++) {
      test_substr[i] = file[i];
    }

    char could_work = 1;
    for (int i = possible_length; i < max_len; i++) {
      if (test_substr[i % possible_length] == '?' && file[i] != '?') {
        test_substr[i % possible_length] = file[i];
      }
      if (test_substr[i % possible_length] != file[i] &&
          test_substr[i % possible_length] != '?' && file[i] != '?') {
        could_work = 0;
        break;
      }
    }
    if (could_work)
      return possible_length;
  }
  return 0;
}

void solve(char *file, int file_size, int *outputs) {

  char *copy = malloc(file_size);
  int pt1 = 0, row_start = 0, n = 0;
  for (int i = 0; i < file_size; i++) {
    if (file[i] == '\n') {
      // end of row
      pt1 += find_val(file + row_start, (i - row_start));
      row_start = i + 1;
    } else {
      copy[n] = file[i];
      n++;
    }
  }
  int pt2 = find_val(copy, n);
  outputs[0] = pt1;
  outputs[1] = pt2;
}

int main() {
  map['r'] = 0; // hopefully this gets optimized into consts
  map['o'] = 1;
  map['y'] = 2;
  map['g'] = 3;
  map['b'] = 4;
  map['v'] = 5;
  eval(solve);
}
