# Step-by-step "twin" walkthroughs appended to prep lessons: the same moves as the task, on a different
# problem. ```python blocks are run by check_prep_more.py against their "# output" comments.

MORE = {}

# ---------------------------------------------------------------- DAY 1
MORE["p1l1"] = r"""**How a for loop line is written.** `for` name `in` list `:` and then the next lines are pushed right by 4 spaces.

```
for v in values:          # v becomes the first item, then the second, ...
    total = total + v     # pushed right = INSIDE the loop, runs every round
print(total)              # not pushed = AFTER the loop, runs once
```

**Worked twin: multiply all the numbers in `[2, 3, 4]`.**

- By hand: start at 1, then 1×2 = 2, then 2×3 = 6, then 6×4 = 24.
- Remember: `product = 1` (not 0, or everything stays 0)
- Each item: `product = product * n`
- Answer: `print(product)`

```python
numbers = [2, 3, 4]
product = 1                  # Remember
for n in numbers:            # walk the list
    product = product * n    # Each item
print(product)               # 24
```

Your task has the same shape. Only the start value and the middle line change."""

MORE["p1l2"] = r"""**Build it in 3 moves.** Twin: how many patients are older than 60?

Move 1, only the counter and the answer. Run it in your head: it prints 0.

```
count = 0
print(count)
```

Move 2, add the loop in between. Now you look at every item.

```
count = 0
for age in ages:
    print(age)
print(count)
```

Move 3, replace the middle with the question. The `if` line ends with `:` and what it controls is pushed right once more.

```python
ages = [45, 70, 61, 30]
count = 0
for age in ages:
    if age > 60:       # the question
        count += 1     # only when the answer is yes
print(count)           # 2
```

The comparisons you can ask: `>` above, `<` below, `>=` at least, `<=` at most, `==` equal, `!=` not equal."""

MORE["p1l3"] = r"""**Worked twin: the SMALLEST temperature and its position.**

- By hand: look at the first one, 37. Call it the smallest so far. Walk on. Each time you see a smaller one, throw the old one away.
- Remember: `low = temps[0]` and `low_i = 0`
- Each item: `if t < low:` replace BOTH
- Answer: print both

```python
temps = [37, 39, 36, 38]
low = temps[0]
low_i = 0
for i, t in enumerate(temps):
    if t < low:
        low = t
        low_i = i
print(low, low_i)    # 36 2
```

Trace it:

```
i    t    t < low?    low   low_i
-    -       -        37     0
0    37      no       37     0
1    39      no       37     0
2    36      yes      36     2
3    38      no       36     2
```

`temps[0]` means "the item at position 0". Positions start at 0."""

MORE["p1l4"] = r"""**Worked twin: keep the marks that pass, then give each 5 bonus points.** That is two jobs, so two loops, one after the other.

```python
marks = [40, 75, 20, 90]

passed = []                  # job 1: filter
for m in marks:
    if m >= 40:
        passed.append(m)

boosted = []                 # job 2: change every item
for m in passed:             # loops over the RESULT of job 1
    boosted.append(m + 5)

print(passed)                # [40, 75, 90]
print(boosted)               # [45, 80, 95]
```

- `[]` is an empty list. `.append(x)` sticks `x` on the end.
- "Everything except 0" is written `if m != 0:` (`!=` means "not equal").
- The second loop starts at the left edge again: it is not inside the first one."""

MORE["p1l5"] = r"""**Worked twin: how many times did the heart rate jump by more than 5?**

First make the list of changes, then count over it.

```python
hr = [70, 72, 80, 81, 90]

jumps = []
for i in range(1, len(hr)):          # i = 1, 2, 3, 4
    jumps.append(hr[i] - hr[i - 1])  # this one minus the one before

big = 0
for j in jumps:
    if j > 5:
        big += 1

print(jumps)    # [2, 8, 1, 9]
print(big)      # 2
```

Trace of the first loop:

```
i    hr[i]   hr[i-1]   appended
1     72       70          2
2     80       72          8
3     81       80          1
4     90       81          9
```

`i` is the POSITION (1, 2, 3). `hr[i]` is the VALUE sitting at that position."""

MORE["p1l6"] = r"""**How to write the condition.** Say in words when you want to STOP, then flip it.

- "Stop when I reach a value of at least 50" flips to "keep going while the value is below 50": `values[i] < 50`
- Also never walk off the end: `i < len(values)`
- Join them with `and`, the end check first

**Worked twin: where is the first dose that is above 50?**

```python
doses = [10, 30, 50, 70, 90]
limit = 50
i = 0
while i < len(doses) and doses[i] <= limit:   # not above 50 yet
    i += 1
print(i)    # 3
```

```
i    i < 5?   doses[i] <= 50?    action
0     yes        10, yes         i becomes 1
1     yes        30, yes         i becomes 2
2     yes        50, yes         i becomes 3
3     yes        70, no          stop
```

Careful: your task says "greater than **or equal to**", so think again about whether you need `<` or `<=`."""

MORE["p1l7"] = r"""**Worked twin: how many pairs are exactly 10 apart?**

Start with the pair loops, then put a question inside.

```python
nums = [5, 15, 25, 7]
found = 0
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if abs(nums[i] - nums[j]) == 10:
            found += 1
print(found)    # 2
```

```
i    j goes through    pairs checked
0      1, 2, 3         (5,15) yes  (5,25) no  (5,7) no
1      2, 3            (15,25) yes  (15,7) no
2      3               (25,7) no
3      nothing
```

- `i` and `j` are positions, `nums[i]` and `nums[j]` are the two numbers.
- Three levels of indent: outer loop, inner loop, `if`, and what the `if` does.
- `abs()` drops the minus sign. Your question uses `+` instead."""

# ---------------------------------------------------------------- DAY 2
MORE["p2l1"] = r"""**Worked twin: split (name, mark) pairs into two lists, and get the last name.**

```python
students = [("Asha", 81), ("Ravi", 67), ("Meena", 92)]

names = []                  # two empty lists, before the loop
marks = []
for name, mark in students: # each round opens one bracket into two names
    names.append(name)
    marks.append(mark)

last_name = students[-1][0]
print(names)        # ['Asha', 'Ravi', 'Meena']
print(marks)        # [81, 67, 92]
print(last_name)    # Meena
```

Read `students[-1][0]` left to right:

```
students[-1]       ("Meena", 92)    the last pair
students[-1][0]    "Meena"          first part of that pair
students[-1][1]    92               second part
```"""

MORE["p2l2"] = r"""**Worked twin: find the mark of one student, or None.** Three moves.

- Before the loop: assume you will NOT find it
- In the loop: if this is the one, save it and `break`
- After the loop: whatever you saved is the answer

```python
students = [("Asha", 81), ("Ravi", 67), ("Meena", 92)]
who = "Ravi"
mark = None                    # not found yet
for name, m in students:
    if name == who:            # == asks "is it equal?"
        mark = m               # =  stores
        break
print(mark)    # 67
```

With `who = "John"` the `if` is never true, so `mark` stays `None`."""

MORE["p2l4"] = r"""**Understand the one line first.** `counts.get(x, 0) + 1` means: look up the old count (0 if new), then add 1.

```
x        old count     new dict
"A"          0         {"A": 1}
"B"          0         {"A": 1, "B": 1}
"A"          1         {"A": 2, "B": 1}
```

**Worked twin: count blood groups, then pick the most common.** The second half is written as a plain "best" loop, so you can see what `max(counts, key=counts.get)` does for you.

```python
groups = ["O", "A", "O", "B", "O"]
counts = {}
for g in groups:
    counts[g] = counts.get(g, 0) + 1

top = None
best = 0
for g, n in counts.items():   # g is the key, n is its count
    if n > best:
        best = n
        top = g

print(counts)    # {'O': 3, 'A': 1, 'B': 1}
print(top)       # O
```"""

MORE["p2l5"] = r"""**Why a list inside a dict?** A key can hold only one value. To keep many readings under one name, make that one value a list.

```
groups = {}                        {}
groups["imu"] = []                 {"imu": []}
groups["imu"].append((0, 0.1))     {"imu": [(0, 0.1)]}
groups["imu"].append((10, 0.2))    {"imu": [(0, 0.1), (10, 0.2)]}
```

**Worked twin: group students by department.**

```python
rows = [("BME", "Asha"), ("ECE", "Ravi"), ("BME", "Meena")]
dept = {}
for d, name in rows:
    if d not in dept:       # first time: create the empty list
        dept[d] = []
    dept[d].append(name)    # every time: add to it
print(dept)    # {'BME': ['Asha', 'Meena'], 'ECE': ['Ravi']}
```

The `append` line is NOT inside the `if`. It runs for every row."""

MORE["p2l6"] = r"""**The parts of a function.**

```
def area(w, h):        # def, a name, the inputs, a colon
    a = w * h          # body, pushed right
    return a           # hands the answer back

x = area(3, 4)         # calling it: w is 3, h is 4, x becomes 12
```

Writing `def` runs nothing. The body runs only when you call it.

**Worked twin: count passes, and find the range of marks.**

```python
def count_pass(marks):
    n = 0
    for m in marks:
        if m >= 40:
            n += 1
    return n                 # lined up with the for, NOT inside it


def highest_and_lowest(marks):
    if len(marks) == 0:      # guard first
        return None
    return (min(marks), max(marks))


print(count_pass([30, 50, 90]))          # 2
print(highest_and_lowest([30, 50, 90]))  # (30, 90)
print(highest_and_lowest([]))            # None
```"""

MORE["p2l7"] = r"""**Watch one line change, step by step.**

```
line                        "  P01,120,36.6  "
line.strip()                "P01,120,36.6"
line.split(",")             ["P01", "120", "36.6"]     all text
pid, hr, temp = ...         pid="P01"  hr="120"  temp="36.6"
int(hr), float(temp)        120  36.6                  now numbers
```

**Worked twin: parse patient lines, skipping blanks and notes.**

```python
lines = ["# id,hr", "P01,72", "", "  P02,95 "]
patients = []
for line in lines:
    line = line.strip()
    if line == "" or line.startswith("#"):
        continue                 # jump to the next line
    pid, hr = line.split(",")
    patients.append((pid, int(hr)))
print(patients)    # [('P01', 72), ('P02', 95)]
```

`patients.append((pid, int(hr)))` has two sets of brackets: the outer for `append`, the inner to make one tuple."""

MORE["p2l8"] = r"""**Read a key like a sentence.** `key=lambda p: p[1]` says "for each pair `p`, compare by `p[1]`".

**Worked twin: order by name, then get the best two scores.**

```python
scores = [("Ravi", 67), ("Asha", 81), ("Meena", 92)]

by_name = sorted(scores)                                   # first part
ranked = sorted(scores, key=lambda p: p[1], reverse=True)  # second part, biggest first
best_two = ranked[:2]                                      # first 2 items

print(by_name)     # [('Asha', 81), ('Meena', 92), ('Ravi', 67)]
print(best_two)    # [('Meena', 92), ('Asha', 81)]
print(scores)      # [('Ravi', 67), ('Asha', 81), ('Meena', 92)]
```

The last line shows that `sorted()` left the original alone."""

MORE["p2l9"] = r"""**Build a big function in stages, and print after each one.** Twin: lines like `"BME,Meena,92"` into department → sorted list of (mark, name).

```python
def by_dept(lines):
    dept = {}
    for line in lines:                 # stage 1: parse
        d, name, mark = line.strip().split(",")
        if d not in dept:              # stage 2: group
            dept[d] = []
        dept[d].append((int(mark), name))
    for d in dept:                     # stage 3: sort, after the loop above
        dept[d] = sorted(dept[d])
    return dept                        # stage 4


print(by_dept(["BME,Meena,92", "BME,Asha,81"]))    # {'BME': [(81, 'Asha'), (92, 'Meena')]}
```

Look at the indentation: `for d in dept` lines up with `for line in lines`, so it starts only when all lines are done. Your function also has to skip blank and `#` lines."""

# ---------------------------------------------------------------- DAY 3
MORE["p3l1"] = r"""**How to fill an alignment table.** Go one cell at a time: pick a tick (row), pick a sensor (column), then ask "is there a reading with exactly this time?"

```
sensor A = [(0, 7), (20, 9)]

tick 0    is there (0, ...)?     yes, 7
tick 10   is there (10, ...)?    no, None
tick 20   is there (20, ...)?    yes, 9
```

In Python the table is a list of rows, and each row is a list: `[10, None, 0.2]` means tick 10, first sensor nothing, second sensor 0.2."""

MORE["p3l2"] = r"""**We practise on a twin:** two thermometers, `a` and `b`, and a tick every 5 minutes. Your task is the same with three sensors.

```
a = [(0, 36), (12, 37)]      each pair is (time, temperature)
b = [(0, 30), (23, 31)]
```

By eye the latest time is 23. The code has to find it by looking at one pair at a time.

**Step 1: one list only.** Keep "the biggest time so far". Start at 0. Every time you see a bigger one, replace it.

```python
a = [(0, 36), (12, 37)]
end = 0                    # biggest time so far
for t, temp in a:          # one pair per round: t is the time
    if t > end:            # bigger than what I have?
        end = t            # yes: keep this one instead
print(end)    # 12
```

- `for t, temp in a` opens each pair: first round `t = 0, temp = 36`, second round `t = 12, temp = 37`
- `temp` is not used, but the pair has two parts, so you give two names

**Step 2: now two lists.** You do not want to copy that loop for every sensor. Put the lists inside a list, and loop over that:

```
for readings in [a, b]:
    ...
```

This loop does **not** give you numbers. It gives you one **whole list** each round:

```
round 1:  readings = [(0, 36), (12, 37)]
round 2:  readings = [(0, 30), (23, 31)]
```

So `readings` is a list, and you still need a second loop to open it. That second loop is Step 1, with `a` renamed to `readings`, pushed right by 4 more spaces.

**Step 3: put them together.**

```python
a = [(0, 36), (12, 37)]
b = [(0, 30), (23, 31)]

end = 0                        # before BOTH loops, so it is never reset
for readings in [a, b]:        # outer: which list
    for t, temp in readings:   # inner: which pair in that list
        if t > end:
            end = t
print(end)    # 23
```

Every round, in order:

```
outer readings   inner t    t > end?     end
-                -          -             0
a                0          0 > 0   no    0
a                12         12 > 0  yes  12
b                0          0 > 12  no   12
b                23         23 > 12 yes  23
```

**Step 4: make the ticks.** `range(start, stop, step)` means: begin at start, jump by step, and stop **before** reaching stop.

```python
print(list(range(0, 20, 5)))        # [0, 5, 10, 15]
print(list(range(0, 20 + 1, 5)))    # [0, 5, 10, 15, 20]
print(list(range(0, 23 + 1, 5)))    # [0, 5, 10, 15, 20]
```

- `range(0, 20, 5)` leaves out 20, because it stops before it
- `+ 1` moves the stop to 21, so 20 is included
- with 23, the next jump would be 25, which is past 24, so it ends at 20
- `list( )` turns the range into a list you can print

**Where each line goes:**

```
end = 0                        no indent: runs once, first
for readings in [...]:         no indent
    for t, v in readings:      4 spaces: inside the outer loop
        if t > end:            8 spaces: inside the inner loop
            end = t            12 spaces: inside the if
grid = list(range(...))        no indent: after all the looping
```"""

MORE["p3l3"] = r"""**The idea in plain words:** walk forward in time, keep overwriting "the latest thing I saw", and stop as soon as you pass the tick.

**Worked twin: what was the drug dose in force at 25 minutes?** Then wrap it in a function: the values that change become inputs.

```python
def dose_at(changes, minute):
    current = None               # nothing given yet
    for when, dose in changes:
        if when > minute:        # this is in the future
            break
        current = dose           # still in the past: remember it
    return current               # outside the loop


changes = [(5, 100), (20, 150), (40, 200)]
print(dose_at(changes, 25))    # 150
print(dose_at(changes, 3))     # None
print(dose_at(changes, 40))    # 200
```

The `if` with `break` comes BEFORE `current = dose`. Swap them and you would take a value from the future."""

MORE["p3l4"] = r"""**Worked twin: ask the same question for many inputs.** You already have a function; loop over the things you want to ask about.

```python
def square(x):               # pretend someone gave you this
    return x * x


asks = [1, 2, 3]
answers = []                 # Remember
for a in asks:               # Each
    answers.append(square(a))
print(answers)    # [1, 4, 9]
```

```
a    square(a)    answers
1        1        [1]
2        4        [1, 4]
3        9        [1, 4, 9]
```

In your task the function needs TWO inputs: the sensor (same every round) and the tick (changes every round)."""

MORE["p3l5"] = r"""**Build one row first.** A row is a dict. Start it with the tick, then add one entry per sensor.

```
row = {"t": 10}                 {"t": 10}
name is "imu"   -> row[name]    {"t": 10, "imu": 0.2}
name is "em"    -> row[name]    {"t": 10, "imu": 0.2, "em": 1.2}
```

**Worked twin: a table of squares and cubes.** Same skeleton: outer loop makes rows, inner loop fills one row.

```python
jobs = {"square": 2, "cube": 3}
rows = []
for n in [1, 2]:                        # one row per n
    row = {"n": n}                      # NEW row each round
    for name, power in jobs.items():    # fill its columns
        row[name] = n ** power
    rows.append(row)                    # after the inner loop
print(rows)    # [{'n': 1, 'square': 1, 'cube': 1}, {'n': 2, 'square': 4, 'cube': 8}]
```

In your task, "one row per n" becomes "one row per tick", and "one column per job" becomes "one column per sensor"."""

MORE["p3l6"] = r"""**Picture it first.** At minute 0 a tank has 100 ml, at minute 10 it has 200 ml. At minute 4 you are 4/10 of the way, so it has 100 + 0.4 × 100 = 140.

```python
def between(t0, v0, t1, v1, t):
    fraction = (t - t0) / (t1 - t0)
    return v0 + fraction * (v1 - v0)


print(between(0, 100, 10, 200, 4))    # 140.0
```

**Finding which two readings surround the time.** Look at neighbours, like Day 1 step 5.

```python
points = [(0, 100), (10, 200), (30, 260)]
t = 15
for i in range(1, len(points)):
    t0, v0 = points[i - 1]
    t1, v1 = points[i]
    if t0 <= t <= t1:
        print(t0, t1)    # 10 30
        break
```

Your function is these two pieces joined, with the edge cases checked first."""

MORE["p3l7"] = r"""**Step 1: which window is a time in?** `t // 10` answers it. **Step 2: group values by that number.** It is the dict-of-lists pattern from Day 2.

**Worked twin: total steps walked in each hour, with minutes as the time.**

```python
log = [(5, 100), (50, 40), (130, 70)]
hours = {}
for minute, steps in log:
    h = minute // 60
    if h not in hours:
        hours[h] = []
    hours[h].append(steps)

out = []
for h in range(max(hours) + 1):     # 0, 1, 2: includes the empty hour
    if h in hours:
        out.append((h * 60, sum(hours[h])))
    else:
        out.append((h * 60, None))

print(hours)    # {0: [100, 40], 2: [70]}
print(out)      # [(0, 140), (60, None), (120, 70)]
```

Your task wants the average, not the total, and must also cope with an empty input."""
