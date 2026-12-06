import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def main() -> None:
    n = int(input().strip())
    records = []
    for _ in range(n):
        label, sales_str = input().strip().split()
        records.append({"label": label, "sales": float(sales_str)})

    df = pd.DataFrame(records, columns=["label", "sales"])

    total_sales = float(df["sales"].sum())
    top_idx = df["sales"].idxmax()  # idxmax returns the first index on ties
    top_label = df.loc[top_idx, "label"]
    top_value = float(df.loc[top_idx, "sales"])

    print(f"Total Sales: {total_sales:.2f}")
    print(f"Highest Sales Label: {top_label} ({top_value:.2f})")

    # 1. Matplotlib line chart preserving input order
    plt.figure(figsize=(8, 4.5))
    plt.plot(df["label"], df["sales"], marker="o", linewidth=2, color="#0f4c81")
    plt.title("Sales Trend by Category")
    plt.xlabel("Category / Period")
    plt.ylabel("Sales Value")
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig("sales_line.png", dpi=150)
    plt.close()

    # 2. Seaborn bar chart preserving input order
    plt.figure(figsize=(8, 4.5))
    sns.barplot(
        data=df,
        x="label",
        y="sales",
        order=df["label"].tolist(),
        color="#2b7bba",
    )
    plt.title("Sales Comparison by Category")
    plt.xlabel("Category / Period")
    plt.ylabel("Sales Value")
    plt.tight_layout()
    plt.savefig("sales_bar.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    main()
