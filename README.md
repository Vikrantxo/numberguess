# Number Guess (Python)

A simple command-line number guessing game written in Python. The program picks a random secret number between 1 and 100, and you try to guess it. After each guess, you'll be told if your guess is too high, too low, or correct.

## Requirements
- Python 3.7+

## How to Run
From this directory, run:

```bash
python NumberGuess.py
```

If your system uses `python3` for Python 3, run:

```bash
python3 NumberGuess.py
```

## How to Play
- Enter a number between 1 and 100 when prompted.
- You'll get feedback:
  - "Too High!" if your guess is higher than the secret number
  - "Too low!" if your guess is lower than the secret number
  - "Number found" when you guess correctly

## Example
```
Guess the number(1-100): 50
Too low!
Guess the number(1-100): 75
Too High!
Guess the number(1-100): 63
Number found
```

## File Structure
- `NumberGuess.py`: Game source code
- `README.md`: This documentation
