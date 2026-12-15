# Python Finance Practice

Python scripts for startup financial modeling, built around BillBuddy,
a **fictional** SaaS startup. I wrote them while learning Python as a
finance student, and each one checks its results against an Excel model.

> All data is made up. This is a learning project, not financial advice.

## What's inside

| Script | What it practises | Needs |
|---|---|---|
| `billbuddy_month1.py` | Variables and arithmetic | Nothing |
| `billbuddy_model.py` | Reads inputs from the Excel model, runs 24 months and 3 scenarios, checks the results | The workbook |
| `numbers_practice.py` | Number types, rounding, formatting | Nothing |
| `growth.py` | Percentage change, compound growth | Nothing |
| `lists_practice.py` | Lists and loops | Nothing |
| `bb_growth_loop.py` | Functions and month-by-month growth | Nothing |
| `customer_schedule.py` | Dictionaries, CSV export | Nothing |
| `pandas_intro.py` | DataFrames, filtering, grouping | CSV from `customer_schedule.py` |
| `clean_data.py` | Cleaning a messy spreadsheet export | `messy_revenue.csv` |
| `grouping_merging.py` | Concat, groupby, merge, rolling totals | Nothing |
| `scenario_comparison.py` | Comparison table exported to a formatted Excel file | The workbook |
| `run_all.py` | Runs every script and reports pass or fail | All of the above |

## The fictional company

BillBuddy sells invoicing software for $40 a month. It starts with 60
customers and $150,000 of cash, and is modelled over 24 months in three
scenarios.

| | Base | Upside | Downside |
|---|---|---|---|
| New customers per month | 15 | 25 | 10 |
| Monthly churn | 4% | 3% | 6% |
| Price per month | $40 | $45 | $35 |
| 24-month revenue | $171,125 | $316,491 | $94,759 |
| Closing cash, month 24 | $31,456 | $160,292 | -$35,486 |
| Runs out of cash | never | never | month 19 |

## How to run

1. Install Python 3.10 or newer.
2. Install the packages: `python -m pip install -r requirements.txt`
3. Run any script, for example: `python growth.py`
4. Or run everything: `python run_all.py`

Keep all the files in one folder, because the scripts read each other's
output files by name.

## What I learned

This taught me how to link the theoretical data (Excel) into code and hopefully later into automation.

## Next steps

- Pull company financials from the SEC EDGAR API
- Build a small Streamlit app for a DCF valuation
- Add tests for each function

## About

Built in December 2026 as part of my journey into startup financial
modeling. I'm a finance student in Nairobi. https://www.linkedin.com/in/malovakeith1/
