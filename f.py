import shutil

RED = '\033[41m'
WHITE = '\033[47m'
BLACK = '\033[40m'
RESET = '\033[0m'
GOLD = '\033[33m'

WIDTH = shutil.get_terminal_size().columns

def stripe(color, text=''):
    line = text.center(WIDTH)
    print(f"{color}{line}{RESET}")

for _ in range(3):
    stripe(RED)

for _ in range(3):
    if _ == 1:
        stripe(WHITE, GOLD + '𓅃' + RESET)
    else:
        stripe(WHITE)

for _ in range(3):
    stripe(BLACK)
