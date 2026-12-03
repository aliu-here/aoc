import curses
import time
import random


def rot_90_cw(vec):
    return (vec[1], -vec[0])


def add_vecs(a, b):
    return (a[0] + b[0], a[1] + b[1])


size = 10
file = []
for i in range(size):
    row = []
    for j in range(size):
        row.append("#" if random.randint(1, 10) < 7 else ".")
    file.append("".join(row))
count = 0


class vis:
    def __init__(self):
        curses.curs_set(0)
        curses.start_color()
        curses.use_default_colors()
        tree_locs = []
        for i, row in enumerate(file):
            for j, val in enumerate(row):
                if val == "#":
                    tree_locs.append((i, j))

        loc_pairs = []
        for i, val in enumerate(tree_locs):
            for b in tree_locs[:i]:
                if b[1] >= val[1]:
                    loc_pairs.append((val, b))

        self.whole = curses.newwin(3 + len(file) * 3 + 1, 80 + 1, 0, 0)

        curses.init_pair(1, curses.COLOR_CYAN, -1)
        curses.init_pair(3, curses.COLOR_GREEN, -1)
        curses.init_pair(4, curses.COLOR_RED, -1)
        curses.init_pair(2, curses.COLOR_RED, -1)  # dark gray

        self.h, self.w = len(file), len(file[0])

        self.field_offset_h = (80 - 3 * self.w) // 2
        self.field_offset_v = 3

        sched = lambda x: (
            (10 + 2 * x)
            if x < 25
            else (10 + 2 * (len(loc_pairs) - x + 1) if len(loc_pairs) - x < 25 else 60)
        )
        fps = 10
        test_square = 0
        count = 0
        while True:
            self.drawborders(self.w)
            self.whole.addstr(1, 1, "Advent of Code 2026, Day 3 Part 2".center(80 - 1))

            self.draw_field(self.h, self.w, file)

            self.whole.addstr(3, self.field_offset_h, f"Count: {count}")
            if test_square == len(loc_pairs):
                ch = self.whole.getch(1, 1)
                return

            time.sleep(1 / fps)
            self.whole.refresh()
            pt_a, pt_b = loc_pairs[test_square]

            self.whole.addch(
                3 + self.h + loc_pairs[test_square][0][0],
                self.field_offset_h + self.w + loc_pairs[test_square][0][1],
                "#",
                curses.color_pair(1),
            )
            self.whole.addch(
                3 + self.h + loc_pairs[test_square][1][0],
                self.field_offset_h + self.w + loc_pairs[test_square][1][1],
                "#",
                curses.color_pair(1),
            )
            self.bresenham(pt_a, pt_b)
            time.sleep(1 / fps)
            self.whole.refresh()

            diff_vec = (pt_b[0] - pt_a[0], pt_b[1] - pt_a[1])
            next = rot_90_cw(diff_vec)
            self.bresenham(pt_a, add_vecs(pt_a, next))
            self.bresenham(pt_b, add_vecs(pt_b, next))

            endpts = [add_vecs(pt_a, next), add_vecs(pt_b, next)]
            works = True
            for pt in endpts:
                if (
                    pt[1] < len(file[0])
                    and pt[0] < len(file)
                    and pt[0] >= 0
                    and pt[1] >= 0
                ):
                    self.whole.addch(
                        3 + self.h + pt[0],
                        self.field_offset_h + self.w + pt[1],
                        file[pt[0]][pt[1]],
                        curses.color_pair(1)
                        if file[pt[0]][pt[1]] == "#"
                        else curses.color_pair(4),
                    )
                    if file[pt[0]][pt[1]] != "#":
                        works = False
                else:
                    self.whole.addch(
                        3 + self.h + pt[0],
                        self.field_offset_h + self.w + pt[1],
                        ".",
                        curses.color_pair(4),
                    )
                    works = False
            self.bresenham(endpts[0], endpts[1])
            time.sleep(1 / fps)
            if works:
                count += 1
            self.whole.refresh()
            test_square += 1
            fps = sched(test_square)

    def bresenhamhoriz(self, a, b):
        dx = b[0] - a[0]
        dy = b[1] - a[1]
        yi = 1
        if dy < 0:
            yi = -1
            dy = -dy
        D = (2 * dy) - dx
        y = a[1]
        for x in range(a[0] + 1, b[0]):
            self.whole.addch(
                self.field_offset_v + self.h + x,
                self.field_offset_h + self.w + y,
                "|",
                curses.color_pair(3),
            )
            if D > 0:
                y += yi
                D += 2 * (dy - dx)
            else:
                D += 2 * dy

    def bresenhamvert(self, a, b):
        dx = b[0] - a[0]
        dy = b[1] - a[1]
        xi = 1
        if dx < 0:
            xi = -1
            dx = -dx
        D = (2 * dx) - dy
        x = a[0]
        for y in range(a[1] + 1, b[1]):
            self.whole.addch(
                self.field_offset_v + self.h + x,
                self.field_offset_h + self.w + y,
                "-",
                curses.color_pair(3),
            )
            if D > 0:
                x += xi
                D += 2 * (dx - dy)
            else:
                D += 2 * dx

    def bresenham(self, a, b):
        if abs(b[1] - a[1]) < abs(b[0] - a[0]):
            if a[0] > b[0]:
                self.bresenhamhoriz(b, a)
            else:
                self.bresenhamhoriz(a, b)
        else:
            if a[1] > b[1]:
                self.bresenhamvert(b, a)
            else:
                self.bresenhamvert(a, b)

    def drawborders(self, y):
        self.whole.clear()
        self.whole.border()
        self.whole.addch(2, 0, curses.ACS_LTEE)
        self.whole.addch(2, 80, curses.ACS_RTEE)
        for i in range(1, 80):
            self.whole.addch(2, i, curses.ACS_HLINE)

    def draw_field(self, x, y, file):
        for i in range(x):
            self.whole.addstr(
                3 + i, 1, ("." * 3 * y).center(80 - 2), curses.color_pair(2)
            )
            self.whole.addstr(
                3 + x + i, (80 - 3 * y) // 2, "." * y, curses.color_pair(2)
            )
            self.whole.addstr(3 + x + i, y + (80 - 3 * y) // 2, file[i])
            self.whole.addstr(
                3 + x + i,
                2 * y + (80 - 3 * y) // 2,
                "." * y,
                curses.color_pair(2),
            )
            self.whole.addstr(
                3 + 2 * x + i, 1, ("." * 3 * y).center(80 - 2), curses.color_pair(2)
            )


def main(stdscr):
    stdscr.getch()
    vis()


curses.wrapper(main)
