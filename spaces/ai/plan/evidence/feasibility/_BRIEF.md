# Feasibility brief (shared)

Context: a self-study path through AI whose hands-on exercises must run on an ordinary laptop. We need real evidence that scaled-down versions of key exercises run fast on a weak CPU and still show the lesson. This machine has 2 CPU cores and 7 GB RAM, no GPU — a worst-case laptop. Another job uses the other core, so restrict yourself to ONE thread (export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1; torch.set_num_threads(1)).

Setup: work in /home/claude/ai-path/evidence/feasibility/. Already installed: numpy, torch (CPU), scikit-learn. matplotlib may need `pip install --break-system-packages matplotlib`. A names list is at /home/claude/ai-path/evidence/feasibility/names.txt (one name per line). The shell's network reaches only package registries and GitHub.

For each exercise: write a small standalone script (a few dozen to ~250 lines, readable, the kind a learner would write), run it, record wall-clock time and the evidence that the lesson is visible. Budget: each script finishes in under 10 minutes on one thread; if the first configuration doesn't show the lesson, try up to three others and record what failed. Run long scripts in the background with output to a log and poll, so you don't hit command timeouts.

Write results to the results file named in your task with: a hardware line (CPU model from /proc/cpuinfo, 1 thread), then one section per exercise: script filename, final configuration, wall-clock seconds, the evidence (measured numbers), a one-line verdict "lesson visible: yes/partly/no", and what you tried that failed. Report measured numbers only — never tidy or guess. Write the results file incrementally (after each exercise) so partial work survives an interruption.

Return to the caller only: the results path and a table of exercise / seconds / verdict in under 150 words.
