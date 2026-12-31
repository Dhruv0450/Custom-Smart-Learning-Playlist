# Smart Learning Playlist

A menu-driven command-line Python program that works like a lesson playlist. It is built around a custom iterator class, which shows how Python's iterator protocol (`__iter__` and `__next__`) works behind the scenes.

---

## Features

- Display all available lessons in a numbered list
- Start the playlist from the first lesson
- Play the next lesson one at a time
- Show how many lessons are remaining
- Reset the playlist to the beginning
- Show a completion message when all lessons are finished

---

## Concepts Practiced

- **Iterator protocol:** implementing `__iter__()` and `__next__()` in a custom class
- Raising `StopIteration` to signal the end of the sequence
- Using the built-in `next()` function on a custom object
- Handling `StopIteration` with `try` / `except`
- Keeping internal state in an object (`self.index`)
- Instance methods that read and change state (`reset()`, `remaining_lessons()`)
- `enumerate()` with a custom start value
- `if __name__ == "__main__":` entry point
- `while True` menu loop with `break`

---

## How It Works

The `LearningPlaylist` class stores a list of lessons and an index that tracks the current position.

| Method | Purpose |
|--------|---------|
| `__iter__()` | Resets the index and returns the playlist itself as the iterator |
| `__next__()` | Returns the next lesson, or raises `StopIteration` when none are left |
| `reset()` | Moves the playlist back to the first lesson |
| `remaining_lessons()` | Returns the number of lessons that have not been played yet |

---

## Lessons in the Playlist

1. Python Basics
2. Variables and Data Types
3. Conditional Statements
4. Loops
5. Functions
6. Lists and Tuples
7. Dictionaries and Sets
8. File Handling
9. Object-Oriented Programming
10. Python Comprehensions

---

## Menu Options

| Choice | Action |
|--------|--------|
| 1 | Display all lessons |
| 2 | Start learning (resets, then plays the first lesson) |
| 3 | Play next lesson |
| 4 | Show remaining lessons |
| 5 | Reset playlist |
| 6 | Exit |

---

## How to Run

1. Make sure Python 3 is installed:
   ```bash
   python --version
   ```
2. Clone this repository or download the file.
3. Run the program:
   ```bash
   python learning_playlist.py
   ```
   *(Replace the filename with whatever you saved the script as.)*

No external libraries are required.

---

## Sample Output

**Display all lessons**

```
--- AVAILABLE LESSONS ---
1. Python Basics
2. Variables and Data Types
3. Conditional Statements
4. Loops
5. Functions
6. Lists and Tuples
7. Dictionaries and Sets
8. File Handling
9. Object-Oriented Programming
10. Python Comprehensions
```

**Starting and playing lessons**

```
Enter your choice: 2

Playlist started!
Now learning: Python Basics

Enter your choice: 3

Now learning: Variables and Data Types
```

**Remaining lessons**

```
Enter your choice: 4

Remaining lessons: 8
```

**Finishing the playlist**

```
Enter your choice: 3

You have completed all lessons!
```

**Reset**

```
Enter your choice: 5

Playlist reset successfully.
```

---

## Notes

- Choosing "Play next lesson" before starting begins from the first lesson, because the index starts at 0
- "Remaining lessons" counts lessons that have not been played yet, so it does not include the one currently playing
- Calling `iter()` on the playlist, for example in a `for` loop, restarts it from the first lesson

---

## Possible Improvements

- Add a "previous lesson" option
- Let the user mark lessons as completed and track progress as a percentage
- Allow adding and removing lessons
- Save progress to a file so it continues the next time the program runs
- Rewrite the playlist as a generator function and compare the two approaches
- Add estimated time for each lesson

---

## Tech

- **Language:** Python 3
- **Paradigm:** Object-oriented programming
- **Type:** Command-line application

---

## Author

**Dhruv Mahajan**
- GitHub: [Dhruv0450](https://github.com/Dhruv0450)
- LinkedIn: [Dhruv Mahajan](https://www.linkedin.com/in/dhruv-mahajan-0a15213a0/)

---

If you found this useful, consider giving the repo a star.
