#include "../eval.h"
#include <stdint.h>
#include <stdlib.h>

void solve(char *file, int filesize, int *outputs) {
  uint8_t counts[1000];

  uint8_t skip_max[1000], skip_min[1000];
  for (int i = 0; i < 1000; i++) {
    counts[i] = 0;
    skip_max[i] = 0;
    skip_min[i] = 0;
  }
  int curr_num = 0;
  for (int i = 0; i < filesize; i++) {
    if (file[i] == '\n') {
      counts[curr_num]++;
      curr_num = 0;
    } else {
      curr_num *= 10;
      curr_num += (file[i] - '0');
    }
  }

  int maxes[4] = {filesize, 0, 0, 0},
      mins[4] = {1, filesize, filesize, filesize}, max_idxs[3], min_idxs[3];
  for (int run_num = 1; run_num <= 3; run_num++) {
    for (int i = 0; i < 1000; i++) {
      if (counts[i] > maxes[run_num] && counts[i] <= maxes[run_num - 1] &&
          !skip_max[i]) {
        maxes[run_num] = counts[i];
        max_idxs[run_num - 1] = i;
      }
      if (counts[i] < mins[run_num] && counts[i] >= mins[run_num - 1] &&
          !skip_min[i]) {
        mins[run_num] = counts[i];
        min_idxs[run_num - 1] = i;
      }
    }
    skip_max[max_idxs[run_num - 1]] = 1;
    skip_min[min_idxs[run_num - 1]] = 1;
  }

  outputs[0] = max_idxs[0] * max_idxs[1] * max_idxs[2];
  outputs[1] = min_idxs[0] * min_idxs[1] * min_idxs[2];
}

int main() { eval(solve); }
