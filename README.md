# MARIE Interpreter

A Python interpreter for MARIE assembly programs (`.mas` files), using signed 16-bit arithmetic and 4096 words of memory.

## Requirements

Python 3 (checked with 3.12). No extra packages are needed.

## Running a program

Run these commands from the project folder. On some systems the command is `python` instead of `python3`.

```bash
python3 main.py <filename> [--input N [N ...]] [--trace]
```

Example:

```bash
python3 main.py test1.mas --input 6 7
```

This prints `13`.

## Command-line options

| Option | Description |
|---|---|
| `filename` | Required. The `.mas` program to run. |
| `--input N [N ...]` | Integers from -32768 to 32767, separated by spaces. Each `Input` instruction takes the next one. |
| `--trace` | Also prints each executed instruction: its address (hex), its text and the value of AC afterwards. |
| `-h`, `--help` | Shows the usage summary. |

Program output goes to standard output. Errors and the trace go to standard error.

```bash
python3 main.py test1.mas --input 6 7 --trace
```

The trace is printed after the program finishes, so it is not shown if the program stops with a run-time error.

## Errors

Errors are reported as `Error (line N): message`, and the exit code is 1. Line 0 means the error is not tied to a source line (for example, a missing file). A run is stopped after 100,000 steps.

## Running the test cases

### Unit tests

These cover the ALU, CPU and loader:

```bash
python3 -m unittest -v
```

### Sample programs

Run each program with the inputs below and compare what it prints with the matching `testN_output.txt`. The inputs are also noted on the first line of each `.mas` file.

| Test | Command | Checks |
|---|---|---|
| 1 | `python3 main.py test1.mas --input 6 7` | Adding two inputs |
| 2 | `python3 main.py test2.mas --input 6 7` | Multiplying by repeated addition |
| 3 | `python3 main.py test3.mas --input 4 9` | Larger of two inputs |
| 4 | `python3 main.py test4.mas` | 16-bit arithmetic rules |
| 5 | `python3 main.py test5.mas` | Division by zero |
| 6 | `python3 main.py test6.mas --input 3` | Countdown loop |
| 7 | `python3 main.py test7.mas` | Logic instructions and hex data |
| 8 | `python3 main.py test8.mas --input 10` | Sum from 1 to n |
| 9 | `python3 main.py test9.mas --input 8` | Factorial with overflow |
| 10 | `python3 main.py test10.mas --input -12` | Absolute value, then executing data |
| 11 | `python3 main.py test11.mas` | Division overflow |
| 12 | `python3 main.py test12.mas --input 0` | Loop that runs zero times (no output) |
| 13 | `python3 main.py test13.mas` | Mixed-case instructions |
| 14 | `python3 main.py test14.mas` | Undefined label |
| 15 | `python3 main.py test15.mas` | Unknown instruction |

Tests 5, 10, 14 and 15 are expected to end with an error.

To run all of them at once (Linux, macOS or Git Bash):

```bash
for i in $(seq 1 15); do
  input=$(head -n 1 test$i.mas | tr -d '\r' | sed 's/.*Input: *//')
  [ "$input" = none ] && input=""
  if python3 main.py test$i.mas ${input:+--input $input} 2>&1 | diff -w - test${i}_output.txt > /dev/null
  then echo "test$i PASS"
  else echo "test$i FAIL"
  fi
done
```