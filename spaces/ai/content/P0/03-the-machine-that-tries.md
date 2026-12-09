---
title: The machine that tries
---

Here is a town the size of a postage stamp. The solid squares are walls and cannot be crossed. The circle marked S is where we start, the gold one marked G is where we want to be, and a move is a step to a square next to the one we stand on, up, right, down or left, never through a wall. A path is a list of moves. The best path is the one with the fewest.

:::widget maze x=3 y=0
The goal is three steps from the start. Before you run it, say how many squares you expect the machine to try.
:::

The machine has no sense of direction. It tries. From the start it tries each move it can make; then from each square it reached it tries each move, nearer squares first, and it never returns to a square already tried. Press *run it* and the squares fill in the order they are tried. Each carries its number, and the colors alternate {red: red} and {blue: blue}, so that a band of one color is one step farther from the start than the band before. When the square tried is the goal, the machine stops. Each square remembers where it was reached from, so the way back is found by following those memories from G to S, and it is drawn in {gold: gold}.

The count under the board leaves out the start. For this goal it says 5, and the goal is only 3 steps away. Two of the five tries went down the left edge, away from G, and the machine could not know that before it tried them. The tried region spreads in every direction at once, because any square might be the nearer one.

The same machine is written below as a cell, and you need read only its shape. The grid is seven rows of text with `#` for a wall. The goal is a column and a row, counted from 0. A list holds the squares tried, the start first, and for each square in the list the four moves are looked at in turn. A move is tried if it stays on the grid, is not a wall, and has not been tried; the new square goes to the end of the list, so nearer squares always come before farther ones. Nothing more is added once the goal is in.

:::python
grid = ["S...#....",
        ".##.#.##.",
        ".#..#..#.",
        ".#.####..",
        ".#......#",
        ".####.##.",
        "........."]
goal = (3, 0)                      # column, row

parent = {(0, 0): None}            # where each tried square was reached from
tried = [(0, 0)]                   # squares in the order they are tried
for c, r in tried:
    for dc, dr in [(0, -1), (1, 0), (0, 1), (-1, 0)]:
        a, b = c + dc, r + dr
        if 0 <= a < 9 and 0 <= b < 7 and grid[b][a] != "#" and (a, b) not in parent and goal not in parent:
            parent[(a, b)] = (c, r)
            tried.append((a, b))

print(len(tried) - 1, "squares tried")
print("goal reached" if goal in parent else "goal never reached")
:::

Run it and it prints 5 squares tried, the count on the board. Change the goal to `(6, 2)` and it prints 40, every open square except the start: the goal sits at the end of a long winding corridor, and the machine tries everything along the way. The way back is 24 steps. A far goal costs many more tries than a near one.

Pressing a square on the board moves the goal there. Pressing *the goal* in the sentence under the board changes what a press does, so that it adds or removes a wall.

:::try P3 answer="29; 40" ask="Squares tried, bottom right then column 6, row 2"
**Before you turn the page.** Predict how many squares the machine tries before it touches a goal at the bottom right corner, column 8 and row 6, and then for a goal at column 6, row 2. Check both on the board. Then add walls so that the shortest way to the goal is longer, and predict the count again before you run it.

:::hint
The machine stops when the goal is tried. What decides how many squares are tried before then?
:::
:::hint
Every square nearer than the goal gets tried before it, and some farther squares get tried too, those reached in the same band.
:::
:::solution
The bottom right corner costs 29 tries and is 14 steps away. Column 6, row 2 costs 40, every open square, and is 24 steps away. The second is dearer because the only way to it is a long corridor, and the machine must pass every square of that corridor and everything off to its sides on the way.

A wall that lengthens the shortest path pushes the goal into a later band, so the machine usually tries more squares before it reaches it. Not always: a wall across a dead end the machine would have explored takes those squares out of the count.
:::
:::taught
The machine's cost is the number of squares it tries, and that grows with how far away the goal is.
:::
:::
