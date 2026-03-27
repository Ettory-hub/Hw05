# Problem 1: Sorting Algorithms

## Overview
This folder contains implementations for:
- mergesort
- quicksort
- quicksort_variant (novel pivot selection method)

The functions are in sorting.py. Test case generation is in test_generator.py.

## Files
- sorting.py: merge sort, quicksort, quicksort variant, input/output helpers, CLI.
- test_generator.py: generates tests/inputN.txt and outputs/outputN.txt using Python built-in sorted().
- tests/: input test files.
- outputs/`: expected output test files.

## Setup
1. Make sure Python 3 is installed.
2. Change into this directory:
   ```bash
   cd /workspaces/Hw05/problem1
   ```

## Generate test files
Run:
```bash
python test_generator.py
```
This creates tests/input1.. and  outputs/output1...

## Running sorting
Use:
```bash
python sorting.py <algorithm> <input_file> <output_file>
```
Algorithms:
- mergesort
- quicksort
- quicksort_variant

Example:
```bash
python sorting.py mergesort tests/input1.txt results/output1.txt
```

## Verify all tests
```bash
for f in tests/input*.txt; do
  n=$(basename "$f" input.txt | sed 's/input//')
  python sorting.py mergesort "$f" /tmp/out.txt
  diff -q /tmp/out.txt outputs/output$ n.txt || echo "mismatch $n"
  # Repeat for quicksort and quicksort_variant if needed
done
```

## Notes
- test_generator.py uses 15 built-in test cases plus random sizes 20, 50, 100, 250, 500.
- quicksort_variant currently uses median-of-five pivot selection.
