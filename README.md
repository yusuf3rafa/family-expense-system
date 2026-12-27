# Family Expense System

A Python console application that helps a family track income and expenses, including what each member spends. Built by a team of four.

## Features

- Save family information and member names
- Add income and expenses, from the keyboard or a file
- Assign each expense to a family member, or to `Family` for shared costs
- Show expenses per person for any month
- Loan calculator
- Filter expenses by category or item
- Budget limit warning
- Balance, monthly summary and month comparison
- Saving tips
- Export a report to `report.txt`

## How to Run

```
python main.py
```

No external libraries are needed.

## Menu

| Option | Action |
|---|---|
| 1 | Private information |
| 2 | Add income |
| 3 | Add expense |
| 4 | Loan calculator |
| 5 | Show filtered expenses |
| 6 | Budget limit warning |
| 7 | Balance |
| 8 | Compare two months |
| 9 | Monthly summary |
| 10 | Saving tips |
| 11 | Export report |
| 12 | Expenses per person |
| 0 | Exit |

## Input File

Options 1–4 can read their values from `inputs.txt` (sample data only). Each line starts with a label:

| Label | Values |
|---|---|
| `info` | family name, number of members, secret PIN |
| `members` | one name per member |
| `income` | amount, month |
| `loan` | amount, yearly interest rate (%), years |
| `expense` | person, month, then 46 item amounts |

Example:

```
info,Ahmed Family,4,1234
members,Ahmed,Sara,Omar,Mona
income,40000,7
loan,50000,12,3
```

Expense lines can be repeated, one per person. The person must be a listed member or `Family`.

The 46 amounts follow this order:

1. **Education:** School, Private lessons, Training, University, Courses
2. **Luxuries:** Games, Toys
3. **Food:** Food, Junk food, Healthy food
4. **Transportation:** Transportation
5. **Car:** Car expenses, Fuel
6. **Supplements:** Whey protein, Creatine, Protein bars
7. **Health and personal:** Medicine, Insurance, Doctor fees, Self care, Clothes, Emergency, Kids care
8. **Hangouts:** Picnic, Hangouts
9. **House:** House expenses, Devices, Fix, Electronics
10. **Bills:** Electricity, Water, Gas, Internet, Mobile
11. **House (more):** Rent, Cleaning supplies, Furniture
12. **Financial:** Installments, Savings groups, Charity
13. **Occasions:** Gifts, Eid and Ramadan, Travel
14. **Other:** Subscriptions, Pets, Other

## Quick Test

1. Choose `1`, then file, and enter `inputs.txt`.
2. Repeat for options `2`, `3` and `4`.
3. Choose `12` and enter month `7`.

## Files Created by the Program

`info.txt`, `members.txt`, `data.txt`, `output.txt` and `report.txt`.
