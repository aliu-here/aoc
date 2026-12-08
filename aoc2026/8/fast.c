#include "../eval.h"
#include <math.h>

typedef unsigned long long ull;
ull recursive_get_idx(ull idx, ull seed_len) {
  if (idx <= seed_len) {
    return idx - 1;
  }
  ull step_num = ceil((-1 + sqrt(1.0 + 8 * (idx - seed_len))) / 2.0);
  ull prev_len = step_num * (step_num + 1) / 2 + seed_len - step_num;
  return recursive_get_idx((2 * step_num) - (idx - prev_len), seed_len);
}

ull stoi(char *file, int size) {
  ull out = 0;
  for (int i = 0; i < size; i++) {
    out *= 10;
    out += file[i] - '0';
  }
  return out;
}

void solve(char *file, int size, char out[2][1024]) {
  int line = 0, last_space, seed_start, seed_len, start_idx, passwd_len;
  for (int i = 0; i < size; i++) {
    if (file[i] == ' ') {
      last_space = i;
    }
    if (file[i] == '\n') {
      if (line == 0) {
        seed_start = last_space + 1;
        seed_len = i - (last_space + 1);
        line = 1;
      } else if (line == 1) {
        start_idx = stoi(file + last_space + 1, (i - last_space - 1));
        line = 2;
      } else if (line == 2) {
        passwd_len = stoi(file + last_space + 1, (i - last_space - 1));
      }
    }
  }

  for (int i = 0; i < passwd_len; i++) {
    out[0][i] = (file + seed_start)[recursive_get_idx(start_idx + i, seed_len)];
    out[1][i] = (file + seed_start)[recursive_get_idx(
        start_idx + i + 100000000000000ull, seed_len)];
  }
}

int main() { eval_d8(solve); }
