# Family Expense System

A menu-driven Python console application that helps a family record income and expenses and keep an eye on its budget.

## Features

- Save private family information
- Add income and expenses by month
- Loan calculator (simple interest) with monthly payment
- Show expenses filtered by category or item
- Budget limit warning (at 80% of the limit and above the limit)
- Current balance
- Compare the expenses of two months
- Monthly summary of income, expenses and savings
- Saving tips based on the highest spending category
- Export a report to a text file

## Expense categories

Education, Luxuries, Food, Transportation, Car, Supplements, Health and personal, Hangouts and House.

## Requirements

Python 3. No external libraries are needed.

## How to run

```bash
python main.py
```

Then choose an option from the menu. Enter `0` to exit.

## Input from a file

Options 1 to 4 accept values from the keyboard or from a text file. Each line starts with a label, followed by comma-separated values:

```text
info,FamilyName,4,1234
income,Salary,15000,1
loan,50000,12,3
```

An `expense` line contains the month followed by one value for each of the 29 expense items, in the order they appear in the program. Use `0` to skip an item.

## Output files

| File | Content |
|---|---|
| `info.txt` | Family information |
| `data.txt` | Income and expense records |
| `output.txt` | Loan calculation results |
| `report.txt` | Exported report |

## Current limitations

- Records are written to `data.txt` but are not loaded again when the program restarts.
- The family PIN is stored as plain text.

## Team

- Yusuf Ahmed Arafa
- Anas Mohamed Qamar
- Adham Amir Fathi
- Mustafa Wael Alabd
