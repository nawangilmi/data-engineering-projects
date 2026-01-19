import csv
import argparse


def read_data(file_path, limit=None):
    rows = []

    with open(file_path,encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if limit is not None and len(rows) == limit:
                break
            rows.append(row)

    return rows


def total_sales(rows, column):
    total = 0.0

    for row in rows:
        value = row[column]
        sales = float(value) if value else 0.0
        total += sales

    return total


def main():
    parser = argparse.ArgumentParser(description="Video Game Sales Analyzer")
    parser.add_argument(
        "--limit",
        type=int,
        help="Limit number of rows to process"
    )

    parser.add_argument(
        "--column",
        choices=["EU_Sales", "NA_Sales", "JP_Sales", "Global_Sales"],
        required=True,
        help="Sales Column to Aggregate ('EU_Sales','NA_Sales','Global_Sales')"
    )
    args = parser.parse_args()

    rows = read_data(
        'data/week-1/video games sales.csv',
        limit=args.limit
    )

    if not rows:
        print("No data to process.")
    else:
        print("Rows processed:", len(rows))
        print(f"Total {args.column} Sales:", total_sales(rows,args.column))


if __name__ == "__main__":
    main()
