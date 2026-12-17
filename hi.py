exec('''
import time
def f(x, y):
    a = x * x + y * y - 1
    return a * a * a - x * x * y * y * y <= 0
chars = "@#%*+=-:."
for r in range(30):
    y = 1.3 - r * 2.6 / 30
    row = ""
    for c in range(64):
        x = -1.5 + c * 3.0 / 64
        row += chars[(r + c) % len(chars)] if f(x, y) else " "
    print(row.rstrip())
    time.sleep(0.06)
''')
