# 🐍 Learn Python — Free Starter Pack

Want to learn Python but every tutorial makes you feel dumb? Start here.

This free pack gives you a one-page cheat sheet of the stuff that trips up every beginner, plus **3 real, runnable mini-projects** you can play with right now. No signup, no email — just clone it and go.

It's the free "lite" version of the full **Learn Python Without the Jargon** bundle. ⭐ If it helps, star the repo so you can find it again.

## What's in here (free)

- **A one-page cheat sheet** (scroll down) — variables, loops, lists, dictionaries, functions, files, and the error types decoded. Plain English, no fluff.
- **3 runnable projects** you can actually run today:
  - `tip_calculator.py`
  - `number_guessing_game.py`
  - `rock_paper_scissors.py`

That's enough to get moving and feel how Python actually works. It is **not** the whole course — for that, see below.

## Quick start

You'll need Python installed (grab it free at [python.org](https://python.org)). Then, in your terminal:

```
python3 number_guessing_game.py
```

Now change a number. Break it on purpose. Fix it. That's how this stuff actually clicks — way more than just reading.

## What's in the full bundle (paid)

The free pack gets you started. The bundle takes you all the way from zero to actually good:

- **3 complete guides** — Beginner → Intermediate → Advanced (50+ pages)
- **All 10 beginner projects solved and explained line by line** — not just the 3 you got here
- Every example in plain English, nothing skipped, no "just trust me"
- Comes as **PDF, Markdown, and plain text** — read it anywhere, print it, or remix it

**Tiers:** `$10` text + markdown · `$20` polished PDF · `$25` everything. All at **[itslavaboyyyy.gumroad.com](https://itslavaboyyyy.gumroad.com)**.

## Who this is for

- Total beginners who've never written a line of code
- People who tried other tutorials and bounced off the jargon
- Anyone who learns better from real examples than from theory

(If you can already write loops and functions, skip ahead — you want the Intermediate guide in the bundle, not this.)

---

# The Cheat Sheet

Everything you keep forgetting when you're starting out, on one page.

## Print / output

```python
print("Hello, world!")        # show text
name = "Sam"
print(f"Hi {name}")           # f-string: drop variables into text with {}
```

## Variables & types

```python
text   = "hello"     # str   — text, always in quotes
number = 42          # int   — whole number
price  = 9.99        # float — decimal
done   = True        # bool  — True / False
nothing = None       # None  — "no value yet"
```

## Math

```python
2 + 3     # 5     add
10 - 4    # 6     subtract
6 * 7     # 42    multiply
20 / 4    # 5.0   divide (always a float)
20 // 4   # 5     divide, drop decimal
17 % 5    # 2     remainder ("modulo") — great for "is it even?"  n % 2 == 0
2 ** 8    # 256   power
```

## Making decisions

```python
if score >= 90:
    grade = "A"
elif score >= 80:      # "else if" — as many as you want
    grade = "B"
else:
    grade = "F"

# compare with ==  (one = assigns, two == compares — classic beginner bug)
# combine with: and / or / not
```

## Loops

```python
for i in range(5):         # 0,1,2,3,4
    print(i)

for fruit in ["a", "b"]:   # loop a list
    print(fruit)

while count < 5:           # loop until condition is False
    count = count + 1

break      # exit the loop now
continue   # skip to next time around
```

## Lists

```python
colors = ["red", "green", "blue"]
colors[0]            # "red"  (counting starts at 0)
colors[-1]           # "blue" (negative = from the end)
colors.append("pink")  # add to end
colors.remove("red")   # remove by value
len(colors)            # how many
"red" in colors        # True / False
```

## Dictionaries (labels → values)

```python
person = {"name": "Sam", "age": 35}
person["name"]          # "Sam"
person["city"] = "NYC"  # add / update
for key, value in person.items():
    print(key, value)
```

## Functions (reusable recipes)

```python
def add(a, b):
    return a + b

add(3, 4)   # 7
```

## Files

```python
with open("notes.txt", "w") as f:   # "w" write, "a" append, "r" read
    f.write("hello\n")

with open("notes.txt", "r") as f:
    print(f.read())
```

## When it breaks (read the error — it's helping you)

| Error | Means |
|---|---|
| `SyntaxError` | You typed something Python can't parse |
| `NameError` | Used a variable that doesn't exist (often a typo) |
| `TypeError` | Wrong type — e.g. `"age " + 5` (use `str(5)`) |
| `IndexError` | List position doesn't exist |
| `KeyError` | Dictionary key doesn't exist |

---

⭐ **Found this useful?** Star the repo so others find it too — and when you're ready for the whole thing (all 10 projects solved + 3 full guides), grab the bundle at **[itslavaboyyyy.gumroad.com](https://itslavaboyyyy.gumroad.com)**.
