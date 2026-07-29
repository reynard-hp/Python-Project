# Build a Budget App - freeCodeCamp Python Project

**Implements a budget tracking system using Python classes.**

## Overview

The Budget App is a Python application that demonstrates the use of Python Classes by implementing a budget management system. The project features a `Category` class for managing financial transactions and a function to generate a spending chart across multiple budget categories.

## Features

### Category Management

- Create budget categories with a unique name.
- Maintain a transaction ledger for each category.

### Transactions

- Deposit funds with an optional description.
- Withdraw funds after validating available balance.
- Transfer funds between categories while automatically recording both transactions.
- Check available funds before processing withdrawals and transfers.

### Balance Tracking

- Calculate the current balance based on all recorded transactions.
- Display the transaction history in a formatted ledger.

### Spending Chart

- Generate a vertical bar chart showing the percentage of spending by category.

## Output Format

Printing a `Category` object displays:

- A title centered within a 30-character line surrounded by `*`.
- Each transaction with:
  - Description left-aligned (up to 23 characters).
  - Amount right-aligned with two decimal places.
- A final line showing the total balance.

### Example Output

```
*************Food*************
initial deposit        1000.00
groceries               -10.15
restaurant and more foo -15.89
Transfer to Clothing    -50.00
Total: 923.96
```

```
Percentage spent by category
100|
 90|
 80|
 70|
 60| o
 50| o
 40| o
 30| o
 20| o  o
 10| o  o  o
  0| o  o  o
    ----------
     F  C  A
     o  l  u
     o  o  t
     d  t  o
        h
        i
        n
        g
```
