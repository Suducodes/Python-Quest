# Foundation worlds 1-6 for Python Quest. Every code field is a raw string.
# build.py validates: each solution passes its tests, each starter fails, each quiz answer is the real output.


def c(s):
    return s.lstrip("\n")


def L(id, title, level, concept, example, quiz, task, starter, plan, hint, tests, solution, boss=False):
    q = dict(quiz)
    q["code"] = c(q["code"])
    q.setdefault("q", "What does this print?")
    return dict(id=id, title=title, level=level, concept=concept, example=c(example), quiz=q, task=task,
                starter=c(starter), plan=plan, hint=hint, tests=c(tests), solution=c(solution),
                kind="run", boss=boss)


WORLDS = []

# ---------------------------------------------------------------- WORLD 1
WORLDS.append(dict(n=1, title="Hello, Python", icon="🌱", rank="Spark",
    goal="Make the computer talk, remember things and do maths. By the end you write a tiny program that converts body temperature.",
    lessons=[
L("w1l1", "print(): make the computer talk", 1,
"`print()` shows something on the screen. Text goes inside quotes: `print(\"Hi\")`. Each `print` starts a new line.\n\nA line starting with `#` is a **comment**. Python skips it. Comments are notes for humans.\n\nPython runs your code **top to bottom, one line at a time**. That is the whole secret of programming: a list of small, exact instructions.",
r'''
print("Hello, world!")
print("Python can do maths:", 2 + 3)
# this line is a comment, Python ignores it
print('single quotes work too')
''',
dict(code=r'''
print("A")
# print("B")
print("C")
''', options=["A\nB\nC", "A\nC", "C\nA", "An error"], answer=1, why="Line 2 is a comment, so Python never runs it."),
"Print exactly two lines: `Hello, Hero!` and then `I am learning Python`.",
r'''
# Write two print() lines below

''',
["Use one `print(...)` per line of output.", "Put the text inside quotes, exactly as shown (capitals and the `!` matter)."],
"`print(\"Hello, Hero!\")` is the first line. Now write the second one the same way.",
r'''
lines = _out.strip().splitlines()
assert len(lines) == 2, f"Expected 2 printed lines, you printed {len(lines)}."
assert lines[0] == "Hello, Hero!", f"Line 1 should be exactly: Hello, Hero!   (you printed: {lines[0]!r})"
assert lines[1] == "I am learning Python", f"Line 2 should be exactly: I am learning Python   (you printed: {lines[1]!r})"
''',
r'''
print("Hello, Hero!")
print("I am learning Python")
'''),

L("w1l2", "Variables and types", 1,
"A **variable** is a labelled box. `age = 19` stores 19 under the name `age`. Here `=` means **store**, not \"equals\".\n\nFour basic types:\n- `int`: whole numbers like `19`\n- `float`: decimals like `1.72`\n- `str`: text in quotes like `\"Ada\"`\n- `bool`: `True` or `False`\n\n`type(x)` tells you the type. Names use lowercase_with_underscores and cannot start with a digit.",
r'''
age = 19
height = 1.72
name = "Sudarshan"
is_student = True
print(name, age, height, is_student)
print(type(age), type(height), type(name), type(is_student))

age = age + 1      # a variable can change
print("Next year:", age)
''',
dict(code=r'''
x = 5
x = x * 2
x = x + 1
print(x)
''', options=["5", "10", "11", "An error"], answer=2, why="x becomes 5, then 10, then 11. Each line uses the value from the line before."),
"Create four variables about yourself: `name` (a str), `age` (an int), `height_m` (a float) and `likes_python` (the bool `True`).",
r'''
name = ...
age = ...
height_m = ...
likes_python = ...

print(name, age, height_m, likes_python)
''',
["Replace each `...` with a value.", "Text needs quotes. Decimals need a dot. `True` has a capital T and no quotes."],
"`height_m = 1.75` is a float. `\"1.75\"` (with quotes) would be a str.",
r'''
assert type(name) is str and name.strip(), "name should be some text in quotes, like \"Ada\"."
assert type(age) is int, f"age should be a whole number with no quotes (it is a {type(age).__name__})."
assert type(height_m) is float, f"height_m should be a decimal like 1.75 (it is a {type(height_m).__name__})."
assert likes_python is True, "likes_python should be True (capital T, no quotes)."
''',
r'''
name = "Sudarshan"
age = 20
height_m = 1.75
likes_python = True

print(name, age, height_m, likes_python)
'''),

L("w1l3", "Arithmetic: the calculator inside", 1,
"Operators: `+` `-` `*` `/`, plus three special ones:\n- `//` floor division: `7 // 2` is `3` (drops the decimals)\n- `%` remainder: `7 % 2` is `1`\n- `**` power: `2 ** 10` is `1024`\n\n`/` always gives a float: `6 / 2` is `3.0`.\n\nOrder: `**` first, then `* / // %`, then `+ -`. Use brackets when unsure.",
r'''
print(7 / 2)
print(7 // 2, 7 % 2)
print(2 ** 10)
print(2 + 3 * 4, (2 + 3) * 4)
seconds = 3725
print(seconds // 3600, "hours")
''',
dict(code=r'''
print(2 + 3 * 4)
print((2 + 3) * 4)
''', options=["20\n20", "14\n20", "14\n14", "20\n14"], answer=1, why="Multiplication happens before addition unless brackets say otherwise."),
"`total_minutes = 135`. Use `//` and `%` to compute `hours` and the leftover `minutes` (2 and 15). The checker will try other values, so use the variable, not typed numbers.",
r'''
total_minutes = 135

hours = ...
minutes = ...

print(hours, "h", minutes, "min")
''',
["Hours = how many whole 60s fit into total_minutes.", "Minutes = what is left over after removing those 60s."],
"`total_minutes // 60` gives whole hours. `total_minutes % 60` gives the rest.",
r'''
assert hours == 2 and minutes == 15, f"For 135 minutes expected 2 h 15 min, got {hours!r} h {minutes!r} min."
ns, out = _rerun(total_minutes=200)
assert ns["hours"] == 3 and ns["minutes"] == 20, "With total_minutes = 200 you should get 3 h 20 min. Use the variable, not typed numbers."
ns, out = _rerun(total_minutes=59)
assert ns["hours"] == 0 and ns["minutes"] == 59, "With total_minutes = 59 you should get 0 h 59 min."
''',
r'''
total_minutes = 135

hours = total_minutes // 60
minutes = total_minutes % 60

print(hours, "h", minutes, "min")
'''),

L("w1l4", "Strings and f-strings", 2,
"A string is text. `+` joins strings, `*` repeats them, `len(s)` counts characters (spaces count too).\n\n`s[0]` is the first character, `s[-1]` the last. Counting starts at **0**.\n\nAn **f-string** drops values into text: `f\"Hi {name}, you are {age}\"`. Anything inside `{}` is run as Python.",
r'''
first = "Grace"
last = "Hopper"
full = first + " " + last
print(full, len(full))
print(first[0], first[-1])
print("ha" * 3)
print(f"{first} has {len(first)} letters")
''',
dict(code=r'''
name = "Ada"
print(f"{name} has {len(name)} letters")
''', options=["{name} has {len(name)} letters", "Ada has 3 letters", "Ada has len(name) letters", "An error"], answer=1, why="The f before the quote makes Python fill in each {...}."),
"With `first` and `last`, build: `full` (\"Ada Lovelace\"), `initials` (\"A.L.\", use `[0]`), and `message` = \"Ada Lovelace has 11 letters\" using an f-string, where letters = `len(first) + len(last)`.",
r'''
first = "Ada"
last = "Lovelace"

full = ...
initials = ...
message = ...

print(message)
''',
["`full`: first + a space + last.", "`initials`: first letter of each name, each followed by a dot.", "`message`: f\"{full} has {...} letters\"."],
"`initials = first[0] + \".\" + last[0] + \".\"`",
r'''
assert full == "Ada Lovelace", f"full should be 'Ada Lovelace', got {full!r}"
assert initials == "A.L.", f"initials should be 'A.L.', got {initials!r}"
assert message == "Ada Lovelace has 11 letters", f"message is {message!r}"
ns, out = _rerun(first="Alan", last="Turing")
assert ns["message"] == "Alan Turing has 10 letters", f"For Alan Turing, message should be 'Alan Turing has 10 letters', got {ns['message']!r}. Build it from the variables."
assert ns["initials"] == "A.T.", "Build initials from first[0] and last[0]."
''',
r'''
first = "Ada"
last = "Lovelace"

full = first + " " + last
initials = first[0] + "." + last[0] + "."
message = f"{full} has {len(first) + len(last)} letters"

print(message)
'''),

L("w1l5", "Converting types", 2,
"`\"17\" + \"25\"` is `\"1725\"`: text just glues together. To do maths, convert first:\n- `int(\"17\")` gives `17`\n- `float(\"2.5\")` gives `2.5`\n- `str(42)` gives `\"42\"`\n\nIn real programs `input()` always gives you a **str**, so converting is everywhere. (Here we store the \"typed\" value in a variable, because `input()` cannot pause a browser.)",
r'''
a = "3"
b = "4"
print(a + b)
print(int(a) + int(b))
print("Score: " + str(99))
print(float("2.5") * 2)
''',
dict(code=r'''
a = "3"
b = "4"
print(a + b)
print(int(a) + int(b))
''', options=["7\n7", "34\n7", "34\n34", "An error"], answer=1, why="Strings join; ints add."),
"`a` and `b` are text (as if a user typed them). Make `total` the **int** sum (42) and `sentence` = \"17 + 25 = 42\".",
r'''
a = "17"
b = "25"

total = ...
sentence = ...

print(sentence)
''',
["Convert both with `int()` before adding.", "Build the sentence with an f-string or with `str(total)`."],
"`total = int(a) + int(b)` then `sentence = f\"{a} + {b} = {total}\"`",
r'''
assert total == 42 and type(total) is int, f"total should be the int 42, got {total!r}"
assert sentence == "17 + 25 = 42", f"sentence should be '17 + 25 = 42', got {sentence!r}"
ns, out = _rerun(a="100", b="1")
assert ns["total"] == 101 and ns["sentence"] == "100 + 1 = 101", "Use a and b, not typed numbers."
''',
r'''
a = "17"
b = "25"

total = int(a) + int(b)
sentence = f"{a} + {b} = {total}"

print(sentence)
'''),

L("w1l6", "BOSS: body temperature converter", 3,
"Boss level: combine everything from World 1.\n\nFahrenheit = Celsius x 9 / 5 + 32. Kelvin = Celsius + 273.15.\n\n`round(x, 2)` keeps 2 decimals. Computers store decimals in binary, so `0.1 + 0.2` is `0.30000000000000004`. Rounding hides that.",
r'''
print(0.1 + 0.2)
print(round(0.1 + 0.2, 2))
c = 25
print(c * 9 / 5 + 32)
''',
dict(code=r'''
print(round(3.14159, 2))
print(round(2.5))
''', options=["3.14\n3", "3.14\n2", "3.1\n2", "3.142\n3"], answer=1, why="Python rounds exact halves to the nearest EVEN number (\"banker's rounding\"), so round(2.5) is 2."),
"With `temp_c = 37.5`, compute `temp_f` and `temp_k` (each rounded to 2 decimals), then `report` = \"37.5 C = 99.5 F = 310.65 K\".",
r'''
temp_c = 37.5

temp_f = ...
temp_k = ...
report = ...

print(report)
''',
["temp_f = round(formula, 2).", "temp_k = round(temp_c + 273.15, 2).", "report: an f-string with all three values."],
"`report = f\"{temp_c} C = {temp_f} F = {temp_k} K\"`",
r'''
assert abs(temp_f - 99.5) < 1e-9, f"temp_f should be 99.5, got {temp_f!r}"
assert abs(temp_k - 310.65) < 1e-9, f"temp_k should be 310.65, got {temp_k!r}"
assert report == "37.5 C = 99.5 F = 310.65 K", f"report is {report!r}"
ns, out = _rerun(temp_c=100)
assert ns["report"] == "100 C = 212.0 F = 373.15 K", f"For 100 C the report should be '100 C = 212.0 F = 373.15 K', got {ns['report']!r}"
''',
r'''
temp_c = 37.5

temp_f = round(temp_c * 9 / 5 + 32, 2)
temp_k = round(temp_c + 273.15, 2)
report = f"{temp_c} C = {temp_f} F = {temp_k} K"

print(report)
''', boss=True),
]))

# ---------------------------------------------------------------- WORLD 2
WORLDS.append(dict(n=2, title="Decisions and Loops", icon="🔀", rank="Apprentice",
    goal="Teach the computer to choose (if) and to repeat (while, for). This is where logic starts.",
    lessons=[
L("w2l1", "True, False and comparisons", 1,
"Comparisons give a `bool`: `==` equal, `!=` not equal, `<` `>` `<=` `>=`.\n\nCombine them with `and` (both must be True), `or` (at least one), `not` (flips it).\n\nCareful: `=` **stores**, `==` **compares**.",
r'''
age = 19
print(age >= 18)
print(age == 18, age != 18)
print(age > 10 and age < 20)
print(not True)
''',
dict(code=r'''
age = 16
print(age >= 18 or age == 16)
print(not (age > 10))
''', options=["True\nFalse", "False\nFalse", "True\nTrue", "False\nTrue"], answer=0, why="16 == 16 makes the `or` True; age > 10 is True, so `not` makes it False."),
"A ride allows you if `height_cm` is at least 120 **and** (`age` is at least 8 **or** `with_adult` is True). Store the answer in `can_ride`.",
r'''
height_cm = 130
age = 7
with_adult = True

can_ride = ...

print("Can ride:", can_ride)
''',
["Write the height rule.", "Write the age-or-adult rule in brackets.", "Join them with `and`."],
"`can_ride = height_cm >= 120 and (age >= 8 or with_adult)`",
r'''
assert can_ride is True, f"With 130 cm, age 7 and an adult, can_ride should be True, got {can_ride!r}"
for h, a, w, want in [(110, 10, True, False), (130, 7, False, False), (125, 9, False, True), (120, 8, False, True)]:
    ns, out = _rerun(height_cm=h, age=a, with_adult=w)
    assert ns["can_ride"] == want, f"With height {h}, age {a}, with_adult {w}: expected {want}, got {ns['can_ride']!r}"
''',
r'''
height_cm = 130
age = 7
with_adult = True

can_ride = height_cm >= 120 and (age >= 8 or with_adult)

print("Can ride:", can_ride)
'''),

L("w2l2", "if, elif, else", 1,
"```\nif condition:\n    do this\nelif other_condition:\n    do that\nelse:\n    otherwise this\n```\n\nThe colon `:` opens a block. The **indented** lines (4 spaces) belong to it.\n\nPython checks top to bottom and runs **only the first** branch that is True.",
r'''
temp = 39.2
if temp >= 38:
    print("fever")
elif temp >= 37.5:
    print("slightly warm")
else:
    print("normal")
print("check finished")   # not indented: always runs
''',
dict(code=r'''
x = 15
if x > 10:
    print("big")
elif x > 5:
    print("medium")
else:
    print("small")
''', options=["big", "big\nmedium", "medium", "small"], answer=0, why="Only the first True branch runs, even though x > 5 is also True."),
"Set `grade` from `score`: 90+ is \"A\", 80+ \"B\", 70+ \"C\", 60+ \"D\", below 60 \"F\".",
r'''
score = 84

grade = "?"
# your if / elif / else here

print("Grade:", grade)
''',
["Start with the highest band: `if score >= 90:`.", "Then `elif score >= 80:` and so on.", "`else:` catches everything below 60."],
"Order matters. If you test `score >= 60` first, a 95 would get \"D\".",
r'''
assert grade == "B", f"84 should be a B, got {grade!r}"
for s, g in [(95, "A"), (90, "A"), (89, "B"), (70, "C"), (65, "D"), (59, "F"), (0, "F")]:
    ns, out = _rerun(score=s)
    assert ns["grade"] == g, f"score {s} should be {g}, got {ns['grade']!r}"
''',
r'''
score = 84

grade = "?"
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)
'''),

L("w2l3", "while loops", 2,
"`while condition:` repeats its block **as long as** the condition is True.\n\nSomething inside the loop must change, or it never stops (an **infinite loop**). The runner stops your code after 10 seconds if that happens.\n\n`n += 1` is short for `n = n + 1`. Also `-=`, `*=`.",
r'''
count = 1
while count <= 5:
    print("step", count)
    count += 1
print("done, count is now", count)
''',
dict(code=r'''
n = 1
while n < 20:
    n = n * 3
print(n)
''', options=["9", "27", "20", "81"], answer=1, why="n goes 1, 3, 9, 27. At 27 the condition n < 20 is False, so the loop ends."),
"Countdown: print the numbers from `start` down to 1, one per line, then `Liftoff!`.",
r'''
start = 5

n = start
# loop while n is above 0: print n, then make it 1 smaller

print("Liftoff!")
''',
["`while n > 0:`", "Inside: `print(n)` then `n -= 1`."],
"If your loop never ends, check that `n` gets smaller each time.",
r'''
lines = _out.split()
assert lines == ["5", "4", "3", "2", "1", "Liftoff!"], f"Expected 5 4 3 2 1 Liftoff!, got {' '.join(lines)}"
ns, out = _rerun(start=3)
assert out.split() == ["3", "2", "1", "Liftoff!"], "With start = 3 expected 3 2 1 Liftoff!"
ns, out = _rerun(start=0)
assert out.split() == ["Liftoff!"], "With start = 0 only Liftoff! should print."
''',
r'''
start = 5

n = start
while n > 0:
    print(n)
    n -= 1

print("Liftoff!")
'''),

L("w2l4", "for loops and range()", 2,
"`for x in range(5):` runs 5 times with x = 0, 1, 2, 3, 4.\n- `range(1, 6)`: 1 to 5 (the end is **not** included)\n- `range(0, 10, 2)`: 0, 2, 4, 6, 8\n\nThe **accumulator** pattern: make `total = 0` before the loop, add to it inside.",
r'''
for i in range(3):
    print("round", i)

total = 0
for x in range(1, 6):
    total += x
print("1+2+3+4+5 =", total)

for even in range(0, 10, 2):
    print(even, end=" ")
''',
dict(code=r'''
total = 0
for i in range(1, 5):
    total = total + i
print(total)
''', options=["15", "10", "4", "5"], answer=1, why="range(1, 5) is 1, 2, 3, 4. The 5 is not included. 1+2+3+4 = 10."),
"Add up every number from 1 to `n` (including n) that is a multiple of 3 **or** 5. For n = 20 that is 98.",
r'''
n = 20

total = 0
# loop over 1..n and add the number if it divides by 3 or by 5

print(total)
''',
["`for x in range(1, n + 1):`", "\"Divides by 3\" means `x % 3 == 0`.", "Use `or` and add with `total += x`."],
"Remember `range(1, n)` stops at n - 1. You need `n + 1`.",
r'''
assert total == 98, f"For n = 20 expected 98, got {total!r}"
for n, want in [(10, 33), (15, 60), (1, 0)]:
    ns, out = _rerun(n=n)
    assert ns["total"] == want, f"For n = {n} expected {want}, got {ns['total']!r}"
''',
r'''
n = 20

total = 0
for x in range(1, n + 1):
    if x % 3 == 0 or x % 5 == 0:
        total += x

print(total)
'''),

L("w2l5", "break and continue", 2,
"Inside any loop:\n- `break` leaves the loop immediately\n- `continue` skips the rest of this round and starts the next one\n\n`while True:` with a `break` inside is a common way to say \"repeat until something happens\".",
r'''
for i in range(1, 10):
    if i == 3:
        continue      # skip 3
    if i == 6:
        break         # stop at 6
    print(i)

n = 1
while True:
    n *= 2
    if n > 100:
        break
print("first power of 2 above 100:", n)
''',
dict(code=r'''
for i in range(1, 10):
    if i % 2 == 0:
        continue
    if i > 6:
        break
    print(i)
''', options=["1\n3\n5", "1\n3\n5\n7", "2\n4\n6", "1\n2\n3\n4\n5\n6"], answer=0, why="Even numbers are skipped. At 7 (odd and > 6) the loop breaks before printing."),
"Find `first`: the smallest whole number n (starting at 1) where `n * n > limit`. For limit = 50 it is 8.",
r'''
limit = 50

first = None
# try n = 1, 2, 3, ... and break at the first one where n * n > limit

print(first)
''',
["Start `n = 1` and loop with `while True:`.", "If `n * n > limit`: set `first = n` and `break`.", "Otherwise `n += 1`."],
"Check the condition before you increase n, or you will skip the answer.",
r'''
assert first == 8, f"For limit 50 expected 8, got {first!r}"
for lim, want in [(99, 10), (100, 11), (0, 1)]:
    ns, out = _rerun(limit=lim)
    assert ns["first"] == want, f"For limit = {lim} expected {want}, got {ns['first']!r}"
''',
r'''
limit = 50

first = None
n = 1
while True:
    if n * n > limit:
        first = n
        break
    n += 1

print(first)
'''),

L("w2l6", "BOSS: FizzBuzz", 3,
"FizzBuzz is the most famous programming interview warm-up. It tests one thing: can you turn rules into exact `if` logic in the right order?\n\nThe trick: check the **most specific** rule first.",
r'''
for n in range(1, 8):
    if n % 2 == 0:
        print(n, "is even")
    else:
        print(n, "is odd")
''',
dict(code=r'''
n = 15
if n % 3 == 0:
    print("Fizz")
elif n % 15 == 0:
    print("FizzBuzz")
''', options=["Fizz", "FizzBuzz", "Fizz\nFizzBuzz", "Nothing"], answer=0, why="15 divides by 3, so the first branch wins and FizzBuzz is never reached. Specific rules must go first."),
"Print the numbers 1 to `n`, one per line. But for multiples of 3 print `Fizz`, for multiples of 5 print `Buzz`, and for multiples of both print `FizzBuzz`.",
r'''
n = 15

# your loop here
''',
["Loop over `range(1, n + 1)`.", "First check `i % 15 == 0` (both).", "Then 3, then 5, else print the number."],
"Use `if / elif / elif / else` so that exactly one thing prints per number.",
r'''
def fb(n):
    r = []
    for i in range(1, n + 1):
        r.append("FizzBuzz" if i % 15 == 0 else "Fizz" if i % 3 == 0 else "Buzz" if i % 5 == 0 else str(i))
    return r
got = _out.split()
assert got == fb(15), f"For n = 15 expected:\n{' '.join(fb(15))}\nyou printed:\n{' '.join(got)}"
ns, out = _rerun(n=30)
assert out.split() == fb(30), "For n = 30 the output is wrong. Use n in your range."
''',
r'''
n = 15

for i in range(1, n + 1):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
''', boss=True),
]))

# ---------------------------------------------------------------- WORLD 3
WORLDS.append(dict(n=3, title="Collections", icon="📦", rank="Coder",
    goal="Store many values at once: lists, tuples, dictionaries and sets. Real data always comes in collections.",
    lessons=[
L("w3l1", "Lists", 1,
"A **list** holds many values in order: `scores = [72, 88, 95]`.\n- `scores[0]` first, `scores[-1]` last\n- `scores.append(81)` adds to the end\n- `len(scores)` counts items\n- `x in scores` checks membership\n- `for s in scores:` visits each item\n\nBuild a new list with the pattern: `result = []`, then `result.append(...)` inside a loop.",
r'''
fruits = ["apple", "banana"]
fruits.append("cherry")
print(fruits, len(fruits))
print(fruits[0], fruits[-1])
print("banana" in fruits)

long_names = []
for f in fruits:
    if len(f) > 5:
        long_names.append(f)
print(long_names)
''',
dict(code=r'''
nums = [10, 20, 30]
nums.append(40)
print(nums[1], nums[-1], len(nums))
''', options=["10 40 4", "20 40 4", "20 30 3", "10 30 4"], answer=1, why="Index 1 is the SECOND item (counting starts at 0). -1 is the last."),
"Append `81` to `scores`. Then compute `count`, `average` (add them up with a loop) and `passed`: a new list of the scores that are 70 or more.",
r'''
scores = [72, 88, 95, 60]

# 1. append 81

count = ...
average = ...
passed = ...

print(count, average, passed)
''',
["`scores.append(81)`", "Loop to build a `total`, then `average = total / count`.", "`passed = []` and append inside an `if`."],
"Do the append BEFORE computing count and average, so 81 is included.",
r'''
assert scores == [72, 88, 95, 60, 81], f"scores should end with 81: {scores}"
assert count == 5, f"count should be 5, got {count!r}"
assert abs(average - 79.2) < 1e-9, f"average should be 79.2, got {average!r}"
assert passed == [72, 88, 95, 81], f"passed should be [72, 88, 95, 81], got {passed!r}"
ns, out = _rerun(scores=[50, 90])
assert ns["passed"] == [90, 81] and abs(ns["average"] - 221 / 3) < 1e-9, "Test with scores = [50, 90] failed. Use the list, not typed numbers."
''',
r'''
scores = [72, 88, 95, 60]

scores.append(81)

count = len(scores)
total = 0
for s in scores:
    total += s
average = total / count
passed = []
for s in scores:
    if s >= 70:
        passed.append(s)

print(count, average, passed)
'''),

L("w3l2", "Slicing and sorting", 2,
"**Slicing** takes a piece: `x[start:stop]` (stop not included).\n- `x[:3]` first three, `x[-2:]` last two\n- `x[1:-1]` everything except the ends\n- `x[::-1]` reversed\n\n`sorted(x)` gives a **new** sorted list. `sorted(x, reverse=True)` sorts high to low. Slicing works on strings too.",
r'''
x = [5, 3, 9, 1, 7]
print(x[:2], x[-2:], x[1:4])
print(x[::-1])
print(sorted(x), sorted(x, reverse=True))
print(x)                       # unchanged!
word = "python"
print(word[:2], word[::-1])
''',
dict(code=r'''
x = [1, 2, 3, 4, 5, 6]
print(x[1:4])
print(x[::-2])
''', options=["[2, 3, 4]\n[6, 4, 2]", "[1, 2, 3, 4]\n[6, 4, 2]", "[2, 3, 4]\n[5, 3, 1]", "[2, 3, 4, 5]\n[6, 5]"], answer=0, why="1:4 takes indexes 1, 2, 3. ::-2 walks backwards from the end, two at a time."),
"For a week of `temps`, make `first_three`, `last_two`, `middle` (all but the first and last), `backwards`, and `top3` (three highest, highest first).",
r'''
temps = [31, 28, 35, 30, 33, 29, 36]

first_three = ...
last_two = ...
middle = ...
backwards = ...
top3 = ...

print(top3)
''',
["Each one is a single slice.", "top3: sort high to low, then slice the first 3."],
"`top3 = sorted(temps, reverse=True)[:3]`",
r'''
assert first_three == [31, 28, 35], f"first_three: {first_three!r}"
assert last_two == [29, 36], f"last_two: {last_two!r}"
assert middle == [28, 35, 30, 33, 29], f"middle: {middle!r}"
assert backwards == [36, 29, 33, 30, 35, 28, 31], f"backwards: {backwards!r}"
assert top3 == [36, 35, 33], f"top3: {top3!r}"
ns, out = _rerun(temps=[1, 2, 3, 4])
assert ns["middle"] == [2, 3] and ns["top3"] == [4, 3, 2], "Use slices of temps, not typed lists."
''',
r'''
temps = [31, 28, 35, 30, 33, 29, 36]

first_three = temps[:3]
last_two = temps[-2:]
middle = temps[1:-1]
backwards = temps[::-1]
top3 = sorted(temps, reverse=True)[:3]

print(top3)
'''),

L("w3l3", "Tuples, unpacking, zip and enumerate", 2,
"A **tuple** is like a list that cannot change: `point = (3, 4)`.\n\n**Unpacking** splits it: `x, y = point`. Swap two variables with `a, b = b, a`.\n\n- `zip(a, b)` pairs two lists item by item\n- `enumerate(items, 1)` gives `(number, item)` pairs",
r'''
point = (3, 4)
x, y = point
print(x, y)

names = ["Ana", "Ben"]
ages = [21, 19]
for name, age in zip(names, ages):
    print(name, "is", age)

for i, name in enumerate(names, 1):
    print(i, name)
''',
dict(code=r'''
a, b = 1, 2
a, b = b, a + b
print(a, b)
''', options=["2 3", "2 4", "1 2", "3 2"], answer=0, why="The right side is computed first with the OLD values (2, 1 + 2), then both are stored."),
"Use `zip` to build `pairs` (a list of `(name, mark)` tuples). Find `best`, the pair with the highest mark, using a loop with unpacking. Then print a ranking line for each pair like `1. Ana - 91` using `enumerate`.",
r'''
names = ["Ana", "Ben", "Cy"]
marks = [91, 78, 85]

pairs = ...
best = ...

# print "1. Ana - 91" etc.
''',
["`pairs = list(zip(names, marks))`", "Start `best = pairs[0]` and loop `for name, mark in pairs:`.", "`for i, (name, mark) in enumerate(pairs, 1):`"],
"Compare `mark > best[1]` to decide whether to replace best.",
r'''
assert pairs == [("Ana", 91), ("Ben", 78), ("Cy", 85)], f"pairs: {pairs!r}"
assert best == ("Ana", 91), f"best: {best!r}"
assert "1. Ana - 91" in _out and "3. Cy - 85" in _out, "Print lines like '1. Ana - 91'."
ns, out = _rerun(names=["X", "Y"], marks=[10, 20])
assert ns["best"] == ("Y", 20) and "2. Y - 20" in out, "With other names and marks, best should change too."
''',
r'''
names = ["Ana", "Ben", "Cy"]
marks = [91, 78, 85]

pairs = list(zip(names, marks))
best = pairs[0]
for name, mark in pairs:
    if mark > best[1]:
        best = (name, mark)

for i, (name, mark) in enumerate(pairs, 1):
    print(f"{i}. {name} - {mark}")
'''),

L("w3l4", "Dictionaries", 2,
"A **dict** maps keys to values: `ages = {\"Ana\": 21, \"Ben\": 19}`.\n- `ages[\"Ana\"]` reads, `ages[\"Cy\"] = 22` adds or updates\n- `ages.get(\"Zed\", 0)` reads with a default instead of crashing\n- `for k, v in ages.items():` loops over pairs\n\nThe **counting pattern**: `counts[x] = counts.get(x, 0) + 1`.",
r'''
stock = {"apple": 3, "pear": 5}
stock["apple"] += 2
stock["kiwi"] = 1
print(stock)
print(stock.get("mango", 0))
for fruit, n in stock.items():
    print(fruit, n)

counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
print(counts)
''',
dict(code=r'''
stock = {"apple": 3, "pear": 5}
stock["apple"] += 2
stock["kiwi"] = 1
print(len(stock), stock["apple"])
''', options=["2 5", "3 5", "3 3", "An error"], answer=1, why="kiwi is a new key (3 keys total) and apple went from 3 to 5."),
"Count the `votes` into a dict `counts`. Then find `winner` (the key with the most votes) by looping over `.items()`, and `total` (all votes).",
r'''
votes = ["red", "blue", "red", "green", "red", "blue"]

counts = {}
# count here

winner = ...
total = ...

print(counts, winner, total)
''',
["Use the counting pattern in a loop over votes.", "Track `best_n = 0` and `winner = None`; update when `n > best_n`."],
"`total` can be `len(votes)` or the sum of `counts.values()`.",
r'''
assert counts == {"red": 3, "blue": 2, "green": 1}, f"counts: {counts!r}"
assert winner == "red", f"winner: {winner!r}"
assert total == 6, f"total: {total!r}"
ns, out = _rerun(votes=["a", "b", "b"])
assert ns["winner"] == "b" and ns["counts"] == {"a": 1, "b": 2}, "With other votes the winner should change."
''',
r'''
votes = ["red", "blue", "red", "green", "red", "blue"]

counts = {}
for v in votes:
    counts[v] = counts.get(v, 0) + 1

winner = None
best_n = 0
for colour, n in counts.items():
    if n > best_n:
        winner, best_n = colour, n
total = sum(counts.values())

print(counts, winner, total)
'''),

L("w3l5", "Sets", 2,
"A **set** stores unique values, with no order: `{1, 2, 3}`. `set(my_list)` removes duplicates.\n- `a & b` in both\n- `a | b` in either\n- `a - b` in a but not in b\n\nChecking `x in some_set` is instant, even for millions of items.",
r'''
tags = ["ct", "mri", "ct", "xray", "mri"]
unique = set(tags)
print(unique, len(unique))

a = {1, 2, 3}
b = {3, 4}
print(a & b, a | b, a - b)
''',
dict(code=r'''
a = {1, 2, 3}
b = {2, 3, 4}
print(sorted(a & b), sorted(a | b), sorted(a - b))
''', options=["[2, 3] [1, 2, 3, 4] [1]", "[1, 4] [1, 2, 3, 4] [1]", "[2, 3] [1, 2, 2, 3, 3, 4] [1]", "[2, 3] [1, 2, 3, 4] [4]"], answer=0, why="& keeps shared items, | merges without duplicates, a - b keeps what only a has."),
"Two clubs. Make **sorted lists** `both`, `either` and `only_a`, and `unique_count`: how many different students there are.",
r'''
club_a = ["ana", "ben", "cy", "dev"]
club_b = ["cy", "eli", "ana", "fay"]

both = ...
either = ...
only_a = ...
unique_count = ...

print(both, only_a, unique_count)
''',
["Turn both lists into sets first.", "Use `&`, `|`, `-`, then wrap each in `sorted(...)`."],
"`unique_count = len(set(club_a) | set(club_b))`",
r'''
assert both == ["ana", "cy"], f"both: {both!r}"
assert either == ["ana", "ben", "cy", "dev", "eli", "fay"], f"either: {either!r}"
assert only_a == ["ben", "dev"], f"only_a: {only_a!r}"
assert unique_count == 6, f"unique_count: {unique_count!r}"
ns, out = _rerun(club_a=["x", "y"], club_b=["y"])
assert ns["both"] == ["y"] and ns["only_a"] == ["x"], "Use the club lists, not typed answers."
''',
r'''
club_a = ["ana", "ben", "cy", "dev"]
club_b = ["cy", "eli", "ana", "fay"]

a, b = set(club_a), set(club_b)
both = sorted(a & b)
either = sorted(a | b)
only_a = sorted(a - b)
unique_count = len(a | b)

print(both, only_a, unique_count)
'''),

L("w3l6", "Comprehensions", 3,
"A **list comprehension** builds a list in one line:\n\n`[expression for x in items if condition]`\n\nSo `[x * x for x in nums if x > 0]` means \"square of x, for every x in nums, but only if x > 0\".\n\nA one-line if/else is `a if condition else b`. There are also dict comprehensions: `{k: v for ...}`.",
r'''
nums = [1, 2, 3, 4, 5]
print([n * 10 for n in nums])
print([n for n in nums if n % 2 == 1])
print(["big" if n > 3 else "small" for n in nums])
words = ["hi", "hello"]
print({w: len(w) for w in words})
''',
dict(code=r'''
print([x * x for x in range(5) if x % 2 == 0])
''', options=["[0, 4, 16]", "[0, 1, 4, 9, 16]", "[4, 16]", "[1, 9]"], answer=0, why="range(5) is 0 to 4; the even ones are 0, 2, 4; their squares are 0, 4, 16."),
"Using **comprehensions**: `evens_squared` (squares of the even numbers in `nums`), `labels` (\"even\" or \"odd\" for each number) and `lengths` (a dict from each word to its length).",
r'''
nums = [3, 8, 1, 6, 10, 7]
words = ["python", "is", "fun"]

evens_squared = ...
labels = ...
lengths = ...

print(evens_squared, labels, lengths)
''',
["`[n * n for n in nums if ...]`", "`[\"even\" if ... else \"odd\" for n in nums]`", "`{w: len(w) for w in words}`"],
"The if at the END filters items; the if/else at the START chooses a value.",
r'''
assert evens_squared == [64, 36, 100], f"evens_squared: {evens_squared!r}"
assert labels == ["odd", "even", "odd", "even", "even", "odd"], f"labels: {labels!r}"
assert lengths == {"python": 6, "is": 2, "fun": 3}, f"lengths: {lengths!r}"
ns, out = _rerun(nums=[2, 3])
assert ns["evens_squared"] == [4] and ns["labels"] == ["even", "odd"], "Use nums, not typed answers."
''',
r'''
nums = [3, 8, 1, 6, 10, 7]
words = ["python", "is", "fun"]

evens_squared = [n * n for n in nums if n % 2 == 0]
labels = ["even" if n % 2 == 0 else "odd" for n in nums]
lengths = {w: len(w) for w in words}

print(evens_squared, labels, lengths)
'''),

L("w3l7", "BOSS: word frequency counter", 4,
"Boss level: text processing. This is how search engines and chatbots start: clean the text, split it into words, count.\n\nUseful: `text.lower()`, `text.replace(\".\", \"\")`, `text.split()` (splits on any whitespace).",
r'''
text = "Hello, World! Hello."
for ch in ".,!?":
    text = text.replace(ch, "")
print(text.lower().split())
''',
dict(code=r'''
print("a  b\nc".split())
''', options=["['a', 'b', 'c']", "['a', '', 'b', 'c']", "['a  b', 'c']", "['a b c']"], answer=0, why="split() with no argument splits on ANY whitespace and ignores repeats."),
"From `text`: remove `. , ! ?`, lowercase it, split into words, count them into `freq`, then find `top` (most common word), `top_count`, and `unique_words` (sorted list of distinct words).",
r'''
text = "The cat and the hat. The END, and the start!"

freq = {}
top = None
top_count = 0
unique_words = []

print(top, top_count)
''',
["Clean: loop over \".,!?\" and replace each with \"\".", "`words = text.lower().split()`", "Count with the dict pattern, then find the max like the voting lesson."],
"`unique_words = sorted(freq)`: looping over a dict gives its keys.",
r'''
assert freq == {"the": 4, "cat": 1, "and": 2, "hat": 1, "end": 1, "start": 1}, f"freq: {freq!r}"
assert top == "the" and top_count == 4, f"top: {top!r}, top_count: {top_count!r}"
assert unique_words == ["and", "cat", "end", "hat", "start", "the"], f"unique_words: {unique_words!r}"
ns, out = _rerun(text="Hi! hi, HI. bye?")
assert ns["top"] == "hi" and ns["top_count"] == 3 and ns["freq"] == {"hi": 3, "bye": 1}, "With text 'Hi! hi, HI. bye?' expected hi x3."
''',
r'''
text = "The cat and the hat. The END, and the start!"

clean = text
for ch in ".,!?":
    clean = clean.replace(ch, "")
words = clean.lower().split()

freq = {}
for w in words:
    freq[w] = freq.get(w, 0) + 1

top = None
top_count = 0
for w, n in freq.items():
    if n > top_count:
        top, top_count = w, n
unique_words = sorted(freq)

print(top, top_count)
''', boss=True),
]))

# ---------------------------------------------------------------- WORLD 4
WORLDS.append(dict(n=4, title="Functions and Strings", icon="🧩", rank="Engineer",
    goal="Package logic into reusable functions. This is the single most important habit of good programmers.",
    lessons=[
L("w4l1", "def and return", 2,
"A **function** is a named recipe:\n\n```\ndef square(x):\n    return x * x\n```\n\nCall it with `square(5)`. `return` sends a value **back** to whoever called. `print` only shows it on screen, which is not the same thing!\n\nA function with no `return` gives back `None`.",
r'''
def square(x):
    return x * x

def greet(name):
    print("Hi", name)      # shows, returns None

y = square(5) + square(2)
print(y)
r = greet("Ada")
print(r)
''',
dict(code=r'''
def double(x):
    print(x * 2)

result = double(4)
print(result)
''', options=["8\n8", "8\nNone", "None\n8", "8"], answer=1, why="double PRINTS 8 but has no return, so result is None."),
"Write three functions: `area_rectangle(w, h)` returns the area, `is_even(n)` returns True or False, and `bmi(weight_kg, height_m)` returns weight / height squared, rounded to 1 decimal.",
r'''
def area_rectangle(w, h):
    ...

def is_even(n):
    ...

def bmi(weight_kg, height_m):
    ...

print(area_rectangle(3, 4), is_even(7), bmi(70, 1.75))
''',
["Each function is one `return` line.", "`is_even`: return the comparison itself, `n % 2 == 0`.", "`bmi`: `round(weight_kg / height_m ** 2, 1)`"],
"Use `return`, not `print`, inside the functions.",
r'''
assert area_rectangle(3, 4) == 12 and area_rectangle(0, 9) == 0, "area_rectangle(3, 4) should return 12."
assert is_even(8) is True and is_even(7) is False, "is_even should return True or False."
assert bmi(70, 1.75) == 22.9, f"bmi(70, 1.75) should return 22.9, got {bmi(70, 1.75)!r}"
assert bmi(50, 1.6) == 19.5, f"bmi(50, 1.6) should return 19.5, got {bmi(50, 1.6)!r}"
''',
r'''
def area_rectangle(w, h):
    return w * h

def is_even(n):
    return n % 2 == 0

def bmi(weight_kg, height_m):
    return round(weight_kg / height_m ** 2, 1)

print(area_rectangle(3, 4), is_even(7), bmi(70, 1.75))
'''),

L("w4l2", "Default and keyword arguments", 2,
"Parameters can have **defaults**: `def power(base, exp=2):` means exp is 2 unless you pass one.\n\nYou can pass arguments **by name** in any order: `power(exp=3, base=2)`.\n\nRule: parameters with defaults go after the ones without.",
r'''
def power(base, exp=2):
    return base ** exp

print(power(5))          # uses exp=2
print(power(2, 10))
print(power(exp=3, base=2))
''',
dict(code=r'''
def power(base, exp=2):
    return base ** exp

print(power(3), power(2, 3), power(exp=1, base=9))
''', options=["9 8 9", "9 6 9", "6 8 9", "9 8 1"], answer=0, why="3**2 = 9, 2**3 = 8, 9**1 = 9."),
"Write `greet(name, greeting=\"Hello\", punctuation=\"!\")` returning e.g. \"Hello, Ada!\", and `total_price(price, qty=1, discount=0.0)` returning price x qty x (1 - discount), rounded to 2 decimals.",
r'''
def greet(name, greeting="Hello", punctuation="!"):
    ...

def total_price(price, qty=1, discount=0.0):
    ...

print(greet("Ada"), greet("Bo", "Hi", "?"), total_price(9.99, 3, discount=0.1))
''',
["greet: an f-string `f\"{greeting}, {name}{punctuation}\"`.", "total_price: `round(price * qty * (1 - discount), 2)`."],
"The defaults are already written for you. Just use the parameter names in the body.",
r'''
assert greet("Ada") == "Hello, Ada!", f"greet('Ada') returned {greet('Ada')!r}"
assert greet("Bo", "Hi", "?") == "Hi, Bo?", f"greet('Bo', 'Hi', '?') returned {greet('Bo', 'Hi', '?')!r}"
assert greet(punctuation=".", name="Cy") == "Hello, Cy."
assert total_price(10) == 10 and total_price(9.99, 3, discount=0.1) == 26.97, f"total_price(9.99, 3, discount=0.1) returned {total_price(9.99, 3, discount=0.1)!r}"
''',
r'''
def greet(name, greeting="Hello", punctuation="!"):
    return f"{greeting}, {name}{punctuation}"

def total_price(price, qty=1, discount=0.0):
    return round(price * qty * (1 - discount), 2)

print(greet("Ada"), greet("Bo", "Hi", "?"), total_price(9.99, 3, discount=0.1))
'''),

L("w4l3", "String methods", 3,
"Strings come with tools. They return **new** strings (strings never change in place):\n- `.lower()` `.upper()` `.capitalize()` `.title()`\n- `.strip()` removes spaces at both ends\n- `.split()` text to list, `\" \".join(list)` list to text\n- `.replace(a, b)`, `.startswith(x)`, `.isdigit()`, `.isalpha()`, `.isalnum()`",
r'''
s = "  hello WORLD  "
print(repr(s.strip()))
print(s.strip().capitalize())
parts = "2026-12-07".split("-")
print(parts, "/".join(parts))
print("abc123".isalnum(), "42".isdigit(), "x".isalpha())
''',
dict(code=r'''
words = "  Hello  World ".split()
print("-".join(words).lower())
''', options=["hello-world", "-hello--world-", "Hello-World", "hello world"], answer=0, why="split() drops all the extra spaces, join puts a - between the words, lower() does the rest."),
"Write `clean_name(s)`: \"  aDA   loveLACE \" becomes \"Ada Lovelace\". Write `slugify(title)`: \"Hello World 2026!\" becomes \"hello-world-2026\" (keep only letters, digits and spaces, lowercase, join words with -). Write `count_vowels(s)`.",
r'''
def clean_name(s):
    ...

def slugify(title):
    ...

def count_vowels(s):
    ...

print(clean_name("  aDA   loveLACE "), slugify("Hello World 2026!"), count_vowels("Education"))
''',
["clean_name: split, capitalize each word, join with a space.", "slugify: build a new string keeping only `ch.isalnum() or ch == \" \"`, then lower, split, join with \"-\".", "count_vowels: loop and check `ch.lower() in \"aeiou\"`."],
"`\" \".join(w.capitalize() for w in s.split())`",
r'''
assert clean_name("  aDA   loveLACE ") == "Ada Lovelace", f"clean_name returned {clean_name('  aDA   loveLACE ')!r}"
assert clean_name("grace") == "Grace"
assert slugify("Hello World 2026!") == "hello-world-2026", f"slugify returned {slugify('Hello World 2026!')!r}"
assert slugify("  Python: Zero -> Hero ") == "python-zero-hero", f"slugify('  Python: Zero -> Hero ') returned {slugify('  Python: Zero -> Hero ')!r}"
assert count_vowels("Education") == 5 and count_vowels("rhythm") == 0, "count_vowels('Education') should be 5."
''',
r'''
def clean_name(s):
    return " ".join(w.capitalize() for w in s.split())

def slugify(title):
    kept = ""
    for ch in title:
        if ch.isalnum() or ch == " ":
            kept += ch
    return "-".join(kept.lower().split())

def count_vowels(s):
    n = 0
    for ch in s:
        if ch.lower() in "aeiou":
            n += 1
    return n

print(clean_name("  aDA   loveLACE "), slugify("Hello World 2026!"), count_vowels("Education"))
'''),

L("w4l4", "Scope and returning several values", 3,
"Variables created inside a function are **local**: they exist only while it runs, and they don't touch variables outside with the same name.\n\nA function can return several values as a tuple: `return low, high`. The caller unpacks: `lo, hi = f(...)`.",
r'''
x = 10
def f():
    x = 5          # a NEW local x
    return x
print(f(), x)

def min_max(nums):
    return min(nums), max(nums)
lo, hi = min_max([4, 1, 9])
print(lo, hi)
''',
dict(code=r'''
x = 10
def f():
    x = 5
    return x

print(f(), x)
''', options=["5 10", "5 5", "10 10", "10 5"], answer=0, why="The x inside f is a separate local variable. The outer x stays 10."),
"Write `stats(nums)` that returns `(smallest, largest, mean)` with mean rounded to 2 decimals. **Do not** use the built-in `min`, `max` or `sum`: one loop is enough.",
r'''
def stats(nums):
    ...

lo, hi, avg = stats([4, 8, 15, 16, 23, 42])
print(lo, hi, avg)
''',
["Start `smallest = largest = nums[0]` and `total = 0`.", "In one loop, update all three.", "`return smallest, largest, round(total / len(nums), 2)`"],
"Starting smallest at 0 is a classic bug: it breaks when all numbers are positive.",
r'''
for bad in ("min(", "max(", "sum("):
    assert bad not in _src, f"Do it with a loop: don't use {bad[:-1]}()."
assert stats([4, 8, 15, 16, 23, 42]) == (4, 42, 18.0), f"stats([4, 8, 15, 16, 23, 42]) returned {stats([4, 8, 15, 16, 23, 42])!r}"
assert stats([5]) == (5, 5, 5.0)
assert stats([-3, -7, -1]) == (-7, -1, -3.67), f"stats([-3, -7, -1]) returned {stats([-3, -7, -1])!r}"
''',
r'''
def stats(nums):
    smallest = largest = nums[0]
    total = 0
    for n in nums:
        if n < smallest:
            smallest = n
        if n > largest:
            largest = n
        total += n
    return smallest, largest, round(total / len(nums), 2)

lo, hi, avg = stats([4, 8, 15, 16, 23, 42])
print(lo, hi, avg)
'''),

L("w4l5", "Recursion", 3,
"A **recursive** function calls itself on a smaller problem.\n\nIt needs two parts:\n- a **base case** that answers directly (stops the calls)\n- a **recursive case** that shrinks the problem\n\n`factorial(4) = 4 * factorial(3) = 4 * 3 * factorial(2) ...` until `factorial(0) = 1`.",
r'''
def countdown(n):
    if n == 0:
        print("go!")
        return
    print(n)
    countdown(n - 1)

countdown(3)
''',
dict(code=r'''
def f(n):
    if n == 0:
        return 0
    return n + f(n - 1)

print(f(4))
''', options=["10", "4", "0", "24"], answer=0, why="f(4) = 4 + 3 + 2 + 1 + 0 = 10."),
"Write these **recursively** (each must call itself): `factorial(n)`, `sum_digits(n)` (1234 gives 10) and `power(b, e)` for whole e >= 0.",
r'''
def factorial(n):
    ...

def sum_digits(n):
    ...

def power(b, e):
    ...

print(factorial(5), sum_digits(1234), power(2, 10))
''',
["factorial: base case n == 0 returns 1.", "sum_digits: last digit is `n % 10`, the rest is `n // 10`. Base case: n < 10.", "power: b ** 0 is 1; otherwise b * power(b, e - 1)."],
"Without a base case you get RecursionError: the function never stops calling itself.",
r'''
import re as _re
for fn in ("factorial", "sum_digits", "power"):
    assert len(_re.findall(r"\b" + fn + r"\(", _src)) >= 2, f"{fn} must call itself (be recursive)."
assert factorial(0) == 1 and factorial(5) == 120 and factorial(10) == 3628800, "factorial(5) should be 120."
assert sum_digits(1234) == 10 and sum_digits(7) == 7 and sum_digits(9999) == 36, "sum_digits(1234) should be 10."
assert power(2, 10) == 1024 and power(5, 0) == 1, "power(2, 10) should be 1024."
''',
r'''
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

def sum_digits(n):
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)

def power(b, e):
    if e == 0:
        return 1
    return b * power(b, e - 1)

print(factorial(5), sum_digits(1234), power(2, 10))
'''),

L("w4l6", "Functions as values: sorted(key=), lambda", 3,
"Functions are values too: you can pass one into another function.\n\n`sorted(items, key=f)` sorts by `f(item)`. `max(items, key=f)` finds the item with the biggest `f(item)`.\n\nA **lambda** is a tiny unnamed function: `lambda p: p[1]` means \"given p, return p[1]\".\n\nTo sort by several things, return a tuple: `key=lambda s: (-s[1], s[0])` sorts by score high-to-low, then name A-Z.",
r'''
words = ["kiwi", "fig", "banana"]
print(sorted(words, key=len))
print(max(words, key=len))

people = [("Ana", 31), ("Ben", 25)]
print(sorted(people, key=lambda p: p[1]))

def shout(s):
    return s.upper() + "!"
print(list(map(shout, ["hi", "yo"])))
''',
dict(code=r'''
words = ["kiwi", "fig", "banana"]
print(sorted(words, key=len))
print(max(words, key=len))
''', options=["['fig', 'kiwi', 'banana']\nbanana", "['banana', 'fig', 'kiwi']\nkiwi", "['fig', 'kiwi', 'banana']\nkiwi", "['kiwi', 'fig', 'banana']\nbanana"], answer=0, why="key=len sorts by length: 3, 4, 6."),
"Write `rank(students)`: sorted by score high to low, ties by name A-Z. `top_name(students)`: name of the highest score. `apply_to_all(func, items)`: a list of `func(x)` for each item.",
r'''
students = [("Ana", 88), ("Ben", 95), ("Cy", 88), ("Dev", 70)]

def rank(students):
    ...

def top_name(students):
    ...

def apply_to_all(func, items):
    ...

print(rank(students))
print(top_name(students), apply_to_all(len, ["a", "abc"]))
''',
["rank: `sorted(students, key=lambda s: (-s[1], s[0]))`", "top_name: `max(..., key=...)[0]`", "apply_to_all: a list comprehension calling func."],
"A minus sign on a number in the key flips that part of the order.",
r'''
s = [("Ana", 88), ("Ben", 95), ("Cy", 88), ("Dev", 70)]
assert rank(s) == [("Ben", 95), ("Ana", 88), ("Cy", 88), ("Dev", 70)], f"rank returned {rank(s)!r}"
assert rank([("Zed", 1), ("Amy", 1)]) == [("Amy", 1), ("Zed", 1)], "Ties should be sorted by name."
assert top_name(s) == "Ben", f"top_name returned {top_name(s)!r}"
assert apply_to_all(len, ["a", "abc"]) == [1, 3] and apply_to_all(lambda x: x * 2, [1, 2]) == [2, 4]
''',
r'''
students = [("Ana", 88), ("Ben", 95), ("Cy", 88), ("Dev", 70)]

def rank(students):
    return sorted(students, key=lambda s: (-s[1], s[0]))

def top_name(students):
    return max(students, key=lambda s: s[1])[0]

def apply_to_all(func, items):
    return [func(x) for x in items]

print(rank(students))
print(top_name(students), apply_to_all(len, ["a", "abc"]))
'''),

L("w4l7", "BOSS: palindromes, anagrams and a secret cipher", 4,
"Boss level: three classic string puzzles.\n\n- A **palindrome** reads the same backwards (ignore case and punctuation).\n- **Anagrams** use exactly the same letters.\n- The **Caesar cipher** shifts each letter along the alphabet.\n\n`ord(\"a\")` is 97 and `chr(97)` is \"a\": letters are numbers underneath. `%` 26 wraps z back to a.",
r'''
print(ord("a"), ord("z"), chr(100))
s = "Race car!"
letters = [ch.lower() for ch in s if ch.isalpha()]
print(letters, letters == letters[::-1])
print(sorted("listen") == sorted("silent"))
''',
dict(code=r'''
print(chr((ord("y") - ord("a") + 3) % 26 + ord("a")))
''', options=["b", "|", "a", "c"], answer=0, why="y is letter 24; 24 + 3 = 27; 27 % 26 = 1, which is b. The % wraps around the alphabet."),
"Write `is_palindrome(s)` (ignore case and non-letters), `are_anagrams(a, b)` (ignore spaces and case), and `caesar(text, shift)` that shifts letters (keep upper/lower case, leave other characters alone).",
r'''
def is_palindrome(s):
    ...

def are_anagrams(a, b):
    ...

def caesar(text, shift):
    ...

print(is_palindrome("A man, a plan, a canal: Panama"), are_anagrams("Listen", "Silent"), caesar("Hello, World!", 3))
''',
["Palindrome: keep only letters (lowercase), compare with the reversed version.", "Anagram: compare `sorted(...)` of the cleaned strings.", "Caesar: for each letter, pick `base = ord('a')` or `ord('A')`, then `chr((ord(ch) - base + shift) % 26 + base)`."],
"In Python, `%` of a negative number stays positive, so `caesar(x, -3)` decodes for free.",
r'''
assert is_palindrome("A man, a plan, a canal: Panama") is True
assert is_palindrome("Hello") is False and is_palindrome("Was it a car or a cat I saw?") is True
assert are_anagrams("Listen", "Silent") and are_anagrams("Dormitory", "dirty room") and not are_anagrams("abc", "abd")
assert caesar("Hello, World!", 3) == "Khoor, Zruog!", f"caesar('Hello, World!', 3) returned {caesar('Hello, World!', 3)!r}"
assert caesar("xyz", 3) == "abc", "Letters should wrap around: caesar('xyz', 3) is 'abc'."
assert caesar(caesar("Secret Msg 42", 7), -7) == "Secret Msg 42", "Shifting back by -7 should decode."
''',
r'''
def is_palindrome(s):
    letters = [ch.lower() for ch in s if ch.isalpha()]
    return letters == letters[::-1]

def are_anagrams(a, b):
    clean = lambda s: sorted(s.replace(" ", "").lower())
    return clean(a) == clean(b)

def caesar(text, shift):
    out = ""
    for ch in text:
        if ch.isalpha():
            base = ord("a") if ch.islower() else ord("A")
            out += chr((ord(ch) - base + shift) % 26 + base)
        else:
            out += ch
    return out

print(is_palindrome("A man, a plan, a canal: Panama"), are_anagrams("Listen", "Silent"), caesar("Hello, World!", 3))
''', boss=True),
]))

# ---------------------------------------------------------------- WORLD 5
WORLDS.append(dict(n=5, title="Errors, Classes and Modules", icon="🏗️", rank="Pro",
    goal="Write programs that survive bad input, model real things with classes, use Python's built-in toolbox, and save files.",
    lessons=[
L("w5l1", "Handling errors: try / except", 2,
"When something goes wrong Python raises an **exception**: `ValueError`, `ZeroDivisionError`, `KeyError`, `IndexError`, `TypeError`...\n\nYou can catch it instead of crashing:\n\n```\ntry:\n    risky code\nexcept ValueError:\n    what to do instead\n```\n\nCatch **specific** errors. A bare `except:` hides real bugs.",
r'''
for text in ["42", "abc"]:
    try:
        n = int(text)
        print("got", n)
    except ValueError:
        print(repr(text), "is not a number")

try:
    print(10 / 0)
except ZeroDivisionError as e:
    print("caught:", e)
''',
dict(code=r'''
try:
    x = int("abc")
    print("converted")
except ValueError:
    print("not a number")
print("done")
''', options=["not a number\ndone", "converted\ndone", "converted\nnot a number\ndone", "An error"], answer=0, why="int('abc') fails, so the rest of the try block is skipped and the except runs. Then the program continues."),
"Using try/except: `safe_divide(a, b)` returns None when b is 0. `parse_int(text, default=0)` returns the int, or default if it can't convert. `average_of_strings(items)` averages only the valid numbers (0 if none).",
r'''
def safe_divide(a, b):
    ...

def parse_int(text, default=0):
    ...

def average_of_strings(items):
    ...

print(safe_divide(10, 4), safe_divide(1, 0), parse_int("x", -1), average_of_strings(["10", "x", "20"]))
''',
["safe_divide: try `return a / b`, except ZeroDivisionError return None.", "parse_int: same idea with ValueError.", "average_of_strings: loop, try int(), keep a list of the good ones."],
"For the average, skip invalid items with `continue` inside the except.",
r'''
assert "try" in _src and "except" in _src, "Use try / except."
assert safe_divide(10, 4) == 2.5 and safe_divide(1, 0) is None, "safe_divide(1, 0) should return None."
assert parse_int("42") == 42 and parse_int("x") == 0 and parse_int("4.5", -1) == -1, "parse_int('x') should return 0."
assert average_of_strings(["10", "x", "20"]) == 15 and average_of_strings(["a", "b"]) == 0 and average_of_strings([]) == 0, "average_of_strings(['10', 'x', '20']) should be 15."
''',
r'''
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None

def parse_int(text, default=0):
    try:
        return int(text)
    except ValueError:
        return default

def average_of_strings(items):
    good = []
    for item in items:
        try:
            good.append(int(item))
        except ValueError:
            continue
    if not good:
        return 0
    return sum(good) / len(good)

print(safe_divide(10, 4), safe_divide(1, 0), parse_int("x", -1), average_of_strings(["10", "x", "20"]))
'''),

L("w5l2", "Raising your own errors", 3,
"Your functions should refuse bad input loudly, not return nonsense quietly:\n\n`raise ValueError(\"age must be 0 to 150\")`\n\n`isinstance(x, int)` checks a type. Raising early, with a clear message, saves hours of debugging later.",
r'''
def set_dose(mg):
    if not isinstance(mg, (int, float)):
        raise TypeError("dose must be a number")
    if mg <= 0:
        raise ValueError("dose must be positive")
    return mg

print(set_dose(5))
try:
    set_dose(-1)
except ValueError as e:
    print("refused:", e)
''',
dict(code=r'''
def check(age):
    if age < 0:
        raise ValueError("negative")
    return "ok"

try:
    print(check(5))
    print(check(-1))
except ValueError as e:
    print("error:", e)
''', options=["ok\nerror: negative", "error: negative", "ok\nok", "ok\nNone\nerror: negative"], answer=0, why="check(5) prints ok; check(-1) raises before printing, and the except catches it."),
"`set_age(age)`: raise TypeError if age is not an int, ValueError if it is below 0 or above 150, else return it. `withdraw(balance, amount)`: ValueError if amount <= 0, ValueError(\"insufficient funds\") if amount > balance, else return the new balance.",
r'''
def set_age(age):
    ...

def withdraw(balance, amount):
    ...

print(set_age(30), withdraw(100, 40))
''',
["Check the type first, then the range.", "Each bad case is `if ...: raise SomeError(\"message\")`."],
"`raise ValueError(\"insufficient funds\")`: the message is what goes in the brackets.",
r'''
def raises(err, f, *a):
    try:
        f(*a)
    except err as e:
        return str(e) or True
    return False
assert set_age(30) == 30 and set_age(0) == 0 and set_age(150) == 150
assert raises(TypeError, set_age, "30"), "set_age('30') should raise TypeError."
assert raises(ValueError, set_age, -1) and raises(ValueError, set_age, 151), "Out-of-range ages should raise ValueError."
assert withdraw(100, 40) == 60
assert raises(ValueError, withdraw, 100, 0), "withdraw(100, 0) should raise ValueError."
msg = raises(ValueError, withdraw, 50, 80)
assert msg and "insufficient" in str(msg), "withdraw(50, 80) should raise ValueError('insufficient funds')."
''',
r'''
def set_age(age):
    if not isinstance(age, int):
        raise TypeError("age must be an int")
    if age < 0 or age > 150:
        raise ValueError("age must be 0 to 150")
    return age

def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise ValueError("insufficient funds")
    return balance - amount

print(set_age(30), withdraw(100, 40))
'''),

L("w5l3", "Classes: your own types", 3,
"A **class** bundles data with the functions that work on it. It is a blueprint; each **object** made from it has its own data.\n\n```\nclass Dog:\n    def __init__(self, name):\n        self.name = name\n    def speak(self):\n        return self.name + \" says woof\"\n```\n\n`__init__` runs when you create one: `d = Dog(\"Rex\")`. `self` is \"this particular object\".",
r'''
class Patient:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.visits = []

    def add_visit(self, note):
        self.visits.append(note)

    def summary(self):
        return f"{self.name} ({self.age}): {len(self.visits)} visits"

p = Patient("Ana", 34)
p.add_visit("checkup")
print(p.summary())
''',
dict(code=r'''
class Counter:
    def __init__(self):
        self.n = 0
    def tick(self):
        self.n += 1

a = Counter()
b = Counter()
a.tick(); a.tick(); b.tick()
print(a.n, b.n)
''', options=["2 1", "3 3", "1 1", "3 0"], answer=0, why="Each object keeps its own self.n."),
"Build `BankAccount(owner, balance=0)` with `deposit(amount)` and `withdraw(amount)` (both raise ValueError for amounts <= 0; withdraw also if amount > balance). Keep `history`, a list like `[\"deposit 50\", \"withdraw 20\"]`, and `statement()` returning e.g. \"Ana: 30\".",
r'''
class BankAccount:
    def __init__(self, owner, balance=0):
        ...

    def deposit(self, amount):
        ...

    def withdraw(self, amount):
        ...

    def statement(self):
        ...

acc = BankAccount("Ana")
acc.deposit(50)
acc.withdraw(20)
print(acc.statement(), acc.history)
''',
["In `__init__` store `self.owner`, `self.balance`, `self.history = []`.", "Each method checks, changes self.balance, then appends to self.history.", "`statement`: `f\"{self.owner}: {self.balance}\"`"],
"Every method needs `self` as its first parameter, and you must write `self.balance`, not just `balance`.",
r'''
a = BankAccount("Ana")
a.deposit(50); a.withdraw(20)
assert a.balance == 30, f"balance should be 30, got {a.balance!r}"
assert a.history == ["deposit 50", "withdraw 20"], f"history: {a.history!r}"
assert a.statement() == "Ana: 30", f"statement(): {a.statement()!r}"
b = BankAccount("Bo", 10)
assert b.balance == 10 and a.balance == 30, "Each account should keep its own balance."
for bad in [lambda: b.withdraw(11), lambda: b.deposit(0), lambda: b.withdraw(-5)]:
    try:
        bad()
        raise AssertionError("Invalid deposits / withdrawals should raise ValueError.")
    except ValueError:
        pass
assert b.balance == 10, "A refused withdrawal must not change the balance."
''',
r'''
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.balance += amount
        self.history.append(f"deposit {amount}")

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            raise ValueError("invalid withdrawal")
        self.balance -= amount
        self.history.append(f"withdraw {amount}")

    def statement(self):
        return f"{self.owner}: {self.balance}"

acc = BankAccount("Ana")
acc.deposit(50)
acc.withdraw(20)
print(acc.statement(), acc.history)
'''),

L("w5l4", "Inheritance and __str__", 4,
"A class can **inherit** from another: `class Circle(Shape):` gets all of Shape's methods and can **override** some.\n\n`super().__init__(...)` runs the parent's setup.\n\nSpecial \"dunder\" methods hook into Python: `__str__` controls what `print(obj)` shows. `type(self).__name__` is the class's name as text.",
r'''
class Animal:
    def __init__(self, name):
        self.name = name
    def sound(self):
        return "..."
    def __str__(self):
        return f"{self.name} the {type(self).__name__} says {self.sound()}"

class Cat(Animal):
    def sound(self):
        return "meow"

print(Cat("Tom"))
print(Animal("Thing"))
''',
dict(code=r'''
class A:
    def hi(self):
        return "A"

class B(A):
    def hi(self):
        return "B" + super().hi()

print(B().hi())
''', options=["BA", "B", "A", "AB"], answer=0, why="B.hi returns 'B' plus whatever the parent's hi returns."),
"Make a base `Shape` with `area()` returning 0 and `__str__` returning e.g. \"Circle with area 3.14\" (2 decimals). Then `Rectangle(w, h)`, `Circle(r)` (use 3.14159) and `Square(side)`, which inherits from Rectangle.",
r'''
class Shape:
    def area(self):
        return 0
    def __str__(self):
        ...

class Rectangle(Shape):
    ...

class Circle(Shape):
    ...

class Square(Rectangle):
    ...

for s in [Rectangle(2, 3), Circle(1), Square(2)]:
    print(s)
''',
["`__str__`: `f\"{type(self).__name__} with area {self.area():.2f}\"`", "Rectangle: `__init__` stores w and h; `area` returns w * h.", "Square: `__init__(self, side)` calls `super().__init__(side, side)`. Nothing else needed!"],
"`:.2f` inside an f-string formats a number with 2 decimals.",
r'''
assert str(Rectangle(2, 3)) == "Rectangle with area 6.00", f"str(Rectangle(2, 3)) is {str(Rectangle(2, 3))!r}"
assert str(Circle(1)) == "Circle with area 3.14", f"str(Circle(1)) is {str(Circle(1))!r}"
assert str(Square(2)) == "Square with area 4.00", f"str(Square(2)) is {str(Square(2))!r}"
assert issubclass(Square, Rectangle) and issubclass(Circle, Shape)
assert "area" not in Square.__dict__, "Square should reuse Rectangle's area() via inheritance."
assert str(Shape()) == "Shape with area 0.00"
''',
r'''
class Shape:
    def area(self):
        return 0
    def __str__(self):
        return f"{type(self).__name__} with area {self.area():.2f}"

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w
        self.h = h
    def area(self):
        return self.w * self.h

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14159 * self.r ** 2

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

for s in [Rectangle(2, 3), Circle(1), Square(2)]:
    print(s)
'''),

L("w5l5", "Modules: Python's built-in toolbox", 2,
"Python comes with \"batteries included\". `import` brings a module in:\n- `math`: `sqrt`, `pi`, `floor`, `ceil`, `hypot`\n- `random`: random numbers (a fixed **seed** makes them repeatable)\n- `collections.Counter`: counting in one line\n- `datetime`: dates and times\n\n`from collections import Counter` imports one name. Later you'll `pip install` outside packages like NumPy.",
r'''
import math
import random
from collections import Counter
from datetime import date

print(math.sqrt(2), math.pi)
rng = random.Random(42)
print([rng.randint(1, 6) for _ in range(5)])
print(Counter("mississippi").most_common(2))
print(date(2026, 12, 25) - date(2026, 12, 7))
''',
dict(code=r'''
import math
print(math.sqrt(16), math.floor(2.7), math.ceil(2.1))
''', options=["4.0 2 3", "4 2 3", "4.0 3 2", "4.0 2 2"], answer=0, why="sqrt always returns a float; floor rounds down, ceil rounds up."),
"Write `hypotenuse(a, b)` (use math), `most_common_letter(text)` (letters only, lowercase, use Counter), `roll_dice(n, seed)` (n rolls 1-6 using `random.Random(seed)`), and `days_between(d1, d2)` for ISO dates like \"2026-01-01\".",
r'''
import math
import random
from collections import Counter
from datetime import date

def hypotenuse(a, b):
    ...

def most_common_letter(text):
    ...

def roll_dice(n, seed):
    ...

def days_between(d1, d2):
    ...

print(hypotenuse(3, 4), most_common_letter("Hello World"), roll_dice(3, 1), days_between("2026-01-01", "2026-12-07"))
''',
["`math.hypot(a, b)` or `math.sqrt(a*a + b*b)`.", "`Counter(ch for ch in text.lower() if ch.isalpha()).most_common(1)[0][0]`", "`rng = random.Random(seed)` then `rng.randint(1, 6)` n times.", "`(date.fromisoformat(d2) - date.fromisoformat(d1)).days`"],
"Make ONE Random object per call and draw all n rolls from it.",
r'''
import random as _r
assert hypotenuse(3, 4) == 5 and abs(hypotenuse(1, 1) - 2 ** 0.5) < 1e-12
assert most_common_letter("Hello World") == "l" and most_common_letter("AAb b") == "a"
g = _r.Random(7)
assert roll_dice(10, 7) == [g.randint(1, 6) for _ in range(10)], "Use random.Random(seed) and randint(1, 6)."
assert roll_dice(5, 1) == roll_dice(5, 1), "Same seed should give the same rolls."
assert days_between("2026-01-01", "2026-12-07") == 340, f"days_between returned {days_between('2026-01-01', '2026-12-07')!r}"
''',
r'''
import math
import random
from collections import Counter
from datetime import date

def hypotenuse(a, b):
    return math.hypot(a, b)

def most_common_letter(text):
    return Counter(ch for ch in text.lower() if ch.isalpha()).most_common(1)[0][0]

def roll_dice(n, seed):
    rng = random.Random(seed)
    return [rng.randint(1, 6) for _ in range(n)]

def days_between(d1, d2):
    return (date.fromisoformat(d2) - date.fromisoformat(d1)).days

print(hypotenuse(3, 4), most_common_letter("Hello World"), roll_dice(3, 1), days_between("2026-01-01", "2026-12-07"))
'''),

L("w5l6", "Files: saving and loading", 3,
"Programs forget everything when they stop, so we save to files.\n\n```\nwith open(\"notes.txt\", \"w\") as f:\n    f.write(\"hello\\n\")\n```\n\nModes: `\"w\"` write (replaces), `\"a\"` append, `\"r\"` read (default). `with` closes the file for you.\n\nReading: `for line in f:` gives lines that end in `\\n`, so use `.strip()`. (Here the files live on a small virtual disk inside your browser.)",
r'''
with open("shopping.txt", "w") as f:
    f.write("milk\n")
    f.write("eggs\n")

with open("shopping.txt", "a") as f:
    f.write("bread\n")

with open("shopping.txt") as f:
    for line in f:
        print("-", line.strip())
''',
dict(code=r'''
with open("demo.txt", "w") as f:
    f.write("a\nb\n")
with open("demo.txt") as f:
    print(len(f.readlines()))
''', options=["2", "3", "1", "4"], answer=0, why="Two \\n characters make two lines."),
"Write `save_scores(path, scores)` that writes one `name,score` line per item of a dict, and `load_scores(path)` that reads them back into a dict with **int** scores.",
r'''
def save_scores(path, scores):
    ...

def load_scores(path):
    ...

save_scores("scores.csv", {"ana": 91, "ben": 78})
print(load_scores("scores.csv"))
''',
["save: `with open(path, \"w\") as f:` then `f.write(f\"{name},{score}\\n\")` in a loop.", "load: for each line, `name, score = line.strip().split(\",\")`.", "Remember `int(score)`."],
"Skip empty lines when loading: `if not line.strip(): continue`.",
r'''
data = {"ana": 91, "ben": 78, "cy": 100}
save_scores("_t.csv", data)
with open("_t.csv") as f:
    raw = f.read()
assert "ana,91" in raw and raw.count("\n") >= 3, f"The file should have lines like 'ana,91'. It contains: {raw!r}"
assert load_scores("_t.csv") == data, f"load_scores returned {load_scores('_t.csv')!r}"
save_scores("_t.csv", {"x": 1})
assert load_scores("_t.csv") == {"x": 1}, "Saving again should replace the old file (use mode 'w')."
''',
r'''
def save_scores(path, scores):
    with open(path, "w") as f:
        for name, score in scores.items():
            f.write(f"{name},{score}\n")

def load_scores(path):
    result = {}
    with open(path) as f:
        for line in f:
            if not line.strip():
                continue
            name, score = line.strip().split(",")
            result[name] = int(score)
    return result

save_scores("scores.csv", {"ana": 91, "ben": 78})
print(load_scores("scores.csv"))
'''),

L("w5l7", "BOSS: a library system", 4,
"Boss level: design a class that keeps its data consistent no matter what the user does. This is what real software engineering looks like.\n\nThink first: what does the library need to **remember**? A set of all titles, and a dict `title -> borrower` for borrowed books.",
r'''
borrowed = {}
borrowed["Dune"] = "ana"
print("Dune" in borrowed, borrowed.get("Emma"))
del borrowed["Dune"]
print(borrowed)
''',
dict(code=r'''
books = {"Dune", "Emma"}
out = {"Dune": "ana"}
print(sorted(books - set(out)))
''', options=["['Emma']", "['Dune']", "['Dune', 'Emma']", "An error"], answer=0, why="set(out) is the set of the dict's keys, so subtracting it leaves the books nobody borrowed."),
"Build `Library` with `add_book(title)`, `borrow(title, person)` (KeyError if the book doesn't exist, ValueError if already borrowed), `return_book(title)` (ValueError if not borrowed), `available()` (sorted titles on the shelf) and `borrowed_by(person)` (sorted titles).",
r'''
class Library:
    def __init__(self):
        ...

lib = Library()
for t in ["Dune", "Emma", "Ulysses"]:
    lib.add_book(t)
lib.borrow("Dune", "ana")
print(lib.available(), lib.borrowed_by("ana"))
''',
["`__init__`: `self.books = set()` and `self.loans = {}`.", "borrow: check `title not in self.books` (KeyError), then `title in self.loans` (ValueError).", "available: titles in books but not in loans, sorted."],
"`borrowed_by`: `sorted(t for t, p in self.loans.items() if p == person)`",
r'''
lib = Library()
for t in ["Dune", "Emma", "Ulysses"]:
    lib.add_book(t)
lib.borrow("Dune", "ana"); lib.borrow("Emma", "ana")
assert lib.available() == ["Ulysses"], f"available(): {lib.available()!r}"
assert lib.borrowed_by("ana") == ["Dune", "Emma"] and lib.borrowed_by("bo") == []
for bad, err in [(lambda: lib.borrow("Nope", "bo"), KeyError), (lambda: lib.borrow("Dune", "bo"), ValueError), (lambda: lib.return_book("Ulysses"), ValueError)]:
    try:
        bad()
        raise AssertionError(f"Expected {err.__name__}.")
    except err:
        pass
lib.return_book("Dune")
assert lib.available() == ["Dune", "Ulysses"] and lib.borrowed_by("ana") == ["Emma"], "return_book should put it back on the shelf."
assert Library().available() == [], "Each Library must have its own books (create them in __init__)."
''',
r'''
class Library:
    def __init__(self):
        self.books = set()
        self.loans = {}

    def add_book(self, title):
        self.books.add(title)

    def borrow(self, title, person):
        if title not in self.books:
            raise KeyError(title)
        if title in self.loans:
            raise ValueError(f"{title} is already borrowed")
        self.loans[title] = person

    def return_book(self, title):
        if title not in self.loans:
            raise ValueError(f"{title} is not borrowed")
        del self.loans[title]

    def available(self):
        return sorted(self.books - set(self.loans))

    def borrowed_by(self, person):
        return sorted(t for t, p in self.loans.items() if p == person)

lib = Library()
for t in ["Dune", "Emma", "Ulysses"]:
    lib.add_book(t)
lib.borrow("Dune", "ana")
print(lib.available(), lib.borrowed_by("ana"))
''', boss=True),
]))

# ---------------------------------------------------------------- WORLD 6
WORLDS.append(dict(n=6, title="Think Like a Programmer", icon="🧠", rank="Problem Solver",
    goal="Grids, searching, sorting, speed and stacks: the algorithmic thinking that separates coders from engineers. The boss is exactly what segmentation software does.",
    lessons=[
L("w6l1", "Grids: lists of lists", 2,
"A 2D grid is a list of rows: `grid[row][col]`. An image is exactly this: rows of pixel values.\n\n`len(grid)` is the number of rows, `len(grid[0])` the number of columns. Walk every cell with two nested loops.",
r'''
grid = [[1, 2, 3],
        [4, 5, 6]]
print(grid[1][2])
for r in range(len(grid)):
    for c in range(len(grid[0])):
        print(grid[r][c], end=" ")
    print()
''',
dict(code=r'''
g = [[1, 2, 3], [4, 5, 6]]
print(g[1][0], len(g), len(g[0]))
''', options=["4 2 3", "2 2 3", "4 3 2", "2 3 2"], answer=0, why="Row 1, column 0 is 4; there are 2 rows of 3 columns."),
"Write `transpose(grid)` (rows become columns), `row_sums(grid)` and `col_sums(grid)`.",
r'''
def transpose(grid):
    ...

def row_sums(grid):
    ...

def col_sums(grid):
    ...

g = [[1, 2, 3], [4, 5, 6]]
print(transpose(g), row_sums(g), col_sums(g))
''',
["transpose: new row c is `[grid[r][c] for r in range(rows)]`, for each column c.", "row_sums: one sum per row.", "col_sums: the row_sums of the transpose!"],
"Reusing `transpose` makes `col_sums` a one-liner.",
r'''
g = [[1, 2, 3], [4, 5, 6]]
assert transpose(g) == [[1, 4], [2, 5], [3, 6]], f"transpose: {transpose(g)!r}"
assert row_sums(g) == [6, 15] and col_sums(g) == [5, 7, 9], f"row_sums {row_sums(g)!r}, col_sums {col_sums(g)!r}"
assert transpose([[7]]) == [[7]] and g == [[1, 2, 3], [4, 5, 6]], "Don't change the input grid."
''',
r'''
def transpose(grid):
    return [[grid[r][c] for r in range(len(grid))] for c in range(len(grid[0]))]

def row_sums(grid):
    return [sum(row) for row in grid]

def col_sums(grid):
    return row_sums(transpose(grid))

g = [[1, 2, 3], [4, 5, 6]]
print(transpose(g), row_sums(g), col_sums(g))
'''),

L("w6l2", "Searching: linear vs binary", 3,
"**Linear search** checks items one by one: up to n steps.\n\n**Binary search** works on a **sorted** list: look at the middle, then throw away the half that can't contain the target. A million items takes only about 20 steps.\n\nKeep two pointers `lo` and `hi`, and loop `while lo <= hi`.",
r'''
import math
for n in [10, 1000, 1_000_000]:
    print(n, "items: linear up to", n, "steps, binary about", math.ceil(math.log2(n)))
''',
dict(code=r'''
nums = [2, 4, 6, 8, 10, 12, 14, 16]
lo, hi, steps = 0, len(nums) - 1, 0
while lo <= hi:
    steps += 1
    mid = (lo + hi) // 2
    if nums[mid] == 14:
        break
    elif nums[mid] < 14:
        lo = mid + 1
    else:
        hi = mid - 1
print(mid, steps)
''', options=["6 3", "6 7", "7 3", "3 1"], answer=0, why="mid = 3 (8), then 5 (12), then 6 (14): found at index 6 in 3 steps."),
"Write `linear_search(items, target)` and `binary_search(sorted_items, target)`. Both return the index or -1. Don't use `.index()` or `in`.",
r'''
def linear_search(items, target):
    ...

def binary_search(sorted_items, target):
    ...

data = list(range(0, 100, 3))
print(linear_search(data, 27), binary_search(data, 27), binary_search(data, 28))
''',
["linear: `for i in range(len(items)):` and return i on a match; return -1 after the loop.", "binary: `lo, hi = 0, len(sorted_items) - 1`, then the loop from the example.", "If the target is bigger than the middle, move lo; if smaller, move hi."],
"Return -1 only AFTER the loop has finished, not inside it.",
r'''
assert ".index(" not in _src, "Write the search yourself, without .index()."
data = list(range(0, 100, 3))
for t in [0, 27, 99, 28, -5, 100]:
    want = data.index(t) if t in data else -1
    assert linear_search(data, t) == want, f"linear_search(data, {t}) should be {want}"
    assert binary_search(data, t) == want, f"binary_search(data, {t}) should be {want}, got {binary_search(data, t)!r}"
big = list(range(0, 2_000_000, 2))
assert binary_search(big, 1_999_998) == 999_999 and binary_search(big, 7) == -1
assert binary_search([], 3) == -1 and linear_search([], 3) == -1
''',
r'''
def linear_search(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1

def binary_search(sorted_items, target):
    lo, hi = 0, len(sorted_items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if sorted_items[mid] == target:
            return mid
        if sorted_items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

data = list(range(0, 100, 3))
print(linear_search(data, 27), binary_search(data, 27), binary_search(data, 28))
'''),

L("w6l3", "Sorting by hand", 3,
"**Bubble sort**: walk through the list, swapping neighbours that are in the wrong order. After each pass the biggest remaining item has \"bubbled\" to the end. Repeat.\n\nIt takes about n x n steps, so it is slow on big lists. Python's `sorted()` uses Timsort, which is much faster. But writing a sort yourself trains your loop logic.\n\n**Merging** two sorted lists is the heart of merge sort: repeatedly take the smaller front item.",
r'''
x = [5, 1, 4, 2]
for i in range(len(x) - 1):
    if x[i] > x[i + 1]:
        x[i], x[i + 1] = x[i + 1], x[i]
    print(x)
''',
dict(code=r'''
x = [5, 1, 4, 2]
for i in range(len(x) - 1):
    if x[i] > x[i + 1]:
        x[i], x[i + 1] = x[i + 1], x[i]
print(x)
''', options=["[1, 4, 2, 5]", "[1, 2, 4, 5]", "[1, 5, 4, 2]", "[5, 4, 2, 1]"], answer=0, why="One pass carries 5 to the end, but the rest is not sorted yet."),
"Write `bubble_sort(items)` that returns a **new** sorted list (no `sorted()` or `.sort()`), and `merge(a, b)` that merges two sorted lists into one sorted list.",
r'''
def bubble_sort(items):
    ...

def merge(a, b):
    ...

print(bubble_sort([5, 1, 4, 2, 8]), merge([1, 4, 9], [2, 3, 10]))
''',
["Copy first: `x = list(items)`.", "Repeat passes `len(x)` times (a loop around the example's loop).", "merge: two indexes i and j; append the smaller of a[i], b[j]; then add whatever is left."],
"After the merge loop, `result += a[i:] + b[j:]` adds the leftovers.",
r'''
assert "sorted(" not in _src and ".sort(" not in _src, "Sort it yourself: no sorted() or .sort()."
import random as _r
rng = _r.Random(3)
for _ in range(20):
    data = [rng.randint(-50, 50) for _ in range(rng.randint(0, 25))]
    copy = list(data)
    got = bubble_sort(data)
    assert data == copy, "bubble_sort must not change the original list."
    assert got == sorted(data), f"bubble_sort({data}) gave {got}"
assert merge([1, 4, 9], [2, 3, 10]) == [1, 2, 3, 4, 9, 10], f"merge gave {merge([1, 4, 9], [2, 3, 10])!r}"
assert merge([], [1, 2]) == [1, 2] and merge([5], []) == [5] and merge([1, 1], [1]) == [1, 1, 1]
''',
r'''
def bubble_sort(items):
    x = list(items)
    for _ in range(len(x)):
        for i in range(len(x) - 1):
            if x[i] > x[i + 1]:
                x[i], x[i + 1] = x[i + 1], x[i]
    return x

def merge(a, b):
    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result += a[i:] + b[j:]
    return result

print(bubble_sort([5, 1, 4, 2, 8]), merge([1, 4, 9], [2, 3, 10]))
'''),

L("w6l4", "Speed: trade memory for time", 4,
"Two nested loops over n items take about n x n steps: fine for 100 items, painful for 100,000.\n\nA dict or set lookup is (almost) instant. So the classic trick: **remember what you've seen** in a dict as you go, and answer each question in one pass.\n\nThis is \"Big-O\" thinking: O(n squared) vs O(n).",
r'''
import time
nums = list(range(3000))
t = time.time()
pairs = 0
for a in nums:
    for b in nums:
        pairs += 1
print("nested:", pairs, "steps", round(time.time() - t, 2), "s")

t = time.time()
seen = set(nums)
hits = sum(1 for x in nums if (2999 - x) in seen)
print("set:", len(nums), "steps", round(time.time() - t, 4), "s")
''',
dict(code=r'''
seen = {}
for i, x in enumerate([3, 8, 3, 5]):
    seen[x] = i
print(seen)
''', options=["{3: 2, 8: 1, 5: 3}", "{3: 0, 8: 1, 5: 3}", "{3: 0, 8: 1, 3: 2, 5: 3}", "{0: 3, 1: 8, 2: 3, 3: 5}"], answer=0, why="Keys are unique: the second 3 overwrites index 0 with index 2."),
"Write `two_sum(nums, target)`: return `(i, j)` with i < j and nums[i] + nums[j] == target, or None. Use **one loop** and a dict. Also `first_duplicate(items)`: the first item that appears a second time, or None.",
r'''
def two_sum(nums, target):
    ...

def first_duplicate(items):
    ...

print(two_sum([2, 7, 11, 15], 9), first_duplicate(["a", "b", "c", "b", "a"]))
''',
["two_sum: for each `j, x`, the partner you need is `target - x`. Is it already in `seen`?", "If yes, return `(seen[need], j)`; else store `seen[x] = j`.", "first_duplicate: a set of items seen so far."],
"Check the dict BEFORE storing the current number, so a number never pairs with itself.",
r'''
assert two_sum([2, 7, 11, 15], 9) == (0, 1), f"two_sum([2, 7, 11, 15], 9) gave {two_sum([2, 7, 11, 15], 9)!r}"
assert two_sum([3, 3], 6) == (0, 1) and two_sum([1, 2], 7) is None and two_sum([5], 10) is None
r = two_sum([4, 1, 9, 6], 10)
assert r in [(0, 3), (1, 2)], f"two_sum([4, 1, 9, 6], 10) gave {r!r}"
big = list(range(200000))
assert two_sum(big, 399997) == (199998, 199999), "two_sum should be fast: use a dict, not two loops."
assert first_duplicate(["a", "b", "c", "b", "a"]) == "b" and first_duplicate([1, 2, 3]) is None
''',
r'''
def two_sum(nums, target):
    seen = {}
    for j, x in enumerate(nums):
        need = target - x
        if need in seen:
            return (seen[need], j)
        seen[x] = j
    return None

def first_duplicate(items):
    seen = set()
    for x in items:
        if x in seen:
            return x
        seen.add(x)
    return None

print(two_sum([2, 7, 11, 15], 9), first_duplicate(["a", "b", "c", "b", "a"]))
'''),

L("w6l5", "Stacks", 3,
"A **stack** is last-in, first-out, like a pile of plates. A Python list is a perfect stack: `append` to push, `pop()` to take the top, `stack[-1]` to peek.\n\nStacks power undo buttons, the browser back button, and checking that brackets match in code.",
r'''
history = []
for page in ["home", "news", "sport"]:
    history.append(page)
print("on:", history[-1])
history.pop()
print("back to:", history[-1])
''',
dict(code=r'''
s = []
s.append(1); s.append(2); s.append(3)
s.pop()
s.append(4)
print(s, s[-1])
''', options=["[1, 2, 4] 4", "[1, 2, 3, 4] 4", "[2, 3, 4] 4", "[1, 2, 4] 1"], answer=0, why="pop removes the LAST item (3), then 4 goes on top."),
"Write `is_balanced(text)`: True if every `( [ {` is closed by the matching `) ] }` in the right order. Ignore all other characters.",
r'''
def is_balanced(text):
    ...

print(is_balanced("print([1, 2] + {3: (4)})"), is_balanced("(]"), is_balanced("(("))
''',
["`pairs = {\")\": \"(\", \"]\": \"[\", \"}\": \"{\"}`", "Openers: push. Closers: the stack must be non-empty AND its top must be the matching opener; then pop.", "At the end the stack must be empty."],
"\"((\" fails because something is left on the stack at the end.",
r'''
cases = {"": True, "()": True, "([]{})": True, "print([1, 2] + {3: (4)})": True, "(]": False, "((": False, "())": False, ")(": False, "{[}]": False, "a(b)c": True}
for t, want in cases.items():
    assert is_balanced(t) is want, f"is_balanced({t!r}) should be {want}, got {is_balanced(t)!r}"
''',
r'''
def is_balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
    return len(stack) == 0

print(is_balanced("print([1, 2] + {3: (4)})"), is_balanced("(]"), is_balanced("(("))
'''),

L("w6l6", "BOSS: count the blobs (connected regions)", 5,
"Final foundation boss, and your bridge to medical imaging.\n\nA segmentation mask is a grid of 0s and 1s. A **blob** (connected region) is a group of 1s touching up, down, left or right. Counting blobs is how software counts tumours, cells or lung nodules in a scan.\n\nThe method (**flood fill**): scan every cell. When you find an unvisited 1, that's a new blob: use a stack to visit all of its connected 1s and mark them visited.",
r'''
mask = [[1, 1, 0],
        [0, 1, 0],
        [0, 0, 1]]
r, c = 1, 1
for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
    nr, nc = r + dr, c + dc
    if 0 <= nr < 3 and 0 <= nc < 3:
        print("neighbour", (nr, nc), "=", mask[nr][nc])
''',
dict(code=r'''
mask = [[1, 0, 1],
        [1, 0, 0],
        [0, 1, 1]]
print(sum(sum(row) for row in mask))
''', options=["5", "3", "9", "6"], answer=0, why="It adds every value: 2 + 1 + 2 = 5 pixels that are 1 (but there are 3 blobs)."),
"Write `count_blobs(mask)` (number of 4-connected regions of 1s) and `blob_sizes(mask)` (a list of each blob's pixel count, largest first).",
r'''
def blob_sizes(mask):
    ...

def count_blobs(mask):
    ...

mask = [[1, 1, 0, 0],
        [0, 1, 0, 1],
        [0, 0, 0, 1],
        [1, 0, 0, 0]]
print(count_blobs(mask), blob_sizes(mask))
''',
["Make `seen = set()` and `sizes = []`.", "For each cell that is 1 and not in seen: `stack = [(r, c)]`, add to seen, size = 0.", "While the stack has items: pop, size += 1, push each in-bounds neighbour that is 1 and not seen (add it to seen).", "Append size; at the end return sorted(sizes, reverse=True). count_blobs = len(blob_sizes(mask))."],
"Mark a cell as seen when you PUSH it, not when you pop it, or you'll count cells twice.",
r'''
m = [[1, 1, 0, 0], [0, 1, 0, 1], [0, 0, 0, 1], [1, 0, 0, 0]]
assert count_blobs(m) == 3, f"count_blobs should be 3, got {count_blobs(m)!r}"
assert blob_sizes(m) == [3, 2, 1], f"blob_sizes should be [3, 2, 1], got {blob_sizes(m)!r}"
assert count_blobs([[1, 0], [0, 1]]) == 2, "Diagonal pixels are NOT connected (only up/down/left/right)."
assert count_blobs([[0, 0], [0, 0]]) == 0 and blob_sizes([[1, 1], [1, 1]]) == [4]
ring = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
assert blob_sizes(ring) == [8], "A ring is one blob of 8."
big = [[1] * 120 for _ in range(120)]
assert blob_sizes(big) == [14400], "Use a stack (not recursion) so big masks work."
''',
r'''
def blob_sizes(mask):
    rows, cols = len(mask), len(mask[0])
    seen = set()
    sizes = []
    for r in range(rows):
        for c in range(cols):
            if mask[r][c] == 1 and (r, c) not in seen:
                stack = [(r, c)]
                seen.add((r, c))
                size = 0
                while stack:
                    cr, cc = stack.pop()
                    size += 1
                    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                        nr, nc = cr + dr, cc + dc
                        if 0 <= nr < rows and 0 <= nc < cols and mask[nr][nc] == 1 and (nr, nc) not in seen:
                            seen.add((nr, nc))
                            stack.append((nr, nc))
                sizes.append(size)
    return sorted(sizes, reverse=True)

def count_blobs(mask):
    return len(blob_sizes(mask))

mask = [[1, 1, 0, 0],
        [0, 1, 0, 1],
        [0, 0, 0, 1],
        [1, 0, 0, 0]]
print(count_blobs(mask), blob_sizes(mask))
''', boss=True),
]))
