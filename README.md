# Python Quest: Zero to Hero

An interactive path from your first `print()` to training a medical-imaging detector.
Python runs in your browser ([Pyodide](https://pyodide.org)), so there is nothing to install.

**Live:** https://suducodes.github.io/Python-Quest/

## How it works

- **13 worlds, 77 lessons.** Worlds 1–6 build the foundation: printing, variables, loops, collections, functions, errors, classes, files and algorithms. Worlds 7–13 are the Hero Arc: NumPy, neural networks from scratch, YOLO detection logic, then PyTorch and YOLO on a Colab GPU.
- **Every foundation lesson has four steps:** **Learn** the idea, **Try** live code, **Predict** what a snippet prints, then **Code** a challenge that is checked instantly. The checker re-runs your code with other inputs, so typing in the answer by hand won't pass.
- **Help unlocks gradually.** The plan is always there. The hint unlocks after one failed check, the solution after two.
- **Game layer.** You earn XP, keep a daily streak and fight a boss at the end of each world. Clearing a world (80% of its lessons plus the boss) raises your rank from Zero up to Hero.
- **Spaced review.** Each challenge you solve comes back after 1, 3, 7, 21 and 60 days, and you rewrite it from memory.
- **Playground.** Free-form Python with numpy, pandas and the rest of Pyodide's packages.

Your progress is saved in your browser. Use **Export / Import progress** in the footer to move it between devices.

## Project layout

```
index.html          app shell
css/app.css         styles
js/app.js           editor, Python worker, router, XP / ranks / review
js/content.js       GENERATED lesson data + checker harness
tools/basics.py     foundation worlds 1-6 (concept, example, quiz, challenge, tests, solution)
tools/harness.py    the Python checker used in the browser AND at build time
tools/build.py      merges source/original.html (the 7-day gym) as worlds 7-13 and validates everything
source/original.html  the original "Python to Medical-Imaging AI in 7 Days" gym
```

## Editing lessons

```
python tools/build.py
```

The build fails unless every solution passes its own checks, every quiz answer matches the snippet's real output, and every example runs without crashing.
