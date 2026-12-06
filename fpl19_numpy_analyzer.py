import numpy as np


def main() -> None:
    n = int(input().strip())
    values = list(map(int, input().strip().split()))
    if len(values) != n:
        raise ValueError(f"Expected {n} integers, got {len(values)}.")

    arr = np.array(values, dtype=int)

    max_val = int(arr.max())
    min_val = int(arr.min())
    mean_val = float(arr.mean())
    odd_slice = arr[1::2]
    plus_five = arr + 5

    print(f"Array: {arr.tolist()}")
    print(f"Maximum: {max_val}")
    print(f"Minimum: {min_val}")
    print(f"Mean: {mean_val:.2f}")
    print(f"Elements at indices 1, 3, 5, ...: {odd_slice.tolist()}")
    print(f"Array + 5 (vectorized): {plus_five.tolist()}")


if __name__ == "__main__":
    main()
