#include <stdint.h>

// much of this is taken from https://github.com/ncw/iprime/

const uint64_t solinas = 0xffffffff00000001ULL;
uint64_t primitive_root = 7;

uint64_t mod_sub(uint64_t x, uint64_t y) {
  uint64_t r = x - y;
  if (x < y) {
    r += solinas;
  }
  return r;
}

uint64_t mod_reduce(uint64_t hi, uint64_t lo) {
  uint64_t c, d;
  c = hi >> 32;
  d = hi;
  if (lo >= solinas) {
    lo -= solinas;
  }
  hi = mod_sub(hi, c);
  hi = mod_sub(hi, d);
  hi = mod_sub(hi, c << 32);
  return hi;
}

uint64_t mod_mul(uint64_t x, uint64_t y) {
  uint64_t a, b, c, d, e, f;
  a = x;
  b = x >> 32;
  c = y;
  d = y >> 32;

  x = b * c;
  y = a * d;
  e = a * c;
  f = b * d;

  x += y;
  if (x < y) {
    f += 1ULL << 32;
  }

  uint64_t t = x << 32;
  e += t;
  if (e <= t) {
    f += 1;
  }
  t = x >> 32;
  f += t;
  return mod_reduce(f, e);
}

int top_bit(uint64_t x) {
  uint64_t bit = 1ULL << 63;
  for (int i = 63; i >= 0; i--) {
    if (x & bit) {
      return i;
    }
    bit >>= 1;
  }
  return -1;
}

uint64_t mod_pow(uint64_t a, uint64_t b) {
  uint64_t r = 1;
  for (int i = top_bit(b); i >= 0; i--) {
    r = mod_mul(r, r);
    if (((b >> i) & 1) != 0) {
      r = mod_mul(r, a); // if odd
    }
  }
  return r;
}

uint64_t mod_inv(uint64_t a) { return mod_pow(a, solinas - 2); }

const uint64_t zeroth_root = 7;
uint64_t calc_nth_root(uint64_t n, int *last_calcd, int *last_n) {
  uint64_t tmp;
  if (*last_n == n - 1) {
    tmp = mod_mul(*last_calcd, zeroth_root);
  } else {
    tmp = mod_pow(zeroth_root, n);
  }
  *last_calcd = tmp;
  *last_n = n;
  return tmp;
}
