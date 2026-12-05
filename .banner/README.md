How the banner is made: a Game of Life world that wraps at the edges, with eight
spaceships in three lanes. Ships move 2 cells every 4 steps, so after 160 steps
(2 x 80 columns) every ship is back where it started and the GIF loops with no jump.

    uv run --with numpy python design.py          # checks the loop
    uv run --with numpy --with pillow python render.py 2 banner.gif

text.png comes from text.html screenshotted with headless Chrome (transparent background, 2x).
