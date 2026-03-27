# Problem 2: Strassen Matrix Multiplication

## Overview
This folder contains an implementation of Strassen's matrix multiplication algorithm.

- `strassen.py`: Strassen algorithm with matrix padding, plus file I/O
- `test_generator.py`: Generates test input files and their expected outputs using standard matrix multiply
- `tests/`: input files for each case
- `outputs/`: expected output files for each case

## Requirements
- Python 3

## Generating tests
```bash
cd /workspaces/Hw05/problem\ 2
python test_generator.py
```
This creates `tests/input1.txt` etc and `outputs/output1.txt` etc.

## Running Strassen multiplication
```bash
python strassen.py <input_file> <output_file>
```
Example:
```bash
python strassen.py tests/input1.txt results/output1.txt
```

## Input format
- First line: `n` (matrix dimension)
- Next `n` lines: matrix A rows
- Next `n` lines: matrix B rows

## Output format
- `n` lines with `n` space-separated integers each

## Verification (all tests)
```bash
python test_generator.py
for f in tests/input*.txt; do
  i=$(basename "$f" .txt | sed 's/input//')
  python strassen.py "$f" /tmp/output.txt
  diff -q /tmp/output.txt outputs/output${i}.txt || echo "mismatch $i"
done
```

## Notes
- `strassen.py` pads matrices to the next power of 2 for recursive Strassen calls; result is trimmed back to `n`.
- `test_generator.py` currently includes proven cases (1x1, 2x2, 3x3, 4x4, 5x5, identity, zero, random).