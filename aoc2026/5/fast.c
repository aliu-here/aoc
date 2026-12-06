#include "../eval.h"
#include <memory.h>
#include <sys/cdefs.h>

enum ops { app, mul, divide, replace, oct, bksp };

typedef struct node node;
struct node {
  char *word;
  unsigned char ops_done;
  node *prev;
  node *next;
};

node *create_node(char *content, char ops_done) {
  node *tmp = malloc(sizeof(node));
  tmp->word = content;
  tmp->ops_done = ops_done;
  tmp->prev = NULL;
  tmp->next = NULL;
  return tmp;
}

void append_queue(node **end, node *val) {
  val->prev = *end;
  (*end)->next = val;
  *end = val;
}

node *pop_queue(node **head) {
  node *tmp = *head;
  *head = (*head)->next;
  return tmp;
}

char size(char *num) {
  for (int i = 3; i >= 0; i--) {
    if (num[i])
      return i + 1;
  }
  return 1;
}

void append(char *num, char toadd) {
  char tmp = num[0], tmp2;
  num[0] = toadd;
  for (int i = 0; i < 3; i++) {
    tmp2 = num[i + 1];
    num[i + 1] = tmp;
    tmp = tmp2;
  }
}

// gcc gets annoyed and gives Wstringop-overflow
void __attribute_noinline__ itos(unsigned int x, char *num, char base) {
  char i = 0;
  while (i < 4 && x > 0) {
    num[i] = x % base;
    x /= base;
    i++;
  }

  for (; i < 4; i++) {
    num[i] = '\0';
  }
}

unsigned int stoi_10(char *str) {
  int out = 0;
  for (char i = 3; i >= 0; i--) {
    out *= 10;
    out += str[i];
  }
  return out;
}

void solve(char *file, int file_size, int *outputs) {
  int append_count = 0, muls_count = 0, divs_count = 0, swaps_count = 0;
  char *appends = alloca(file_size / 3 * sizeof(char)),
       *muls = alloca(file_size / 4 * sizeof(char)),
       *divs = alloca(file_size / 4 * sizeof(char));
  char *swaps = alloca(file_size / 6 * 2);
  char oct_exists = 0, bksp_exists = 0;
  int start_idx = 0;
  for (int i = 0; i < file_size; i++) {
    if (file[i] == ' ' || file[i] == '\n') {
      if (i - start_idx == 3) {
        appends[append_count++] = file[start_idx + 1] - '0';
      } else if (i - start_idx == 4) { // assume one digit for mul/div; matches
                                       // inputs but not text example
        if (file[start_idx + 1] == '/') {
          divs[divs_count++] = file[start_idx + 2] - '0';
        }
        if (file[start_idx + 1] == '*') {
          muls[muls_count++] = file[start_idx + 2] - '0';
        }
      } else if (i - start_idx == 6) {
        if (file[start_idx + 1] == 'b') {
          bksp_exists = 1;
        } else {
          swaps[swaps_count] = file[start_idx + 1] - '0';
          swaps[swaps_count + 1] = file[start_idx + 4] - '0';
          swaps_count += 2;
        }
      } else if (i - start_idx == 5) {
        oct_exists = 1;
      }
      start_idx = i + 1;
    }
  }

  char reached_word[10000] = {0}; // max 4 digit possible
  char word[4] = {0, 0, 0, 0};

  node *first = create_node(malloc(4), 0);
  node *queue_start, *queue_end;
  int queue_size = 1;
  queue_start = first;
  queue_end = first;

  unsigned long long p1 = 0, p2 = 0;

  while (queue_size > 0) {
    node next = *queue_start;
    queue_size--;

    int value = stoi_10(next.word);
    if (reached_word[value] == 0 || next.ops_done < reached_word[value]) {
      char next_len = size(next.word);
      reached_word[value] = next.ops_done;
      if (next_len <= 3) {
        for (int app = 0; app < append_count; app++) {
          char *tmp_copy = malloc(4);
          memcpy(tmp_copy, next.word, 4);
          append(tmp_copy, appends[app]);
          if (!reached_word[stoi_10(tmp_copy)] ||
              next.ops_done + 1 < reached_word[stoi_10(tmp_copy)]) {
            node *tmp = create_node(tmp_copy, next.ops_done + 1);
            append_queue(&queue_end, tmp);
            queue_size++;
          }
        }
      }
      for (int mult = 0; mult < muls_count; mult++) {
        int x = value * muls[mult];
        if (x > 9999 || reached_word[x] && next.ops_done + 1 >= reached_word[x])
          continue;
        char *new_word = malloc(4);
        itos(x, new_word, 10);
        node *tmp = create_node(new_word, next.ops_done + 1);
        append_queue(&queue_end, tmp);
        queue_size++;
      }
      for (int divn = 0; divn < divs_count; divn++) {
        int x = value / divs[divn];
        if (x > 9999 || reached_word[x] && next.ops_done + 1 >= reached_word[x])
          continue;
        char *new_word = malloc(4);
        itos(x, new_word, 10);
        node *tmp = create_node(new_word, next.ops_done + 1);
        append_queue(&queue_end, tmp);
        queue_size++;
      }
      for (int swap = 0; swap < swaps_count; swap++) {
        char *tmp_copy = malloc(4);
        memcpy(tmp_copy, next.word, 4);
        for (int idx = 0; idx < next_len; idx++) {
          if (tmp_copy[idx] == swaps[swap * 2])
            tmp_copy[idx] = swaps[swap * 2 + 1];
        }
        if (!reached_word[stoi_10(tmp_copy)] ||
            next.ops_done + 1 < reached_word[stoi_10(tmp_copy)]) {
          node *tmp = create_node(tmp_copy, next.ops_done + 1);
          append_queue(&queue_end, tmp);
          queue_size++;
        }
      }
      if (bksp_exists) {
        char *tmp_copy = malloc(4);
        tmp_copy[3] = 0;
        memcpy(tmp_copy, next.word + 1, 3);
        if (!reached_word[stoi_10(tmp_copy)] ||
            next.ops_done + 1 < reached_word[stoi_10(tmp_copy)]) {
          node *tmp = create_node(tmp_copy, next.ops_done + 1);
          append_queue(&queue_end, tmp);
          queue_size++;
        }
      }
      if (oct_exists && value < 4096) {
        char *tmp_copy = malloc(4);
        itos(value, tmp_copy, 8);
        if (!reached_word[stoi_10(tmp_copy)] ||
            next.ops_done + 1 < reached_word[stoi_10(tmp_copy)]) {
          node *tmp = create_node(tmp_copy, next.ops_done + 1);
          append_queue(&queue_end, tmp);
          queue_size++;
        }
      }
    }
    free(pop_queue(&queue_start));
  }

  for (int i = 0; i < 10000; i++) {
    if (reached_word[i] == 0)
      continue;
    if (reached_word[i] <= 3) {
      p1 += i;
    }
    p2 += i;
  }

  outputs[0] = p1;
  outputs[1] = p2;
}

int main() { eval(solve); }
