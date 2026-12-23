import math
import time
import shutil
import sys
from PIL import Image

img = Image.open(sys.argv[1]).convert("RGB")
angle = 0

print("\033[2J\033[?25l", end="")

try:
    while True:
        cols, rows = shutil.get_terminal_size()
        height = max(1, int((rows - 4) * 0.85))
        rotation = math.cos(angle)

        width = max(1, int(
            height * 2 * img.width / img.height
            * abs(rotation)
        ))
        width = min(width, cols - 2)

        frame = img.resize((width, height))

        if rotation < 0:
            frame = frame.transpose(
                Image.Transpose.FLIP_LEFT_RIGHT
            )

        output = ["\033[H\033[40m"]
        output.append("\n" * max(0, (rows-height)//2))

        for y in range(height):
            output.append(" " * ((cols-width)//2))

            for x in range(width):
                r, g, b = frame.getpixel((x, y))
                light = 0.45 + 0.55 * abs(rotation)
                r, g, b = [int(v*light) for v in (r,g,b)]

                output.append(
                    f"\033[38;2;{r};{g};{b}m█"
                )

            output.append("\033[0m\033[K\n")

        output.append("\033[J")
        sys.stdout.write("".join(output))
        sys.stdout.flush()

        angle += 0.045
        time.sleep(0.033)

except KeyboardInterrupt:
    pass

finally:
    print("\033[0m\033[?25h\033[2J\033[H")