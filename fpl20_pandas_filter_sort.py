import pandas as pd


def parse_number(token: str):
    return int(token) if token.isdigit() else float(token)


def main() -> None:
    n = int(input().strip())
    records = []
    for _ in range(n):
        name, marks_str, attendance_str = input().strip().split()
        records.append(
            {
                "name": name,
                "marks": parse_number(marks_str),
                "attendance": parse_number(attendance_str),
            }
        )

    df = pd.DataFrame(records, columns=["name", "marks", "attendance"])
    eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)].sort_values(
        by=["marks", "name"], ascending=[False, True]
    )

    if eligible.empty:
        print("No Eligible Students")
    else:
        print("Eligible Students:")
        print(eligible.to_string(index=False))
        print(f"Total Eligible Count: {len(eligible)}")


if __name__ == "__main__":
    main()
