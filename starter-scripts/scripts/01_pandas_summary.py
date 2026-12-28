"""Volunteer Hours & Fundraiser Aggregator.

Aggregates volunteer event logs by member to compute total hours,
total funds raised, and event counts. Currently uses sample data so it
runs immediately; swap in pd.read_csv(...) for real CSV exports.
"""

import pandas as pd


def summarize_logs(df: pd.DataFrame) -> pd.DataFrame:
    """Group volunteer logs by member and return sorted summary metrics."""
    summary = df.groupby("member", as_index=False).agg(
        total_hours=("hours", "sum"),
        total_raised=("raised", "sum"),
        events_count=("event", "count"),
    )
    return summary.sort_values(by="total_hours", ascending=False)


def main() -> None:
    sample_rows = [
        {"member": "Alex", "event": "Food Drive", "hours": 4.5, "raised": 150},
        {"member": "Sam", "event": "Fundraiser", "hours": 3.0, "raised": 420},
        {"member": "Alex", "event": "Setup Crew", "hours": 2.5, "raised": 0},
    ]
    df = pd.DataFrame(sample_rows)
    summary = summarize_logs(df)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()

    