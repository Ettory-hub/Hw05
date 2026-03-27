import os
import random


def save_list(path, values):
    with open(path, "w") as file:
        file.write(" ".join(str(x) for x in values))


def make_case(test_num, values, test_folder, output_folder):
    input_name = os.path.join(test_folder, f"input{test_num}.txt")
    output_name = os.path.join(output_folder, f"output{test_num}.txt")

    save_list(input_name, values)
    save_list(output_name, sorted(values))


def main():
    test_folder = "tests"
    output_folder = "outputs"

    os.makedirs(test_folder, exist_ok=True)
    os.makedirs(output_folder, exist_ok=True)

    cases = [
        [4, 2, 5, 1, 3],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [9, 9, 9, 9, 9],
        [7],
        [],
        [-5, -1, -9, 2, 6],
        [10, -3, 0, 8, -1, 4],
        [3, 1, 3, 2, 3, 0],
        [100, 25, 75, 50, 0, -10, 200]
    ]

    for i, case in enumerate(cases, start=1):
        make_case(i, case, test_folder, output_folder)

    sizes = [20, 50, 100, 250, 500]
    test_number = 11

    for size in sizes:
        values = [random.randint(-1000, 1000) for _ in range(size)]
        make_case(test_number, values, test_folder, output_folder)
        test_number += 1

    print("Done creating test files.")


if __name__ == "__main__":
    main()