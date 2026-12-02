import curses
import math

bot_char = "☺"  # i <3 dwarf fortress

file = "r" + open("input.txt").read().strip()
out = 0

mapping = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
for i in range(1, len(file)):
    diff = mapping[file[i]] - mapping[file[i - 1]]
    if diff <= 0:
        diff = min(6 - diff, 6 + diff)
    out += diff

print(f"p1: {out}")

import time


class vis:
    def __init__(self):
        curses.curs_set(0)
        curses.start_color()
        curses.use_default_colors()
        for i in range(0, 23):
            curses.init_pair(i + 1, i + 233, -1)
        curses.init_pair(24, 0, 10)

        file = open("input.txt", "r").read().strip()
        roygbiv = []
        for i in range(84 // 6):
            roygbiv += [x for x in "roygbv"]
        self.whole = curses.newwin(7, 86, 0, 0)

        curses.init_pair(1, 0, curses.COLOR_RED)
        curses.init_pair(2, 0, 203)  # depends on terminal
        curses.init_pair(3, 0, 227)
        curses.init_pair(4, 0, curses.COLOR_GREEN)
        curses.init_pair(5, 0, curses.COLOR_BLUE)
        curses.init_pair(6, 0, curses.COLOR_MAGENTA)

        colors = {
            "r": curses.color_pair(1),
            "o": curses.color_pair(2),
            "y": curses.color_pair(3),
            "g": curses.color_pair(4),
            "b": curses.color_pair(5),
            "v": curses.color_pair(6),
        }

        solve_copy = "r" + file

        self.drawborders()
        self.whole.refresh()

        sched = lambda x: (
            (2 * x)
            if x < 30
            else (2 * (len(file) - x + 1) if len(file) - x < 30 else 60)
        )
        steps_taken = 0
        fps = 2
        offset = 0
        dist = 0
        while True:
            self.drawborders()
            self.whole.addstr(1, 1, "Advent of Code 2026, Day 2 Part 1".center(84))
            self.whole.addch(4, 1, bot_char)
            self.whole.addstr(3, 1, "Program: ")
            for i, ch in enumerate(file[offset : offset + 84 - len("Program: ")]):
                self.whole.addch(3, i + 1 + len("Program: "), ch, colors[ch])
            for i, ch in enumerate(roygbiv):
                self.whole.addch(5, i + 1, ch, colors[ch])

            self.whole.addstr(4, 85 - 15, f"Distance: {dist}".rjust(15))
            self.whole.refresh()
            if offset == len(file):
                ch = self.whole.getch(1, 1)
                return
            time.sleep(1 / fps)

            diff = mapping[solve_copy[offset + 1]] - mapping[solve_copy[offset]]
            if diff <= 0:
                diff = min(6 - diff, 6 + diff)
            for i in range(2, diff + 1):
                self.whole.addch(4, i, curses.ACS_HLINE)
            self.whole.addch(4, diff + 1, curses.ACS_RTEE)

            offset += 1
            dist += diff
            roygbiv = roygbiv[diff:] + roygbiv[:diff]

            self.whole.refresh()
            time.sleep(1 / fps)

            steps_taken += 1
            fps = sched(steps_taken)

    def drawborders(self):
        self.whole.clear()
        self.whole.border()
        self.whole.addch(2, 0, curses.ACS_LTEE)
        self.whole.addch(2, 85, curses.ACS_RTEE)
        for i in range(1, 85):
            self.whole.addch(2, i, curses.ACS_HLINE)


def main(stdscr):
    stdscr.getch()
    vis()


curses.wrapper(main)
