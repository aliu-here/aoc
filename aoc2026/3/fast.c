#include "../eval.h"
#include <memory.h>

#define WIDTH 30
void solve(char *file, int file_size, int *outputs) {
  int height = -1, width = -1;

  for (int i = 0; i < file_size; i++) {
    if (file[i] != '#' && file[i] != '.' && width == -1) {
      width = i;
      height = file_size / (i + 1);
      break; // get sizes
    }
  }
  if (width == -1 || height == -1) {
    return;
  }
  unsigned char *jagged_arr, *lens;
  jagged_arr = alloca(height * WIDTH * sizeof(char));
  lens = alloca(height * sizeof(char));
  for (int i = 0; i < height; i++) {
    char n = 0;
    for (int j = 0; j < width; j++) {
      if (file[i * (width + 1) + j] == '#') {
        jagged_arr[i * WIDTH + n] = j;
        n++;
      }
    }
    lens[i] = n;
  }

  int p1 = 0;
  for (int row = 0; row < height; row++) {
    for (int tree_1 = 0; tree_1 < lens[row]; tree_1++) {
      const unsigned char y1 = jagged_arr[row * WIDTH + tree_1];
      for (int tree_2 = tree_1 + 1; tree_2 < lens[row]; tree_2++) {
        const unsigned char y2 = jagged_arr[row * WIDTH + tree_2];
        const unsigned char h_diff = y2 - y1;
        if (y2 - y1 >= height - row) {
          continue;
        }
        if (file[(row + h_diff) * (width + 1) + y2] == '#' &&
            file[(row + h_diff) * (width + 1) + y1] == '#') {
          p1++;
        }
      }
    }
  }

  int p2 = p1;
  for (int row_1 = 0; row_1 < height; row_1++) {
    for (int tree_1 = 0; tree_1 < lens[row_1]; tree_1++) {
      const unsigned char y1 = jagged_arr[row_1 * WIDTH + tree_1];
      for (int row_2 = row_1 + 1; row_2 < height; row_2++) {
        if (row_2 - row_1 > y1) // early fail
          break;
        const unsigned char v_diff = row_2 - row_1;
        for (int tree_2 = lens[row_2] - 1; tree_2 >= 0; tree_2--) {
          const unsigned char y2 = jagged_arr[row_2 * WIDTH + tree_2];
          const unsigned char h_diff = y2 - y1;
          if (y1 >= y2) // throw all but down & to right differences
            break;
          if (y2 - y1 >=
              height - row_2) // rotated horizontal difference goes off grid
            continue;

          if (file[(row_1 + h_diff) * (width + 1) + (y1 - (v_diff))] == '#' &&
              file[(row_2 + h_diff) * (width + 1) + (y2 - (v_diff))] == '#')
            p2++;
        }
      }
    }
  }
  outputs[0] = p1;
  outputs[1] = p2;
}

int main() { eval(solve); }
