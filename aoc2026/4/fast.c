#include "../eval.c"

char map[256] = {0};

int find_val(char *file, int max_len) {
  for (int possible_length = 1; possible_length <= max_len; possible_length++) {
    char possible = 1;
    for (int start = 0; start < possible_length; start++) {
      char seen[6] = {0};
      char sum = 0;
      for (int run = start; run < max_len; run += possible_length) {
        if (file[run] != '?') {
          if (!seen[map[file[run]]])
            sum++;
          if (sum > 1) {
            possible = 0;
            break;
          }
          seen[map[file[run]]] = 1;
        }
      }
      if (!possible) {
        break;
      }
    }
    if (possible) {
      return possible_length;
    }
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
  map['r'] = 0; // initing this probably shouldn't count towards time
  map['o'] = 1;
  map['y'] = 2;
  map['g'] = 3;
  map['b'] = 4;
  map['v'] = 5;
  eval(solve);
}
