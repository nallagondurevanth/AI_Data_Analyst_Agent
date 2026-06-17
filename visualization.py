
import matplotlib.pyplot as plt
import pandas as pd


def create_chart(columns, results):

    # Convert SQL output to DataFrame
    df = pd.DataFrame(
        results,
        columns=columns
    )

    # Check if visualization is possible
    if len(df.columns) < 2:
        print("Not enough data for visualization")
        return

    x = df.columns[0]
    y = df.columns[1]

    plt.figure(figsize=(8,5))

    plt.bar(df[x], df[y])

    plt.xlabel(x)
    plt.ylabel(y)
    plt.title(f"{y} by {x}")

    plt.tight_layout()

    plt.savefig("sales_chart.png")

    plt.close()

    print("Chart saved as sales_chart.png")