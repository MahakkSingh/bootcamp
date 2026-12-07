import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def main() -> None:
    """Load practice hours data, print summary statistics, and save plots."""
    df = pd.read_csv("practice-hours-assessment-score.csv", skipinitialspace=True)

    print("df.head():")
    print(df.head())
    print("\ndf['Practice_Hours'].shape:")
    print(df["Practice_Hours"].shape)
    print("\ndf.corr():")
    print(df.corr())

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(
        df["Practice_Hours"],
        df["Assessment_Score"],
        color="tab:blue",
        edgecolors="black",
        alpha=0.85,
    )
    ax.set_title("Practice Hours vs Assessment Score")
    ax.set_xlabel("Practice_Hours")
    ax.set_ylabel("Assessment_Score")
    ax.grid(True, linestyle="--", alpha=0.5)
    fig.tight_layout()
    fig.savefig("scatter_practice_vs_score.png", dpi=150)
    plt.close(fig)

    pair_grid = sns.pairplot(df)
    pair_grid.savefig("pairplot_practice_score.png", dpi=150)
    plt.close("all")


if __name__ == "__main__":
    main()
