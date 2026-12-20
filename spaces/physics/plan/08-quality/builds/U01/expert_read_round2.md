# U01 expert read, round 2

Scope: the 12 files in content/U01/. I reran every number by script, ran the `:::python` block, and evaluated the fig code (tick labels, positions, coordinates) in node.

Rechecked and correct: all worked arithmetic in 01-12, including:
- Moon diameter 3.3e6 m, 46,000 Moons, 1.9° thumb.
- Tile and cube scaling, Earth area 5.1e14 m².
- Fall time 0.45 s against the 0.64 s coin, pendulum 0.226 s and ratio 6.29.
- Salt grains, 6 million and 2 to 31 million.
- Room 1.25e27, breaths 6e8 with bounds 4.4e8 to 9.5e8.
- Mean 14.2, sd 0.29, spread 0.13, combined gap 0.198.
- Planet slope 1.4998 for both the two-point and the six-point fit.
- Kettle 168 s, bottle 592 W/m².
- Sun 3.96e26 W, Earth catch 1.8e17 W, coal lifetime 4.7e3 yr, error band 3,000 to 7,000 yr, 1.3e19 kg/s.

Both `answer=` values are right (P3: 1e9 and 1e6; P6: 1.5). The Python block prints `14.2 0.29 0.13` then `1.42 0.013`, as the text says. The log-scale figure's labels and positions are correct.

## Findings

1. **09-a-line-on-log-paper.md, figure ("Area, $L^2$, against length $L$ on log–log axes…").** The axes have unequal decade lengths: x is 100 px per decade (`lx`) and y is 38 px per decade (`ly`). The drawn "run of one factor of ten" is 100 px and the "rise of two" is 76 px. The drawn L² line therefore climbs at 0.76 and the L line at 0.38. The caption and the text ("its slope is its exponent") are true only when a decade is the same length on both axes. As drawn, the rise looks shorter than the run, which contradicts "a rise of two".
   Correction: use equal pixels per decade on both axes, for example `ly=v=>166-Math.log10(v)*38` with `lx=v=>56+Math.log10(v)*38`, or enlarge the figure. Alternatively add "decades are drawn unequal here; count decades, not pixels".

2. **03-the-angle-of-a-thumb.md, `:::move "do the same to both sides"`, and the paragraph before it ("The equals sign says… dividing both by it").** "Whatever you do to one name, do to the other, and it stays true" and "dividing both by it" are false for division by zero. Dividing by a quantity that is zero turns a true equation into nonsense.
   Correction: "…multiply or divide both by the same nonzero quantity".

3. **07-how-many.md, "A mole of any gas at room temperature fills about 24 liters".** The molar volume depends on pressure as well as temperature. 24 L holds at about 1 atm and 20 °C, and "any gas" is the ideal-gas approximation.
   Correction: "at room temperature and ordinary air pressure, a mole of gas fills about 24 liters".

4. **11-a-sun-of-coal.md, P8 ("From the numbers in the ledger on the last page…") against 12's ledger.** The solution needs 3.2e7 s per year, which the ledger does not list. A reader working only from the ledger cannot finish the problem as worded. The text above the problem gives 3.2e7, but the problem says to close the chapter.
   Correction: add "1 year = 3.2×10⁷ s" to the ledger's Sun section, or drop "from the numbers in the ledger".

## Not verified

The `cubes()` figure in 05 has a cls function that marks `k==1` as the top layer. I could not check from the files that `k==1` is the top layer, so the caption's "top layer … four of the eight cubes" depends on the renderer. Every count in the figure text (1 cube and 6 faces, 8 cubes and 24 faces) is right.

## Verdict

**PASS.** I found no wrong physics, no wrong arithmetic and no wrong `answer=`. There are four minor findings: one figure-scale mismatch and three small overstatements.
