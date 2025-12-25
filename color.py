# color.py
# first test of colors; uses tput-ncurses-bash

BLACK = 0
RED = 1
GREEN = 2
WHITE = 7

RESET = "\033[0m"

COLOR_MAP = { BLACK: "30", RED: "31", GREEN: "32", WHITE: "37"}
BG_MAP = { BLACK: "40", RED: "41", GREEN: "42", WHITE: "47"}

def fgcolor(n):
    code = COLOR_MAP.get(n, "37")
    print(f"\033[{code}m", end="")

def bgcolor(n):
    code = BG_MAP.get(n, "40")
    print(f"\033[{code}m", end="")

def nocolor(n):
    print(RESET, end="")


color = fgcolor
