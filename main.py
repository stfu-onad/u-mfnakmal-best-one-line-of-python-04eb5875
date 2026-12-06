# Best One Line of Python — Mandelbrot set in a single line.
# The ENTRY below draws the Mandelbrot set as 90x40 ASCII art using only
# the standard library. It runs as written: no input, no network, no clock.
ENTRY = "print('\\n'.join(''.join(' .:-=+*#%@'[(len([z for z in __import__('itertools').accumulate([c]*40,lambda z,_:z*z+c,initial=0j) if abs(z)<2])-1)*9//40] for c in [complex(x/30-2.2,1-y/15) for x in range(90)]) for y in range(30)))"
assert 1 <= len(ENTRY) <= 500, len(ENTRY)
import os
os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w') as f:
    f.write(ENTRY)
print('entry bytes:', len(ENTRY))
