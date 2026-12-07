# Data Structures and Algorithms

This repository contains my practice work while learning data structures and
algorithms with Python, Java, and C++.

## Repository contents

### Python

- `Day_5/` - maximum stock profit, longest run of ones, and array rotation.
- `Day_6/` - removing duplicates from a sorted array and the Two Sum problem.
- `Day_7/` - squaring a sorted array with the two-pointer technique.
- `Day_8/` - subsequence checking and finding common values in sorted arrays.
- `lecture_4/` - Python arrays and user input.
- `lecture_5/` - array traversal, updates, reversing, moving zeroes, and
  partitioning even and odd values.
- `Longest_substring/` and `Old_Practice/` - longest substring without
  repeated characters and shortest subarray with a target sum.
- `Python_pattern/` - an installable package with 20 reusable star, number,
  binary, and alphabet pattern functions, plus a command-line program.
- `Sliding_windows/` - fixed-size and variable-size sliding-window problems.
- `swiping/` - swapping two values.

### Java

- `lecture_1/` - a basic Hello World program.
- `lecture_2/` - examples of conditions, comparisons, and switch statements
  (currently kept as commented practice).
- `lecture_3/` - `for`, `while`, and `do-while` loop examples.

### C++

- `CPP/Pattern/` - star and number patterns, with a selection-sort exercise.
- `lecture_6/` - arrays, functions, and passing strings by reference.
- `lab task/` - programs for creating email addresses, using a calculator,
  linear search, and bubble sort.
- `Stack/` - a fixed-size stack with push, pop, and display operations.
- `cpp extra/` - linked-list traversal, `std::stack`, sorting with the
  standard library, and another calculator example.

Compiled `.exe` and `.class` files may be present in some folders as local
build output; the `.cpp`, `.java`, and `.py` files are the source exercises.

## Topics practiced

- Arrays and array traversal
- Two-pointer techniques
- Searching and sorting
- Array rotation, reversal, and duplicate removal
- Subsequence and common-element problems
- Fixed-size and variable-size sliding windows
- Stacks and linked lists
- Conditions, loops, functions, and references
- Console input and output
- Star, number, binary, and alphabet pattern printing

## Running the programs

The command examples below use Windows PowerShell and run from the repository
root unless stated otherwise.

### Run Python exercises

```powershell
python Day_6\TwoSum.py
python Longest_substring\code.py
python Sliding_windows\code.py
```

Use the relevant `.py` file path to run another Python exercise. Some programs
request input from the terminal.

### Python pattern package

The `Python_pattern` folder is organized as a small Python package. Its 20
reusable pattern functions are in `pattern_package\patterns.py` and exported
from `pattern_package`; the interactive program in
`pattern_package\cli.py` prints pattern 7.

From the repository root, install the package in editable mode:

```powershell
python -m pip install -e .\Python_pattern
```

After installation, run the interactive program from the repository root:

```powershell
python -m pattern_package.cli
```

The program asks how many patterns to print and the size of each pattern.
Import any of the package's pattern functions into another Python file:

```python
from pattern_package import pattern_7, pattern_20

pattern_7(5)
pattern_20(5)
```

Using `python -m pattern_package.cli` is recommended on Windows because the
installed `pattern-cli` command may not be available if Python's Scripts
folder is not included in `PATH`.

### Run Java programs

Compile and run a Java file from the repository root:

```powershell
javac lecture_1\Helloworld.java
java -cp lecture_1 Helloworld
```

### Run C++ programs

From Windows PowerShell, compile a source file with `g++`, then run the
generated executable:

```powershell
g++ "lab task\task_1.cpp" -o "lab task\task_1.exe"
& ".\lab task\task_1.exe"
```

The exact executable command may vary by operating system and compiler.

## Note

These are learning exercises, so some files contain commented-out examples or
experiments. The repository will continue to grow as I practice more data
structures and algorithms.
