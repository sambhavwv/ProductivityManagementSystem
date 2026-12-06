import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_FILE = Path("data/tasks.csv")
CHART_DIR = Path("reports/charts")

CHART_DIR.mkdir(parents=True, exist_ok=True)


def load_data():
    """Load the productivity dataset."""
    return pd.read_csv(DATA_FILE)


def show_productivity_summary(df):
    """Display overall productivity statistics."""
    total = len(df)
    completed = (df["Status"] == "Completed").sum()
    pending = (df["Status"] == "Pending").sum()
    in_progress = (df["Status"] == "In Progress").sum()

    completion_rate = (completed / total) * 100 if total else 0

    print("\n===== PRODUCTIVITY SUMMARY =====")
    print("Total Tasks:", total)
    print("Completed Tasks:", completed)
    print("Pending Tasks:", pending)
    print("In Progress Tasks:", in_progress)
    print(f"Completion Rate: {completion_rate:.2f}%")
    print(f"Total Hours Spent: {df['Hours_Spent'].sum():.2f}")


def analyze_categories(df):
    print("\n===== CATEGORY ANALYSIS =====")

    result = df.groupby("Category").agg(
        Total_Tasks=("Task_ID", "count"),
        Average_Hours=("Hours_Spent", "mean")
    )

    print(result.round(2))
    return result


def analyze_priorities(df):
    print("\n===== PRIORITY ANALYSIS =====")

    result = df.groupby("Priority").agg(
        Total_Tasks=("Task_ID", "count"),
        Average_Hours=("Hours_Spent", "mean")
    )

    print(result.round(2))
    return result


def generate_charts(df):
    """Generate and save productivity charts."""

    # Task status chart
    df["Status"].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%",
        figsize=(7, 7)
    )
    plt.title("Task Status Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "task_status.png")
    plt.close()

    # Category chart
    df["Category"].value_counts().plot(
        kind="bar",
        figsize=(8, 5)
    )
    plt.title("Tasks by Category")
    plt.xlabel("Category")
    plt.ylabel("Number of Tasks")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "category_analysis.png")
    plt.close()

    # Priority chart
    df["Priority"].value_counts().plot(
        kind="bar",
        figsize=(8, 5)
    )
    plt.title("Tasks by Priority")
    plt.xlabel("Priority")
    plt.ylabel("Number of Tasks")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "priority_analysis.png")
    plt.close()

    # Average hours chart
    df.groupby("Category")["Hours_Spent"].mean().plot(
        kind="bar",
        figsize=(8, 5)
    )
    plt.title("Average Hours Spent by Category")
    plt.xlabel("Category")
    plt.ylabel("Average Hours")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "average_hours.png")
    plt.close()

    print("\nFour charts saved in:", CHART_DIR)


if __name__ == "__main__":
    dataset = load_data()

    show_productivity_summary(dataset)
    analyze_categories(dataset)
    analyze_priorities(dataset)
    generate_charts(dataset)
