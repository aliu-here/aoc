#include "../eval.c"

char map[256] = {0};
void solve(char *file, int file_size, int *outputs) {
  int p1 = 0;
  char current_sq = 'r';

  char seen[6] = {0}; // whatever
  int size_wo_newln = 0;
  for (int i = 0; i < file_size; i++) {
    if (file[i] == '\n')
      break;
    seen[map[file[i]]] = 1;
    int diff = (map[file[i]] - map[current_sq]);
    if (diff < 1) {
      diff += 6;
    }
    p1 += diff;
    current_sq = file[i];
    size_wo_newln++;
  }
  outputs[0] = p1;

  outputs[1] = 6 * (size_wo_newln) - (seen[1]   ? 5 // evil code
                                      : seen[2] ? 4
                                      : seen[3] ? 3
                                      : seen[4] ? 2
                                      : seen[5] ? 1
                                                : 0);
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
