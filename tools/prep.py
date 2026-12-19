# Interview Prep track (3 days), shown at #/prep. Small steps that build up to the
# "align sensor readings to fixed time intervals" interview question. Same lesson format as basics.py.
from basics import L, c
from prep_more import MORE


def talk(id, title, concept, task, checklist):
    return dict(id=id, title=title, level=1, concept=concept, example="", quiz=None, task=task, starter="",
                plan=[], hint="", tests="", solution="", kind="project", boss=False, checklist=checklist)


WORLDS = []

# ================================================================= DAY 1
WORLDS.append(dict(n=14, label="Day 1", title="Think like a coder: loops", icon="🔁", rank="Prep",
    goal="Stop freezing at the start of a loop. Every problem today uses the same 3 questions: what do I remember, what do I do with each item, what is the answer.",
    lessons=[
L("p1l1", "Solve it by hand first: the 3 questions", 1,
"Most people get stuck because they start typing code **before they know what the code should do**. Coders do it the other way round.\n\n**Step 1: solve it by hand.** Pretend you are the computer and can only look at ONE item at a time. Say out loud what you do with each item.\n\n**Step 2: answer the 3 questions.**\n- **Remember:** what must I keep track of while I walk through the items? This goes BEFORE the loop.\n- **Each item:** what do I do with one item? This goes INSIDE the loop (indented).\n- **Answer:** what do I give back at the end? This goes AFTER the loop (not indented).\n\n**Step 3: turn each answer into one or two lines of Python.**\n\nExample: add up `[12, 15, 9]` by hand. In your head you start at 0. See 12, now 12. See 15, now 27. See 9, now 36. Answer: 36.\n- Remember: a running total that starts at 0, so `total = 0`\n- Each item: add it to the total, so `total = total + v`\n- Answer: the total, so `print(total)`\n\nA **trace table** is how you check yourself on paper. One row per loop step:\n\n```\nv     total\n-     0        (before the loop)\n12    12\n15    27\n9     36       (loop ends, print 36)\n```",
r'''
values = [12, 15, 9]
total = 0                # Remember (before the loop)
for v in values:         # walk through each item
    total = total + v    # Each item (inside the loop)
    print("saw", v, "-> total is now", total)
print("Answer:", total)  # Answer (after the loop)
''',
dict(code=r'''
total = 0
for v in [2, 4, 6]:
    total = total + v
print(total)
''', options=["12", "6", "2\n6\n12", "0"], answer=0, why="The `print` is NOT indented, so it is after the loop and runs once, at the end."),
"`readings` holds heart-rate readings. Store their sum in a variable `total` and print it. Use a loop, not `sum()`.",
r'''
readings = [72, 75, 71, 80]
# Remember:
# Each item:
# Answer:
''',
["Remember: `total = 0` before the loop.", "Each item: `for r in readings:` and then, indented, `total = total + r`.", "Answer: `print(total)` with NO indent, so it runs once."],
"Write the three comment lines in English first, then put one line of code under each comment.",
r'''
assert "sum(" not in _src, "Do it with a loop this time, not sum()."
assert total == 298, f"total should be 298, got {total}"
ns, out = _rerun(readings=[1, 2, 3])
assert ns["total"] == 6, "With readings = [1, 2, 3] your total should be 6. Did you type the answer by hand?"
ns, out = _rerun(readings=[])
assert ns["total"] == 0, "With no readings the total should be 0."
''',
r'''
readings = [72, 75, 71, 80]
total = 0
for r in readings:
    total = total + r
print(total)
'''),

L("p1l2", "Count pattern: how many match?", 1,
"Counting is the same 3 questions with an `if` inside.\n- Remember: a counter that starts at 0, so `count = 0`\n- Each item: IF it matches, add 1: `if v > 100:` then `count += 1`\n- Answer: the counter\n\n`count += 1` is short for `count = count + 1`.\n\nBy hand: count the values above 100 in `[90, 120, 101, 80]`. 90 no (still 0). 120 yes (1). 101 yes (2). 80 no (2). Answer: 2.\n\n**The key idea:** the loop makes sure you LOOK at every item. The `if` decides whether that item COUNTS.",
r'''
values = [90, 120, 101, 80]
count = 0
for v in values:
    if v > 100:
        count += 1
        print(v, "is above 100, count =", count)
    else:
        print(v, "is not above 100")
print("Answer:", count)
''',
dict(code=r'''
count = 0
for ch in "sensor":
    if ch == "s":
        count += 1
print(count)
''', options=["2", "1", "6", "0"], answer=0, why="A string is looped one letter at a time: s, e, n, s, o, r. The letter s appears twice."),
"An IMU reading above `limit` means the patient moved. Count how many `readings` are **greater than** `limit`, store it in `moves` and print it.",
r'''
readings = [0.1, 0.9, 0.2, 1.4, 0.7, 1.1]
limit = 0.8
# Remember:
# Each item:
# Answer:
''',
["Remember: `moves = 0`.", "Each item: `for r in readings:` then `if r > limit:` then `moves += 1` (two indents deep).", "Answer: `print(moves)` after the loop."],
"By hand first: 0.9, 1.4 and 1.1 are above 0.8, so the answer should be 3.",
r'''
assert moves == 3, f"moves should be 3, got {moves}"
ns, out = _rerun(readings=[5, 1, 5], limit=4)
assert ns["moves"] == 2, "With readings [5, 1, 5] and limit 4, moves should be 2."
ns, out = _rerun(readings=[0.8, 0.8], limit=0.8)
assert ns["moves"] == 0, "Greater than means strictly above: 0.8 is not above 0.8."
''',
r'''
readings = [0.1, 0.9, 0.2, 1.4, 0.7, 1.1]
limit = 0.8
moves = 0
for r in readings:
    if r > limit:
        moves += 1
print(moves)
'''),

L("p1l3", "Best pattern: the biggest, and where it is", 2,
"To find the biggest, remember the **best so far**. Start it at the FIRST item, not at 0 (if every value is negative, 0 would wrongly win).\n- Remember: `best = values[0]`\n- Each item: if it beats the best, replace the best\n- Answer: best\n\nTo also know **where** it is, remember the position too. `enumerate()` gives you the position and the item together:\n\n```\nfor i, v in enumerate(values):\n    # i is 0, 1, 2, ... and v is the item at that position\n```\n\nTrace for `[3, 9, 4]`:\n\n```\ni  v   best  best_i\n-  -   3     0        (start with the first item)\n0  3   3     0        3 > 3? no\n1  9   9     1        9 > 3? yes, replace\n2  4   9     1        4 > 9? no\n```",
r'''
values = [3, 9, 4]
best = values[0]
best_i = 0
for i, v in enumerate(values):
    if v > best:
        best = v
        best_i = i
print("biggest", best, "at position", best_i)
''',
dict(code=r'''
best = 0
for v in [-5, -2, -9]:
    if v > best:
        best = v
print(best)
''', options=["0", "-2", "-9", "-5"], answer=0, why="Classic bug: no negative number beats 0, so the 'answer' 0 is not even in the list. Start with values[0] instead."),
"Find the peak ultrasound value **without** `max()`. Store the value in `peak` and its position in `peak_i`. If the peak appears twice, keep the first one.",
r'''
values = [12, 18, 15, 18, 9]
''',
["Remember: `peak = values[0]` and `peak_i = 0`.", "Each item: `for i, v in enumerate(values):` and `if v > peak:` replace both.", "Use `>` not `>=`, so a later equal value does not replace the first one."],
"Your trace should show peak changing only once: from 12 to 18 at position 1.",
r'''
assert "max(" not in _src, "Do it without max()."
assert peak == 18 and peak_i == 1, f"Expected peak 18 at position 1, got {peak} at {peak_i}"
ns, out = _rerun(values=[-4, -1, -7])
assert ns["peak"] == -1 and ns["peak_i"] == 1, "With [-4, -1, -7] the peak is -1 at position 1. Did you start at 0 instead of values[0]?"
ns, out = _rerun(values=[5])
assert ns["peak"] == 5 and ns["peak_i"] == 0, "A list with one item: that item is the peak, at position 0."
''',
r'''
values = [12, 18, 15, 18, 9]
peak = values[0]
peak_i = 0
for i, v in enumerate(values):
    if v > peak:
        peak = v
        peak_i = i
print(peak, peak_i)
'''),

L("p1l4", "Collect pattern: build a new list", 1,
"When the answer is a **list**, start with an empty list and `.append()` to it.\n- Remember: `result = []`\n- Each item: work out the new thing and `result.append(new_thing)`. Put it inside an `if` to keep only some items (that is called **filtering**).\n- Answer: result\n\nExample: seconds to milliseconds, `[0, 0.5, 1.2]` becomes `[0, 500.0, 1200.0]`.\n\nThe short form, a **list comprehension**, does the same in one line. Read it like English: \"t times 1000, for each t in times\".\n\n```\nms = [t * 1000 for t in times]\ngood = [v for v in values if v > 0]\n```\n\nLearn the loop first. The one-liner is a bonus.",
r'''
times = [0, 0.5, 1.2]
ms = []
for t in times:
    ms.append(t * 1000)
print(ms)
print([t * 1000 for t in times])
''',
dict(code=r'''
out = []
for v in [1, 2, 3, 4]:
    if v % 2 == 0:
        out.append(v * 10)
print(out)
''', options=["[20, 40]", "[10, 20, 30, 40]", "[2, 4]", "[10, 30]"], answer=0, why="Only the even numbers (2 and 4) pass the `if`, and each is multiplied by 10."),
"The EM tracker sometimes gives a bad reading of `-1`. Build `clean`: every reading except the `-1`s, in the same order. Then build `scaled`: each clean value times 10.",
r'''
readings = [1.2, -1, 1.3, 1.25, -1, 1.4]
''',
["`clean = []`, loop, `if r != -1:` then `clean.append(r)`.", "`scaled = []`, loop over `clean`, append `v * 10`."],
"Two separate collect loops, one after the other. The second one loops over `clean`, not `readings`.",
r'''
assert clean == [1.2, 1.3, 1.25, 1.4], f"clean should be [1.2, 1.3, 1.25, 1.4], got {clean}"
assert scaled == [v * 10 for v in clean], f"scaled should be each clean value times 10, got {scaled}"
ns, out = _rerun(readings=[-1, 5, -1])
assert ns["clean"] == [5] and ns["scaled"] == [50], "With [-1, 5, -1]: clean should be [5] and scaled [50]."
''',
r'''
readings = [1.2, -1, 1.3, 1.25, -1, 1.4]
clean = []
for r in readings:
    if r != -1:
        clean.append(r)
scaled = []
for v in clean:
    scaled.append(v * 10)
print(clean, scaled)
'''),

L("p1l5", "Loop over positions: compare neighbours", 2,
"Sometimes you need an item AND the one next to it, for example: how much time passed between two readings? Then loop over **positions** with `range()`.\n\n`range(n)` gives 0, 1, ..., n-1. `range(1, n)` starts at 1. `len(values)` is how many items there are.\n\nTo compare each item with the one before it:\n\n```\nfor i in range(1, len(values)):\n    change = values[i] - values[i - 1]\n```\n\nIt starts at 1 because position 0 has nothing before it. This is the number one place people get an `IndexError`. Always ask: **what are the first and the last `i`, and do `values[i - 1]` and `values[i]` both exist for them?**\n\nCheck for `values = [10, 13, 11]` (3 items), so `i` is 1 then 2:\n- i = 1: values[1] - values[0] = 13 - 10 = 3\n- i = 2: values[2] - values[1] = 11 - 13 = -2",
r'''
values = [10, 13, 11]
for i in range(1, len(values)):
    print("i =", i, ":", values[i], "-", values[i - 1], "=", values[i] - values[i - 1])
''',
dict(code=r'''
t = [0, 10, 25]
for i in range(1, len(t)):
    print(t[i] - t[i - 1])
''', options=["10\n15", "0\n10\n25", "10\n25", "10\n15\n-25"], answer=0, why="i takes 1 and 2: 10 - 0 = 10, then 25 - 10 = 15."),
"`times` are the timestamps (ms) of sensor readings. Build `gaps`: each timestamp minus the one before it. Then count how many gaps are **bigger than** `interval` and store that in `missed` (a big gap means readings were dropped).",
r'''
times = [0, 10, 20, 45, 55, 80]
interval = 10
''',
["`gaps = []` then `for i in range(1, len(times)):` append `times[i] - times[i - 1]`.", "Then the count pattern over `gaps`: `missed = 0`, `if g > interval: missed += 1`."],
"By hand: 10, 10, 25, 10, 25. Two of them are bigger than 10.",
r'''
assert gaps == [10, 10, 25, 10, 25], f"gaps should be [10, 10, 25, 10, 25], got {gaps}"
assert missed == 2, f"missed should be 2, got {missed}"
ns, out = _rerun(times=[5], interval=10)
assert ns["gaps"] == [] and ns["missed"] == 0, "With one timestamp there are no gaps: gaps [] and missed 0."
ns, out = _rerun(times=[0, 3, 30], interval=5)
assert ns["gaps"] == [3, 27] and ns["missed"] == 1, "With times [0, 3, 30] and interval 5: gaps [3, 27] and missed 1."
''',
r'''
times = [0, 10, 20, 45, 55, 80]
interval = 10
gaps = []
for i in range(1, len(times)):
    gaps.append(times[i] - times[i - 1])
missed = 0
for g in gaps:
    if g > interval:
        missed += 1
print(gaps, missed)
'''),

L("p1l6", "while loops: walk until something is true", 2,
"A `for` loop walks through **every** item. A `while` loop keeps going **as long as a condition is true**, so you decide when to stop. Use it when you do not know in advance how many steps you need.\n\nEvery while loop has 3 parts. Forget one and it breaks:\n- **Start:** set your position, e.g. `i = 0`\n- **Condition:** keep going while something is true, e.g. `while i < len(times) and times[i] < 30:`\n- **Move:** change something every step, e.g. `i += 1`. Forget this and you get an infinite loop.\n\nThe order inside the condition matters. `i < len(times)` comes FIRST, so Python never looks at `times[i]` once `i` is past the end. (`and` stops at the first False.)\n\nThis \"walk a position forward until...\" idea is exactly what the sensor-alignment question needs on Day 3.",
r'''
times = [0, 10, 20, 45, 55]
i = 0
while i < len(times) and times[i] < 30:
    print("times[" + str(i) + "] =", times[i], "is before 30, move on")
    i += 1
print("stopped at i =", i)
''',
dict(code=r'''
n = 100
steps = 0
while n > 10:
    n = n // 2
    steps += 1
print(n, steps)
''', options=["6 4", "12 3", "10 4", "6 3"], answer=0, why="100 → 50 → 25 → 12 → 6. That is 4 halvings; 6 is not above 10, so the loop stops."),
"`times` is sorted. Using a **while loop**, find the position `i` of the first timestamp that is **greater than or equal to** `t`. If every timestamp is smaller than `t`, `i` should end up equal to `len(times)`.",
r'''
times = [0, 10, 20, 45, 55]
t = 30
''',
["Start: `i = 0`.", "Condition: `while i < len(times) and times[i] < t:`", "Move: `i += 1`. After the loop, `i` is the answer."],
"Keep moving while the current timestamp is still too small. You stop at the first one that is big enough (or at the end).",
r'''
assert "while" in _src, "Use a while loop for this one."
assert i == 3, f"For t = 30 the first timestamp >= 30 is 45 at position 3, you got i = {i}"
for tt, want in [(0, 0), (10, 1), (11, 2), (55, 4), (99, 5)]:
    ns, out = _rerun(t=tt)
    assert ns["i"] == want, f"For t = {tt} expected i = {want}, got {ns['i']}"
''',
r'''
times = [0, 10, 20, 45, 55]
t = 30
i = 0
while i < len(times) and times[i] < t:
    i += 1
print(i)
'''),

L("p1l7", "Nested loops: every pair", 3,
"A loop inside a loop: for each step of the outer loop, the inner loop runs **all the way through**. Like a clock: the minute hand goes all the way round for every hour.\n\n```\nfor a in [1, 2]:\n    for b in [\"x\", \"y\"]:\n        print(a, b)\n```\n\nThis prints `1 x`, `1 y`, `2 x`, `2 y`.\n\nTo look at **every pair once** (never an item with itself, never the same pair twice), start the inner loop one past the outer one:\n\n```\nfor i in range(len(v)):\n    for j in range(i + 1, len(v)):\n        # v[i] and v[j] are one pair\n```\n\nFor 3 items the pairs are (0, 1), (0, 2), (1, 2).",
r'''
v = ["a", "b", "c"]
for i in range(len(v)):
    for j in range(i + 1, len(v)):
        print("pair", i, j, ":", v[i], v[j])
''',
dict(code=r'''
count = 0
for i in range(3):
    for j in range(4):
        count += 1
print(count)
''', options=["12", "7", "3", "4"], answer=0, why="The inner loop runs 4 times for each of the 3 outer steps: 3 × 4 = 12."),
"Two-sum, a very common interview question: count how many **pairs** at different positions in `nums` add up to `target`. Store it in `pairs`.",
r'''
nums = [2, 7, 4, 5, 1, 6]
target = 9
''',
["Remember: `pairs = 0`.", "Outer: `for i in range(len(nums)):` Inner: `for j in range(i + 1, len(nums)):`", "Each pair: `if nums[i] + nums[j] == target: pairs += 1`."],
"By hand: 2 + 7 and 4 + 5. So the answer is 2.",
r'''
assert pairs == 2, f"Expected 2 pairs (2 + 7 and 4 + 5), got {pairs}"
ns, out = _rerun(nums=[3, 3, 3], target=6)
assert ns["pairs"] == 3, "With [3, 3, 3] and target 6 there are 3 pairs: positions (0,1), (0,2), (1,2). Did you start j at i + 1?"
ns, out = _rerun(nums=[5], target=10)
assert ns["pairs"] == 0, "One number cannot pair with itself: expect 0."
''',
r'''
nums = [2, 7, 4, 5, 1, 6]
target = 9
pairs = 0
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == target:
            pairs += 1
print(pairs)
'''),

L("p1l8", "BOSS: moving average (smooth a noisy signal)", 3,
"Real sensor data is noisy. A **moving average** smooths it: take `k` readings in a row (a **window**), average them, slide one step right, repeat.\n\n**Step 1: a slice.** `values[0:3]` means \"start at position 0, stop BEFORE 3\". You get 3 items.\n\n**Step 2: slide it by hand.** For `values = [2, 4, 6, 8, 10]` and a window of 3:\n\n```\nstart i   slice          window\n0         values[0:3]    [2, 4, 6]\n1         values[1:4]    [4, 6, 8]\n2         values[2:5]    [6, 8, 10]\n```\n\n**Step 3: spot the pattern.** The first number is where the window starts, call it `i`. The second is always 3 more, so `i + 3`. The window size is called `k`, so every row is the SAME line: `values[i:i + k]`. Only `i` changes, and a loop can change `i` for you.\n\n**Step 4: where does `i` stop?** Above there are 5 values and `i` went 0, 1, 2: that is 3 windows, which is 5 - 3 + 1. In general `range(len(values) - k + 1)`. One more step would give a window with only 2 items.\n\n**Step 5: the 3 questions.** Remember: an empty list. Each `i`: cut the window, average it (`sum(window) / k`), append. Answer: the list.\n\nRun the example below and watch the window slide. It prints the windows only. Averaging and collecting them is your part.",
r'''
values = [2, 4, 6, 8, 10]
k = 3
for i in range(len(values) - k + 1):
    window = values[i:i + k]
    print("i =", i, "-> values[", i, ":", i + k, "] =", window)
''',
dict(code=r'''
v = [10, 20, 30, 40, 50]
print(v[1:3])
''', options=["[20, 30]", "[10, 20, 30]", "[20, 30, 40]", "[20]"], answer=0, why="Start at position 1 (20), stop BEFORE position 3, so you get positions 1 and 2."),
"Build `smooth`: the moving average of `values` with window size `k`. You may use `sum()` here. Do not round.",
r'''
values = [2, 4, 6, 8, 10, 3]
k = 3
''',
["Remember: `smooth = []`.", "Positions: `for i in range(len(values) - k + 1):`", "Each position: `window = values[i:i + k]`, then append `sum(window) / k`."],
"6 values and k = 3 gives 6 - 3 + 1 = 4 windows. The last window is [8, 10, 3].",
r'''
assert smooth == [4.0, 6.0, 8.0, 7.0], f"Expected [4.0, 6.0, 8.0, 7.0], got {smooth}"
ns, out = _rerun(k=2)
assert ns["smooth"] == [3.0, 5.0, 7.0, 9.0, 6.5], "With k = 2 expected [3.0, 5.0, 7.0, 9.0, 6.5]"
ns, out = _rerun(values=[1, 2], k=3)
assert ns["smooth"] == [], "Fewer values than k means no full window: []"
''',
r'''
values = [2, 4, 6, 8, 10, 3]
k = 3
smooth = []
for i in range(len(values) - k + 1):
    window = values[i:i + k]
    smooth.append(sum(window) / k)
print(smooth)
''', boss=True),
]))

# ================================================================= DAY 2
WORLDS.append(dict(n=15, label="Day 2", title="Data shapes: tuples, dicts, functions, text", icon="🗂️", rank="Prep",
    goal="Interview data comes as lists of (time, value) pairs, dicts and text lines. Today you learn to unpack, look up, group, parse and sort it, and to wrap steps in functions.",
    lessons=[
L("p2l1", "Tuples and unpacking: (time, value) pairs", 1,
"A **tuple** is a small fixed group of values in round brackets: `(0, 12)`. Interview data often comes as a **list of tuples**, like `[(0, 12), (30, 15)]`, which means (timestamp, value) pairs.\n\nGet the parts by position: `pair[0]` is the time and `pair[1]` is the value. `readings[-1]` is the LAST item of a list.\n\nNicer: **unpack** them straight into names:\n\n```\nt, v = (0, 12)          # now t is 0 and v is 12\nfor t, v in readings:   # unpack every pair as you loop\n```\n\nUnpacking in the `for` line is the single most useful trick for this interview. Name things by meaning (`t, v`), not `a, b`.",
r'''
ultrasound = [(0, 12), (30, 15)]
for t, v in ultrasound:
    print("at time", t, "the value was", v)
first = ultrasound[0]
print(first, first[0], first[1])
print("last reading:", ultrasound[-1])
''',
dict(code=r'''
data = [(0, 1.2), (20, 1.3)]
print(data[1][0])
''', options=["20", "1.2", "0", "(20, 1.3)"], answer=0, why="`data[1]` is the second tuple, (20, 1.3). Then `[0]` of that tuple is 20."),
"From `imu`, build two lists: `times` (all the timestamps) and `values` (all the values), in order. Also store the **last** timestamp in `last_t`.",
r'''
imu = [(0, 0.1), (10, 0.2), (20, 0.3)]
''',
["`times = []` and `values = []`.", "`for t, v in imu:` and append to each list.", "`last_t = imu[-1][0]`: the last tuple, then its first part."],
"It is the collect pattern twice, inside one loop.",
r'''
assert times == [0, 10, 20], f"times should be [0, 10, 20], got {times}"
assert values == [0.1, 0.2, 0.3], f"values should be [0.1, 0.2, 0.3], got {values}"
assert last_t == 20, f"last_t should be 20, got {last_t}"
ns, out = _rerun(imu=[(5, 9)])
assert ns["times"] == [5] and ns["values"] == [9] and ns["last_t"] == 5, "With imu = [(5, 9)]: times [5], values [9], last_t 5."
''',
r'''
imu = [(0, 0.1), (10, 0.2), (20, 0.3)]
times = []
values = []
for t, v in imu:
    times.append(t)
    values.append(v)
last_t = imu[-1][0]
print(times, values, last_t)
'''),

L("p2l2", "Search: the value at a given time", 2,
"Searching = loop + `if` + **stop when found**. Use a variable that starts as `None` (Python's \"nothing\") and `break` out of the loop when you find it:\n\n```\nfound = None\nfor ti, vi in readings:\n    if ti == 20:\n        found = vi\n        break        # stop the loop, we are done\n```\n\nIf the loop ends without finding it, `found` is still `None`.\n\nAlways decide up front **what to answer when it is not there**. Interviewers love asking that.\n\n**Name trap:** if your target time is called `t`, do NOT also call the loop variable `t`. The loop would overwrite your target. Use `ti, vi` (\"time i, value i\") for the loop.",
r'''
readings = [(0, 5), (10, 6), (20, 7)]
found = None
for ti, vi in readings:
    print("checking time", ti)
    if ti == 10:
        found = vi
        break
print("found:", found)
''',
dict(code=r'''
found = None
for t, v in [(0, 5), (10, 6)]:
    if t == 15:
        found = v
        break
print(found)
''', options=["None", "6", "5", "15"], answer=0, why="No reading has time 15, so `found` is never changed and stays None."),
"Find the value of `em_tracker` at time `t` and store it in `value`. If there is no reading at exactly that time, `value` must be `None`.",
r'''
em_tracker = [(0, 1.2), (20, 1.3)]
t = 20
''',
["`value = None` before the loop.", "`for ti, vi in em_tracker:` (not `t`, that is your target).", "`if ti == t:` then `value = vi` and `break`."],
"The checker also tries t = 0 and t = 10. For t = 10 there is no reading, so value stays None.",
r'''
assert value == 1.3, f"At t = 20 the value is 1.3, got {value}"
ns, out = _rerun(t=0)
assert ns["value"] == 1.2, "At t = 0 the value is 1.2"
ns, out = _rerun(t=10)
assert ns["value"] is None, "There is no reading at t = 10, so value must be None"
''',
r'''
em_tracker = [(0, 1.2), (20, 1.3)]
t = 20
value = None
for ti, vi in em_tracker:
    if ti == t:
        value = vi
        break
print(value)
'''),

L("p2l3", "Dictionaries: instant lookup by key", 2,
r"""A **dict** is a two-column table. You give it the left column (the **key**) and it hands you the right column (the **value**).

```
key (time)    value (reading)
    0             1.2
   20             1.3
```

**Way 1: write it directly.** Curly brackets `{ }`, each pair as `key: value`, commas between pairs.

```
em = {0: 1.2, 20: 1.3}
```

**Way 2: start empty and add pairs one at a time.** `{}` is an empty dict. `d[key] = value` writes one row into the table.

```
em = {}            # {}
em[0] = 1.2        # {0: 1.2}
em[20] = 1.3       # {0: 1.2, 20: 1.3}
em[20] = 9.9       # {0: 1.2, 20: 9.9}   same key: the value is replaced
```

**Way 3: build it from a list with a loop.** This is Way 2, with the loop typing the lines for you. Your data usually arrives as a list of (time, value) pairs:

```
pairs = [(0, 1.2), (20, 1.3)]

em = {}                 # 1. start empty, BEFORE the loop
for t, v in pairs:      # 2. take one pair: t is the time, v is the value
    em[t] = v           # 3. write that row into the table
```

Trace it:

```
round     t     v      em after this round
start     -     -      {}
  1       0     1.2    {0: 1.2}
  2      20     1.3    {0: 1.2, 20: 1.3}
```

Read `em[t] = v` as "in `em`, under `t`, store `v`". The key goes inside `[ ]`, the value goes after `=`.

**Getting a value back** (no loop needed):

- `em[20]` gives 1.3, but crashes with `KeyError` if the key is missing
- `em.get(10)` gives `None` if the key is missing, so it is safe
- `em.get(10, 0)` gives 0 if missing
- `20 in em` gives True or False
- `for k, v in em.items():` loops over all the rows

Note the brackets: `{ }` makes a dict, `[ ]` looks inside one.""",
r'''
pairs = [(0, 1.2), (20, 1.3)]

em = {}
print("start:", em)
for t, v in pairs:
    em[t] = v
    print("t =", t, " v =", v, " em is now", em)

print(em.get(20))
print(em.get(10))
''',
dict(code=r'''
d = {"imu": 3, "em": 2}
d["imu"] = d["imu"] + 1
d["us"] = 1
print(len(d), d["imu"])
''', options=["3 4", "2 4", "3 3", "2 3"], answer=0, why="\"imu\" goes from 3 to 4, and \"us\" is a new key, so there are now 3 keys."),
"Build a dict `lookup` from the `ultrasound` list (time → value) **using a loop**. Then build `at_times`: for each time in `wanted`, the value from `lookup`, or `None` if that time is missing (use `.get`).",
r'''
ultrasound = [(0, 12), (30, 15)]
wanted = [0, 10, 30]
''',
["`lookup = {}`, then `for t, v in ultrasound: lookup[t] = v`.", "`at_times = []`, then `for t in wanted:` append `lookup.get(t)`."],
"`.get(t)` already gives None for a missing key, so you need no `if`.",
r'''
assert lookup == {0: 12, 30: 15}, f"lookup should be {{0: 12, 30: 15}}, got {lookup}"
assert at_times == [12, None, 15], f"at_times should be [12, None, 15], got {at_times}"
ns, out = _rerun(wanted=[5, 30, 30])
assert ns["at_times"] == [None, 15, 15], "With wanted [5, 30, 30] expected [None, 15, 15]"
''',
r'''
ultrasound = [(0, 12), (30, 15)]
wanted = [0, 10, 30]
lookup = {}
for t, v in ultrasound:
    lookup[t] = v
at_times = []
for t in wanted:
    at_times.append(lookup.get(t))
print(lookup, at_times)
'''),

L("p2l4", "Counting with a dict", 2,
"The same pattern as your word-frequency exercise. Remember a dict of counts; for each item, add 1 to its count:\n\n```\ncounts = {}\nfor x in items:\n    counts[x] = counts.get(x, 0) + 1\n```\n\n`counts.get(x, 0)` means \"the count so far, or 0 if I have never seen x\". Without it, the very first `counts[x] + 1` crashes with `KeyError`.\n\nThen the **most common** one is the best pattern on the dict:\n\n```\ntop = max(counts, key=counts.get)\n```\n\nLooping over a dict gives its keys; `key=counts.get` tells `max` to compare the counts, not the keys.",
r'''
status = ["ok", "lost", "ok"]
counts = {}
for s in status:
    counts[s] = counts.get(s, 0) + 1
    print("after", s, ":", counts)
print("most common:", max(counts, key=counts.get))
''',
dict(code=r'''
c = {}
for s in ["ok", "lost", "ok"]:
    c[s] = c.get(s, 0) + 1
print(c)
''', options=["{'ok': 2, 'lost': 1}", "{'ok': 1, 'lost': 1}", "{'ok': 2}", "['ok', 'lost', 'ok']"], answer=0, why="Each status is a key; its value is how many times it was seen."),
"`status` is the tracker status for every frame. Count each status into `counts`, then store the most common status in `top`.",
r'''
status = ["ok", "ok", "lost", "ok", "noisy", "lost", "ok"]
''',
["`counts = {}`.", "`for s in status: counts[s] = counts.get(s, 0) + 1`", "`top = max(counts, key=counts.get)`"],
"If you want to avoid the `max` trick, use the best pattern: loop over `counts.items()` and remember the key with the biggest count.",
r'''
assert counts == {"ok": 4, "lost": 2, "noisy": 1}, f"counts is wrong: {counts}"
assert top == "ok", f"top should be 'ok', got {top!r}"
ns, out = _rerun(status=["lost", "lost", "ok"])
assert ns["counts"] == {"lost": 2, "ok": 1} and ns["top"] == "lost", "With ['lost', 'lost', 'ok'] top should be 'lost'"
''',
r'''
status = ["ok", "ok", "lost", "ok", "noisy", "lost", "ok"]
counts = {}
for s in status:
    counts[s] = counts.get(s, 0) + 1
top = max(counts, key=counts.get)
print(counts, top)
'''),

L("p2l5", "Grouping: a dict of lists", 3,
"Data from many sensors often arrives **mixed together**, as rows like `(\"imu\", 10, 0.2)`. To split it per sensor, use a dict whose values are **lists**:\n\n```\ngroups = {}\nfor name, t, v in rows:\n    if name not in groups:\n        groups[name] = []        # first time we see this sensor: make its list\n    groups[name].append((t, v))\n```\n\nThe same 3 questions: Remember an empty dict. Each item: make the list if it is new, then append. Answer: the dict.\n\nThis is how a raw log turns into the separate `ultrasound`, `em_tracker` and `imu` lists from the interview question.",
r'''
rows = [("imu", 0, 0.1), ("em", 0, 1.2), ("imu", 10, 0.2)]
groups = {}
for name, t, v in rows:
    if name not in groups:
        groups[name] = []
    groups[name].append((t, v))
    print(groups)
''',
dict(code=r'''
g = {}
for name, v in [("a", 1), ("b", 2), ("a", 3)]:
    if name not in g:
        g[name] = []
    g[name].append(v)
print(g["a"])
''', options=["[1, 3]", "[3]", "[1]", "{'a': [1, 3]}"], answer=0, why="\"a\" gets a list the first time, and both of its values are appended to that same list."),
"`rows` holds mixed readings `(sensor, time, value)`. Build `sensors`: a dict from each sensor name to its list of `(time, value)` tuples, in the order they appear.",
r'''
rows = [("imu", 0, 0.1), ("em", 0, 1.2), ("imu", 10, 0.2), ("us", 0, 12), ("em", 20, 1.3), ("imu", 20, 0.3)]
''',
["`sensors = {}`.", "`for name, t, v in rows:` (unpack 3 things).", "If `name not in sensors`, make an empty list; then `sensors[name].append((t, v))` (note the double brackets: you append ONE tuple)."],
"`append(t, v)` crashes: append takes one thing. Wrap the pair in brackets: `append((t, v))`.",
r'''
assert sensors == {"imu": [(0, 0.1), (10, 0.2), (20, 0.3)], "em": [(0, 1.2), (20, 1.3)], "us": [(0, 12)]}, f"sensors is wrong: {sensors}"
ns, out = _rerun(rows=[])
assert ns["sensors"] == {}, "No rows should give an empty dict."
''',
r'''
rows = [("imu", 0, 0.1), ("em", 0, 1.2), ("imu", 10, 0.2), ("us", 0, 12), ("em", 20, 1.3), ("imu", 20, 0.3)]
sensors = {}
for name, t, v in rows:
    if name not in sensors:
        sensors[name] = []
    sensors[name].append((t, v))
print(sensors)
'''),

L("p2l6", "Functions: package your steps", 2,
"A function is a named recipe. You give it inputs (**parameters**) and it gives back an output with `return`.\n\n```\ndef mean(values):\n    total = 0\n    for v in values:\n        total += v\n    return total / len(values)\n\nprint(mean([2, 4, 6]))   # 4.0\n```\n\n**return vs print:** `print` only shows something on the screen. `return` hands the answer back so other code can use it. In interviews, write functions that **return**.\n\n`return` also ends the function immediately, which makes searching easy:\n\n```\ndef find(readings, t):\n    for ti, vi in readings:\n        if ti == t:\n            return vi\n    return None    # only reached if the loop finished without finding t\n```\n\nWhy this matters: on Day 3 you solve the interview question by writing a few tiny functions and then combining them. Small pieces mean less confusion.",
r'''
def mean(values):
    total = 0
    for v in values:
        total += v
    return total / len(values)


def find(readings, t):
    for ti, vi in readings:
        if ti == t:
            return vi
    return None


print(mean([2, 4, 6]))
print(find([(0, 12), (30, 15)], 30))
print(find([(0, 12), (30, 15)], 10))
''',
dict(code=r'''
def double(x):
    print(x * 2)

r = double(5)
print(r)
''', options=["10\nNone", "10\n10", "None", "10"], answer=0, why="`double` prints 10 but never returns anything, so `r` is None."),
"Write a function `mean(values)` that returns the average (and returns `None` for an empty list), and a function `spread(values)` that returns the biggest minus the smallest value. You may use `max()` and `min()` here.",
r'''
def mean(values):
    pass


def spread(values):
    pass


print(mean([2, 4, 6]), spread([0.1, 0.9, 0.3]))
''',
["In `mean`: first `if len(values) == 0: return None`, so you never divide by 0.", "Then total with a loop (or `sum`) and `return total / len(values)`.", "`spread`: `return max(values) - min(values)`."],
"`pass` means \"do nothing\". Replace it with your code. Make sure every path ends with `return`.",
r'''
assert mean([2, 4, 6]) == 4, f"mean([2, 4, 6]) should be 4, got {mean([2, 4, 6])}"
assert mean([12, 15]) == 13.5, "mean([12, 15]) should be 13.5"
assert mean([]) is None, "mean([]) should return None (an empty list has no average, and dividing by 0 crashes)"
assert spread([0.1, 0.9, 0.3]) == 0.9 - 0.1, "spread([0.1, 0.9, 0.3]) should be 0.9 - 0.1"
assert spread([5]) == 0, "spread([5]) should be 0"
''',
r'''
def mean(values):
    if len(values) == 0:
        return None
    total = 0
    for v in values:
        total += v
    return total / len(values)


def spread(values):
    return max(values) - min(values)


print(mean([2, 4, 6]), spread([0.1, 0.9, 0.3]))
'''),

L("p2l7", "Text: parse a line of a log file", 2,
"Sensor data often arrives as **text lines**, like `\"imu,10,0.2\"`. Turning text into Python values is called **parsing**. Your tools:\n- `line.strip()` removes spaces and newlines from both ends\n- `line.split(\",\")` cuts at every comma: `[\"imu\", \"10\", \"0.2\"]`. These are all still TEXT.\n- `int(\"10\")` gives 10 and `float(\"0.2\")` gives 0.2\n- `name, t, v = parts` unpacks the 3 pieces\n- `line.startswith(\"#\")` checks the beginning (useful to skip comment lines)\n- `continue` inside a loop skips the rest of this step and moves to the next item\n\nClassic bug: `\"10\" + \"5\"` is `\"105\"` (text glued together), not 15. Convert to numbers before doing maths.",
r'''
line = "  imu,10,0.2\n"
parts = line.strip().split(",")
print(parts)
name, t, v = parts
t = int(t)
v = float(v)
print(name, t + 5, v * 2)
''',
dict(code=r'''
parts = "us,30,15".split(",")
print(parts[1] + parts[2])
''', options=["3015", "45", "30 15", "['30', '15']"], answer=0, why="After split the pieces are still text, so + glues \"30\" and \"15\" together."),
"Parse `lines` into `rows`: a list of `(sensor, time, value)` tuples, with `time` as an `int` and `value` as a `float`. Skip empty lines and lines that start with `#`.",
r'''
lines = ["# sensor,time,value", "imu,0,0.1", "em,0,1.2", "", "imu,10,0.2", "us,30,15"]
''',
["`rows = []`, `for line in lines:`, then `line = line.strip()` first.", "`if line == \"\" or line.startswith(\"#\"): continue`", "`name, t, v = line.split(\",\")` then `rows.append((name, int(t), float(v)))`."],
"Strip BEFORE checking for empty or `#`, so a line of only spaces also counts as empty.",
r'''
assert rows == [("imu", 0, 0.1), ("em", 0, 1.2), ("imu", 10, 0.2), ("us", 30, 15.0)], f"rows is wrong: {rows}"
assert all(type(r[1]) is int and type(r[2]) is float for r in rows), "time must be an int and value must be a float"
ns, out = _rerun(lines=["  em,20,1.3  ", "#x"])
assert ns["rows"] == [("em", 20, 1.3)], "Strip the spaces from each line first: '  em,20,1.3  ' should become ('em', 20, 1.3)"
''',
r'''
lines = ["# sensor,time,value", "imu,0,0.1", "em,0,1.2", "", "imu,10,0.2", "us,30,15"]
rows = []
for line in lines:
    line = line.strip()
    if line == "" or line.startswith("#"):
        continue
    name, t, v = line.split(",")
    rows.append((name, int(t), float(v)))
print(rows)
'''),

L("p2l8", "Sorting, and sorting by a key", 2,
"`sorted(x)` gives back a NEW sorted list and leaves `x` alone. `x.sort()` sorts `x` itself.\n\nA list of tuples sorts by the **first** part, then the second. So `sorted(readings)` sorts (time, value) pairs by time.\n\nTo sort by something else, give a `key`: a function that says what to compare.\n\n```\nsorted(readings, key=lambda r: r[1])                 # by value, smallest first\nsorted(readings, key=lambda r: r[1], reverse=True)   # biggest value first\n```\n\n`lambda r: r[1]` is a tiny one-line function: \"given r, give back r[1]\". `[:2]` takes the first two items of a list.\n\n**Interview tip:** real sensor data can arrive out of order. Before any time-based work, say \"first I sort each sensor by timestamp\" and do it. It is one line, and it shows you think about real data.",
r'''
r = [(20, 0.3), (0, 0.1), (10, 0.2)]
print(sorted(r))
print(sorted(r, key=lambda p: p[1], reverse=True))
print(sorted(r)[:2])
print(r)
''',
dict(code=r'''
r = [(20, 1.3), (0, 1.5), (10, 1.1)]
print(sorted(r)[0], sorted(r, key=lambda p: p[1])[0])
''', options=["(0, 1.5) (10, 1.1)", "(0, 1.5) (0, 1.5)", "(10, 1.1) (0, 1.5)", "(20, 1.3) (10, 1.1)"], answer=0, why="Plain sorting uses the time, so (0, 1.5) is first. Sorting by p[1] uses the value, and 1.1 is the smallest."),
"`imu` arrived out of order. Store it sorted by time in `by_time`. Then store the 2 readings with the **largest values** (largest first) in `top2`. Do not change `imu` itself.",
r'''
imu = [(20, 0.3), (0, 0.1), (30, 0.25), (10, 0.2)]
''',
["`by_time = sorted(imu)`.", "`top2 = sorted(imu, key=lambda r: r[1], reverse=True)[:2]`"],
"Use `sorted(...)`, not `imu.sort()`, because the checker wants `imu` unchanged.",
r'''
assert by_time == [(0, 0.1), (10, 0.2), (20, 0.3), (30, 0.25)], f"by_time is wrong: {by_time}"
assert top2 == [(20, 0.3), (30, 0.25)], f"top2 is wrong: {top2}"
assert imu == [(20, 0.3), (0, 0.1), (30, 0.25), (10, 0.2)], "Do not change imu itself; sorted() makes a new list"
''',
r'''
imu = [(20, 0.3), (0, 0.1), (30, 0.25), (10, 0.2)]
by_time = sorted(imu)
top2 = sorted(imu, key=lambda r: r[1], reverse=True)[:2]
print(by_time, top2)
'''),

L("p2l9", "BOSS: from a raw log to per-sensor tracks", 3,
"Put Day 2 together: one function that takes raw text lines and returns a dict of sensor name → list of (time, value) **sorted by time**.\n\nWrite the steps as comments BEFORE you code. This is the habit that stops the freezing:\n- 1. Remember: an empty dict `sensors`\n- 2. For each line: strip it; skip it if empty or `#`; split it; convert time and value; add `(t, v)` to that sensor's list (make the list if the sensor is new)\n- 3. After the loop: sort each sensor's list\n- 4. Return the dict\n\nStep 3 needs a loop over the dict:\n\n```\nfor name in sensors:\n    sensors[name] = sorted(sensors[name])\n```\n\nEvery step is something you already did today. The only new thing is putting them in order.",
r'''
d = {"a": [(5, 1), (0, 2)], "b": [(3, 9)]}
for name in d:
    d[name] = sorted(d[name])
print(d)
''',
dict(code=r'''
d = {"a": [3, 1], "b": [2]}
for k in d:
    d[k] = sorted(d[k])
print(d)
''', options=["{'a': [1, 3], 'b': [2]}", "{'a': [3, 1], 'b': [2]}", "{'b': [2], 'a': [1, 3]}", "[1, 2, 3]"], answer=0, why="Each list inside the dict is replaced by its sorted copy; the keys keep their order."),
"Write `parse_log(lines)` that returns the dict described above: sensor name → list of `(time, value)` sorted by time, with times as `int` and values as `float`.",
r'''
def parse_log(lines):
    sensors = {}
    # 1. for each line: strip, skip, split, convert, add
    # 2. sort each sensor's list
    return sensors


log = ["# sensor,time,value", "imu,10,0.2", "us,30,15", "imu,0,0.1", "", "em,20,1.3", "us,0,12", "em,0,1.2", "imu,20,0.3"]
print(parse_log(log))
''',
["Copy your parsing loop from the text lesson, but instead of `rows.append(...)` do the grouping from the dict-of-lists lesson.", "After the loop: `for name in sensors: sensors[name] = sorted(sensors[name])`.", "`return sensors` must be the last line of the function (indented once)."],
"Indentation tells Python what belongs where: the sorting loop must be inside the function but AFTER (not inside) the parsing loop.",
r'''
got = parse_log(log)
want = {"imu": [(0, 0.1), (10, 0.2), (20, 0.3)], "us": [(0, 12.0), (30, 15.0)], "em": [(0, 1.2), (20, 1.3)]}
assert got == want, f"parse_log(log) returned {got}"
assert parse_log([]) == {}, "parse_log([]) should be {}"
assert parse_log(["x,5,1", "x,1,2"]) == {"x": [(1, 2.0), (5, 1.0)]}, "Each sensor's list must be sorted by time"
''',
r'''
def parse_log(lines):
    sensors = {}
    for line in lines:
        line = line.strip()
        if line == "" or line.startswith("#"):
            continue
        name, t, v = line.split(",")
        if name not in sensors:
            sensors[name] = []
        sensors[name].append((int(t), float(v)))
    for name in sensors:
        sensors[name] = sorted(sensors[name])
    return sensors


log = ["# sensor,time,value", "imu,10,0.2", "us,30,15", "imu,0,0.1", "", "em,20,1.3", "us,0,12", "em,0,1.2", "imu,20,0.3"]
print(parse_log(log))
''', boss=True),
]))

# ================================================================= DAY 3
SENSORS = r'''
ultrasound = [(0, 12), (30, 15)]
em_tracker = [(0, 1.2), (20, 1.3)]
imu = [(0, 0.1), (10, 0.2), (20, 0.3)]
interval = 10
'''

VALUE_AT = r'''
def value_at(readings, tick):
    last = None
    for t, v in readings:
        if t > tick:
            break
        last = v
    return last
'''

WORLDS.append(dict(n=16, label="Day 3", title="The interview question, step by step", icon="🎯", rank="Prep",
    goal="Last year's question: align ultrasound, EM-tracker and IMU readings to fixed time intervals. You build it from 4 tiny pieces, then do the follow-ups an interviewer would ask.",
    lessons=[
L("p3l1", "Understand the question before any code", 1,
"The question: three sensors record at **different rates** and **different times**:\n\n```\nultrasound = [(0, 12), (30, 15)]           # (timestamp, value)\nem_tracker = [(0, 1.2), (20, 1.3)]\nimu        = [(0, 0.1), (10, 0.2), (20, 0.3)]\ninterval   = 10\n```\n\n\"Align to fixed time intervals\" means: make one shared clock that ticks every `interval` (0, 10, 20, 30), and say what EACH sensor reads at EACH tick. Then all three line up in one table, which is what you need before you can combine them (e.g. to place an ultrasound image using the tracker position).\n\n**The tricky part:** at tick 10 the ultrasound has no reading. What do we put there? Before coding, ASK the interviewer. Asking is a plus, not a weakness. The usual options:\n- **None**: only exact matches count\n- **Last known value** (\"sample and hold\" or \"forward fill\"): the latest reading at or before the tick. Simple, and it never uses the future, so it also works live. **This is our main answer.**\n- **Linear interpolation**: draw a straight line between the readings before and after (a smoother follow-up, lesson 6)\n\nOther questions worth asking: Are the inputs sorted by time? Where does the clock start and end? (We use 0 to the last timestamp of any sensor.) What should the output look like?\n\nBy hand, with last known value:\n\n```\ntick   ultrasound   em_tracker   imu\n0      12           1.2          0.1\n10     12           1.2          0.2     ultrasound holds 12 (from t=0)\n20     12           1.3          0.3\n30     15           1.3          0.3     imu holds 0.3 (from t=20)\n```",
r'''
ultrasound = [(0, 12), (30, 15)]
em_tracker = [(0, 1.2), (20, 1.3)]
imu = [(0, 0.1), (10, 0.2), (20, 0.3)]
print("tick  us   em   imu")
print("0     12   1.2  0.1")
print("10    12   1.2  0.2")
print("20    12   1.3  0.3")
print("30    15   1.3  0.3")
''',
dict(code=r'''
imu = [(0, 0.1), (10, 0.2), (20, 0.3)]
last = None
for t, v in imu:
    if t <= 30:
        last = v
print(last)
''', options=["0.3", "None", "0.2", "0.1"], answer=0, why="Every IMU reading is at or before 30, so `last` keeps being replaced and ends on the latest one, 0.3."),
"Practise the thinking with the OTHER rule: fill in `table` by hand for **exact matches only** (a sensor with no reading at exactly that tick gets `None`). Each row is `[tick, ultrasound, em_tracker, imu]`. Replace every `...`.",
r'''
table = [
    [0, 12, 1.2, 0.1],
    [10, ..., ..., ...],
    [20, ..., ..., ...],
    [30, ..., ..., ...],
]
''',
["For each tick, look at each sensor: is there a pair with exactly that timestamp?", "If yes, write its value. If no, write `None`."],
"Ultrasound only has readings at 0 and 30. EM only at 0 and 20. IMU at 0, 10 and 20.",
r'''
assert ... not in [x for row in table for x in row], "Replace every ... with a value or None."
want = [[0, 12, 1.2, 0.1], [10, None, None, 0.2], [20, None, 1.3, 0.3], [30, 15, None, None]]
for got_row, want_row in zip(table, want):
    assert got_row == want_row, f"Row for tick {want_row[0]} should be {want_row}, you have {got_row}"
''',
r'''
table = [
    [0, 12, 1.2, 0.1],
    [10, None, None, 0.2],
    [20, None, 1.3, 0.3],
    [30, 15, None, None],
]
'''),

L("p3l2", "Piece 1: build the time grid", 1,
"`range(start, stop, step)` counts in steps. The stop is **not included**, so `range(0, 30, 10)` is 0, 10, 20 (no 30!).\n\nTo include the end tick, stop just past it: `range(0, end + 1, interval)`. For end = 30 that gives 0, 10, 20, 30. For end = 45 it gives 0 ... 40 (50 would be past the last reading, so it is left out).\n\nThe end is the **latest timestamp of any sensor**. That is the best pattern over every reading of every sensor, a loop inside a loop:\n\n```\nend = 0\nfor readings in [ultrasound, em_tracker, imu]:\n    for t, v in readings:\n        if t > end:\n            end = t\n```\n\n`list(range(...))` turns the range into a real list you can print.",
r'''
print(list(range(0, 30, 10)))
print(list(range(0, 30 + 1, 10)))
print(list(range(0, 45 + 1, 10)))
''',
dict(code=r'''
print(list(range(0, 30, 10)))
''', options=["[0, 10, 20]", "[0, 10, 20, 30]", "[10, 20, 30]", "[0, 30]"], answer=0, why="The stop value (30) is never included."),
"Compute `end` (the latest timestamp across all three sensors) and `grid` (a list of ticks from 0 to `end`, every `interval`, including `end` when it lands on a tick).",
SENSORS,
["`end = 0`, then a loop over `[ultrasound, em_tracker, imu]` with a loop over `t, v` inside it.", "`grid = list(range(0, end + 1, interval))`"],
"The outer loop gives you one sensor's whole list at a time; the inner loop walks that list.",
r'''
assert end == 30, f"end should be 30, got {end}"
assert grid == [0, 10, 20, 30], f"grid should be [0, 10, 20, 30], got {grid}"
ns, out = _rerun(interval=15)
assert ns["grid"] == [0, 15, 30], "With interval 15 the grid should be [0, 15, 30]"
ns, out = _rerun(imu=[(0, 0.1), (45, 0.2)])
assert ns["end"] == 45 and ns["grid"] == [0, 10, 20, 30, 40], "If imu goes up to 45: end 45, grid [0, 10, 20, 30, 40] (50 is past the end)"
''',
SENSORS + r'''
end = 0
for readings in [ultrasound, em_tracker, imu]:
    for t, v in readings:
        if t > end:
            end = t
grid = list(range(0, end + 1, interval))
print(end, grid)
'''),

L("p3l3", "Piece 2: one sensor's value at one tick", 2,
"This is the heart of the question. The rule: **the latest reading at or before the tick**. If the sensor has no reading yet, the answer is `None`.\n\nThe 3 questions:\n- Remember: `last = None` (nothing seen yet)\n- Each reading `(t, v)`: if `t > tick` it is in the future, so stop (`break`). Otherwise it is a candidate: `last = v`. Stopping early works because readings are sorted by time.\n- Answer: `return last`\n\nTrace for `ultrasound = [(0, 12), (30, 15)]` and `tick = 20`:\n\n```\nreading    t > 20?        last\n-                         None\n(0, 12)    no             12\n(30, 15)   yes → break    12      → return 12\n```",
r'''
readings = [(0, 12), (30, 15)]
tick = 20
last = None
for t, v in readings:
    if t > tick:
        print(t, "is after", tick, "-> stop")
        break
    last = v
    print(t, "is at or before", tick, "-> last =", last)
print("value at", tick, "is", last)
''',
dict(code=r'''
last = None
for t, v in [(0, 1.2), (20, 1.3)]:
    if t > 10:
        break
    last = v
print(last)
''', options=["1.2", "1.3", "None", "10"], answer=0, why="(0, 1.2) is at or before 10, so last = 1.2. Then 20 > 10, so the loop stops before taking 1.3."),
"Write `value_at(readings, tick)` that returns the latest value at or before `tick`, or `None` if there is none. `readings` is sorted by time.",
r'''
def value_at(readings, tick):
    pass


ultrasound = [(0, 12), (30, 15)]
for tick in [0, 10, 20, 30]:
    print(tick, value_at(ultrasound, tick))
''',
["`last = None`.", "`for t, v in readings:` then `if t > tick: break`, otherwise `last = v`.", "`return last` after the loop (one indent, inside the function)."],
"Expected output: 0 12, 10 12, 20 12, 30 15.",
r'''
us = [(0, 12), (30, 15)]
assert value_at(us, 0) == 12, "At tick 0 the value is 12"
assert value_at(us, 20) == 12, "At tick 20 the latest reading at or before 20 is (0, 12), so 12"
assert value_at(us, 30) == 15, "At tick 30 the value is 15"
assert value_at(us, 99) == 15, "After the last reading, keep the last value: 15"
assert value_at([(5, 1)], 0) is None, "Before the first reading there is no value yet: None"
assert value_at([], 10) is None, "No readings at all: None"
''',
VALUE_AT + r'''

ultrasound = [(0, 12), (30, 15)]
for tick in [0, 10, 20, 30]:
    print(tick, value_at(ultrasound, tick))
'''),

L("p3l4", "Piece 3: align one sensor to the grid", 1,
"Now combine piece 1 and piece 2 with the collect pattern: for every tick in the grid, append that sensor's value.\n\n```\naligned = []\nfor tick in grid:\n    aligned.append(value_at(imu, tick))\n```\n\nOr as a one-line list comprehension: `[value_at(imu, tick) for tick in grid]`.\n\nNotice how easy this is now. That is the point of small functions: each piece is simple, and putting them together is simple too.",
VALUE_AT + r'''

imu = [(0, 0.1), (10, 0.2), (20, 0.3)]
print([value_at(imu, tick) for tick in [0, 10, 20, 30]])
''',
dict(code=r'''
print([x * 2 for x in [0, 10, 20]])
''', options=["[0, 20, 40]", "[0, 10, 20, 0, 10, 20]", "[20, 40]", "60"], answer=0, why="The comprehension builds a new list: x * 2 for each x."),
"`value_at` is given. Build `aligned`: the IMU value at every tick in `grid`.",
VALUE_AT + r'''

imu = [(0, 0.1), (10, 0.2), (20, 0.3)]
grid = [0, 10, 20, 30]
''',
["`aligned = []`, `for tick in grid:`, `aligned.append(value_at(imu, tick))`."],
"Expected: [0.1, 0.2, 0.3, 0.3]. The last 0.3 is held from t = 20.",
r'''
assert aligned == [0.1, 0.2, 0.3, 0.3], f"aligned should be [0.1, 0.2, 0.3, 0.3], got {aligned}"
ns, out = _rerun(grid=[5, 25])
assert ns["aligned"] == [0.1, 0.3], "With grid [5, 25] expected [0.1, 0.3]"
''',
VALUE_AT + r'''

imu = [(0, 0.1), (10, 0.2), (20, 0.3)]
grid = [0, 10, 20, 30]
aligned = []
for tick in grid:
    aligned.append(value_at(imu, tick))
print(aligned)
'''),

L("p3l5", "BOSS: the full interview question", 3,
"Put the pieces together. Pass the sensors in as a **dict**, name → readings:\n\n```\n{\"ultrasound\": ultrasound, \"em_tracker\": em_tracker, \"imu\": imu}\n```\n\nThen your function works for ANY number of sensors. Say that in the interview; it shows design thinking.\n\nThe plan (write these as comments first):\n- 1. Sort each sensor's readings by time (the input may be out of order), and find `end`, the latest timestamp\n- 2. Make the grid: `range(0, end + 1, interval)`\n- 3. For each tick, make a row: `row = {\"t\": tick}`, then `row[name] = value_at(readings, tick)` for every sensor\n- 4. Collect the rows into a list and return it\n\nExpected output for the interview data:\n\n```\n{'t': 0,  'ultrasound': 12, 'em_tracker': 1.2, 'imu': 0.1}\n{'t': 10, 'ultrasound': 12, 'em_tracker': 1.2, 'imu': 0.2}\n{'t': 20, 'ultrasound': 12, 'em_tracker': 1.3, 'imu': 0.3}\n{'t': 30, 'ultrasound': 15, 'em_tracker': 1.3, 'imu': 0.3}\n```",
r'''
sensors = {"ultrasound": [(0, 12), (30, 15)], "imu": [(0, 0.1), (10, 0.2)]}
for name, readings in sensors.items():
    print(name, "has", len(readings), "readings, sorted:", sorted(readings))
row = {"t": 10}
row["imu"] = 0.2
print(row)
''',
dict(code=r'''
row = {"t": 0}
for name in ["us", "imu"]:
    row[name] = len(name)
print(row)
''', options=["{'t': 0, 'us': 2, 'imu': 3}", "{'us': 2, 'imu': 3}", "{'t': 0}", "{'t': 0, 'name': 3}"], answer=0, why="`row[name]` uses the VALUE of `name` (\"us\", then \"imu\") as the key."),
"Write `align(sensors, interval)` that returns a list of dicts, one per tick, like `{\"t\": tick, \"ultrasound\": ..., \"em_tracker\": ..., \"imu\": ...}`, using the last-known-value rule. Sort each sensor by time first.",
VALUE_AT + r'''

def align(sensors, interval):
    rows = []
    # 1. sort each sensor + find end   2. grid   3. one row per tick   4. return
    return rows


ultrasound = [(0, 12), (30, 15)]
em_tracker = [(0, 1.2), (20, 1.3)]
imu = [(0, 0.1), (10, 0.2), (20, 0.3)]
for row in align({"ultrasound": ultrasound, "em_tracker": em_tracker, "imu": imu}, 10):
    print(row)
''',
["Step 1: `tracks = {}` and `end = 0`; `for name, readings in sensors.items():` store `tracks[name] = sorted(readings)` and update `end` from each `t`.", "Step 2 and 3: `for tick in range(0, end + 1, interval):` then `row = {\"t\": tick}` and an inner `for name, readings in tracks.items(): row[name] = value_at(readings, tick)`.", "Step 4: `rows.append(row)` inside the tick loop, `return rows` at the end."],
"Two loops in a row (sort + find end, then build rows), and the second one has a loop inside it. Get the output for tick 0 right first, then the rest follows.",
r'''
S = {"ultrasound": [(0, 12), (30, 15)], "em_tracker": [(0, 1.2), (20, 1.3)], "imu": [(0, 0.1), (10, 0.2), (20, 0.3)]}
want = [
    {"t": 0, "ultrasound": 12, "em_tracker": 1.2, "imu": 0.1},
    {"t": 10, "ultrasound": 12, "em_tracker": 1.2, "imu": 0.2},
    {"t": 20, "ultrasound": 12, "em_tracker": 1.3, "imu": 0.3},
    {"t": 30, "ultrasound": 15, "em_tracker": 1.3, "imu": 0.3},
]
got = align(S, 10)
assert got == want, f"align(sensors, 10) returned:\n{got}"
assert align({"a": [(20, 2), (0, 1)]}, 10) == [{"t": 0, "a": 1}, {"t": 10, "a": 1}, {"t": 20, "a": 2}], "Sort each sensor by time first: the input [(20, 2), (0, 1)] is out of order"
assert align({"a": [(0, 1)], "b": [(10, 5)]}, 5) == [{"t": 0, "a": 1, "b": None}, {"t": 5, "a": 1, "b": None}, {"t": 10, "a": 1, "b": 5}], "Before a sensor's first reading its value is None"
''',
VALUE_AT + r'''

def align(sensors, interval):
    tracks = {}
    end = 0
    for name, readings in sensors.items():
        tracks[name] = sorted(readings)
        for t, v in readings:
            if t > end:
                end = t
    rows = []
    for tick in range(0, end + 1, interval):
        row = {"t": tick}
        for name, readings in tracks.items():
            row[name] = value_at(readings, tick)
        rows.append(row)
    return rows


ultrasound = [(0, 12), (30, 15)]
em_tracker = [(0, 1.2), (20, 1.3)]
imu = [(0, 0.1), (10, 0.2), (20, 0.3)]
for row in align({"ultrasound": ultrasound, "em_tracker": em_tracker, "imu": imu}, 10):
    print(row)
''', boss=True),

L("p3l6", "Follow-up: linear interpolation", 3,
"A likely follow-up: \"Holding the last value makes steps. Can you make it smoother?\" Answer: **linear interpolation**. Draw a straight line between the reading just before the tick and the reading just after it.\n\nBetween `(t0, v0)` and `(t1, v1)`, at time `tick`:\n\n```\nfraction = (tick - t0) / (t1 - t0)     # how far along the gap we are, 0 to 1\nvalue = v0 + fraction * (v1 - v0)\n```\n\nUltrasound at tick 10, between (0, 12) and (30, 15): fraction = 10 / 30 = 1/3, value = 12 + 1/3 × 3 = 13.0.\n\nThe edge cases (say them out loud!):\n- no readings, or the tick is before the first reading: `None`\n- the tick is at or after the last reading: hold the last value (you cannot draw a line into the future)\n- otherwise find the neighbours: loop over positions `for i in range(1, len(readings)):` and stop at the first pair where `t0 <= tick <= t1`",
r'''
t0, v0 = 0, 12
t1, v1 = 30, 15
for tick in [0, 10, 20, 30]:
    fraction = (tick - t0) / (t1 - t0)
    print(tick, round(v0 + fraction * (v1 - v0), 3))
''',
dict(code=r'''
t0, v0, t1, v1 = 0, 10, 40, 30
tick = 10
print(v0 + (tick - t0) / (t1 - t0) * (v1 - v0))
''', options=["15.0", "20.0", "12.5", "15"], answer=0, why="fraction = 10 / 40 = 0.25, and 10 + 0.25 × 20 = 15.0. It is a float because of the division."),
"Write `interp_at(readings, tick)` (readings are sorted by time) with linear interpolation and the edge cases above.",
r'''
def interp_at(readings, tick):
    pass


ultrasound = [(0, 12), (30, 15)]
for tick in [0, 10, 20, 30, 40]:
    print(tick, interp_at(ultrasound, tick))
''',
["First: `if not readings or tick < readings[0][0]: return None`.", "Then: `if tick >= readings[-1][0]: return readings[-1][1]`.", "Then: `for i in range(1, len(readings)):` unpack `t0, v0 = readings[i - 1]` and `t1, v1 = readings[i]`; if `t0 <= tick <= t1`, return the formula."],
"Handle the edges first with early returns. Then the loop only has to deal with the normal case.",
r'''
us = [(0, 12), (30, 15)]
assert interp_at(us, 0) == 12, "At tick 0 the value is 12"
assert abs(interp_at(us, 10) - 13) < 1e-9, f"At tick 10 expected 13.0, got {interp_at(us, 10)}"
assert abs(interp_at(us, 20) - 14) < 1e-9, f"At tick 20 expected 14.0, got {interp_at(us, 20)}"
assert interp_at(us, 30) == 15, "At tick 30 the value is 15"
assert interp_at(us, 45) == 15, "After the last reading, hold the last value"
assert abs(interp_at([(0, 1.2), (20, 1.3)], 10) - 1.25) < 1e-9, "EM tracker at 10 should be 1.25"
assert interp_at([(10, 1)], 5) is None, "Before the first reading: None"
assert interp_at([(10, 1)], 10) == 1, "Exactly on the only reading: its value"
assert interp_at([], 0) is None, "No readings: None"
''',
r'''
def interp_at(readings, tick):
    if not readings or tick < readings[0][0]:
        return None
    if tick >= readings[-1][0]:
        return readings[-1][1]
    for i in range(1, len(readings)):
        t0, v0 = readings[i - 1]
        t1, v1 = readings[i]
        if t0 <= tick <= t1:
            return v0 + (tick - t0) / (t1 - t0) * (v1 - v0)


ultrasound = [(0, 12), (30, 15)]
for tick in [0, 10, 20, 30, 40]:
    print(tick, interp_at(ultrasound, tick))
'''),

L("p3l7", "New question, same tools: average per window", 3,
"Practise on a question you have NOT seen, the way the interview will feel. \"Instead of picking one value per tick, average all the readings inside each window: [0, 10), [10, 20), ... Empty windows give None.\"\n\nThink first, code second:\n- Which window does a reading at time t belong to? Window number `t // interval` (`//` divides and throws away the remainder: 0-9 → 0, 10-19 → 1, 35 → 3).\n- Remember: a dict `buckets`, window number → list of values (the grouping pattern from Day 2)\n- Each reading: add its value to its window's list\n- Answer: for every window number from 0 to the last one, `(window * interval, mean or None)`\n\nBy hand for `[(0, 1.0), (4, 3.0), (12, 5.0), (31, 7.0), (35, 9.0)]`, interval 10:\n\n```\nwindow 0  [0, 10):   1.0, 3.0  → 2.0\nwindow 1  [10, 20):  5.0       → 5.0\nwindow 2  [20, 30):  nothing   → None\nwindow 3  [30, 40):  7.0, 9.0  → 8.0\n```",
r'''
for t in [0, 4, 9, 10, 12, 31, 35]:
    print("time", t, "-> window", t // 10)
''',
dict(code=r'''
print(35 // 10, 9 // 10, 10 // 10)
''', options=["3 0 1", "3.5 0.9 1.0", "4 1 1", "3 1 1"], answer=0, why="`//` keeps only the whole number: 35 // 10 = 3, 9 // 10 = 0, 10 // 10 = 1."),
"Write `bin_average(readings, interval)` returning a list of `(window_start, mean)` tuples for every window from 0 up to the window of the last reading. `mean` is `None` for an empty window. An empty input gives `[]`.",
r'''
def bin_average(readings, interval):
    pass


readings = [(0, 1.0), (4, 3.0), (12, 5.0), (31, 7.0), (35, 9.0)]
print(bin_average(readings, 10))
''',
["`if not readings: return []`.", "Grouping: `buckets = {}`; for each `t, v`: `b = t // interval`, make the list if new, append `v`.", "`last = max(t for t, v in readings) // interval`, then `for b in range(last + 1):` append `(b * interval, mean of buckets[b])` or `(b * interval, None)` if `b not in buckets`."],
"Expected: [(0, 2.0), (10, 5.0), (20, None), (30, 8.0)].",
r'''
got = bin_average([(0, 1.0), (4, 3.0), (12, 5.0), (31, 7.0), (35, 9.0)], 10)
assert got == [(0, 2.0), (10, 5.0), (20, None), (30, 8.0)], f"Got {got}"
assert bin_average([], 10) == [], "Empty input should give []"
assert bin_average([(25, 4.0), (5, 2.0)], 10) == [(0, 2.0), (10, None), (20, 4.0)], "Order of the input should not matter"
''',
r'''
def bin_average(readings, interval):
    if not readings:
        return []
    buckets = {}
    for t, v in readings:
        b = t // interval
        if b not in buckets:
            buckets[b] = []
        buckets[b].append(v)
    last = max(t for t, v in readings) // interval
    out = []
    for b in range(last + 1):
        if b in buckets:
            out.append((b * interval, sum(buckets[b]) / len(buckets[b])))
        else:
            out.append((b * interval, None))
    return out


readings = [(0, 1.0), (4, 3.0), (12, 5.0), (31, 7.0), (35, 9.0)]
print(bin_average(readings, 10))
'''),

talk("p3l8", "Interview day: talk it through",
"In the room, HOW you think matters as much as the code. Use this script for any question:\n\n**1. Repeat the question and ask (1 minute).** \"So I have three sensors at different rates and I need them on one clock every 10 ms. When a sensor has no reading at a tick, should I hold the last value, use None, or interpolate? Are the inputs sorted?\"\n\n**2. Solve a tiny example by hand, out loud (2 minutes).** Do tick 10: \"ultrasound has nothing at 10, its latest reading before that is 12 at time 0, so 12.\"\n\n**3. Say the plan as steps before coding.** \"Sort each sensor, find the end time, make the grid, and for each tick take each sensor's latest value at or before it. I'll write a helper `value_at` for that last part.\"\n\n**4. Code the small pieces, then combine them.** Talk while you type. If you get stuck, go back to the 3 questions: remember, each item, answer.\n\n**5. Test it on the example, then on the edge cases.** A sensor with no reading yet (None), unsorted input, an empty sensor, a tick after the last reading.\n\n**6. Speed, if they ask.** `value_at` walks a sensor's list for every tick, so the work is roughly ticks × readings. Faster: keep one position per sensor and only move it forward as the ticks grow (the while-loop trick from Day 1), which is roughly ticks + readings. In real projects: NumPy's `np.interp` or pandas' `merge_asof` do this for you.\n\n**Good follow-up answers to have ready:**\n- Duplicate timestamps: keep the last one, or average them, and say which.\n- Sensors with different clocks: they need a common time reference (synchronisation) first, otherwise aligning is meaningless.\n- Hold vs interpolate: hold never uses the future, so it works live; interpolation is smoother but needs the next reading, so it adds delay.\n\n**If you freeze:** say \"let me do one small example by hand first\". It always unfreezes you, and interviewers like seeing it.",
"Do a full mock: set a 20-minute timer, open the Playground, and solve the boss question from a blank page while talking out loud (record yourself on your phone if you can). Then tick the boxes below.",
["I can say the 3 questions (remember, each item, answer) without looking", "I asked the 'what if there is no reading at a tick?' question out loud before coding", "I wrote `value_at` and `align` from a blank page in under 20 minutes", "I tested an unsorted input and a sensor that starts late", "I can explain hold vs interpolation and why sorting comes first"]),
]))

for w in WORLDS:
    w["arc"] = "prep"
    for lesson in w["lessons"]:
        if lesson["id"] in MORE:
            lesson["concept"] += "\n\n" + MORE[lesson["id"]]
