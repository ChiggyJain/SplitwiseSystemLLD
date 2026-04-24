# Splitwise System (LLD - Python)

A minimal, interview-focused **Low Level Design (LLD)** implementation of a Splitwise-like expense sharing system.

This project is intentionally kept simple to match typical LLD interview discussions:
- Create groups and add members
- Add expenses with multiple split types
- Track per-user balance sheets
- Simplify debts to reduce number of transactions

## Problem Scope

Given a group of users:
1. Any user can pay for an expense.
2. Expense amount is split among participants.
3. System tracks who owes whom.
4. System can simplify debts (net settlement).

## Supported Features

- Group creation and member management
- Expense recording
- Split strategies:
  - `EQUAL`
  - `PERCENTAGE`
- Balance sheet tracking:
  - Total paid
  - Total expense share
  - User-to-user outstanding balances
- Debt simplification using creditor/debtor matching (heap-based)

## Design Highlights (Interview Talking Points)

- **Strategy Pattern** for split logic (`EqualSplitStrategy`, `PercentageSplitStrategy`)
- **Factory Pattern** to choose split strategy (`SplitStrategyFactory`)
- **Repository Abstraction** (`GroupRepository`) with in-memory implementation (`InMemoryGroupRepository`)
- **Service Layer** separation:
  - `GroupService` (orchestration/use-cases)
  - `ExpenseService` (expense creation + split application)
  - `BalanceSheetService` (balance updates)
  - `DebtSimplificationService` (net settlement)
- **Domain Models**: `User`, `Group`, `Expenses`, `Split`, `BalanceSheet`

## Project Structure

```text
SplitwiseSystemLLD/
├── main.py
├── enums/
│   └── SplitType.py
├── factory/
│   └── SplitStrategyFactory.py
├── model/
│   ├── BalanceSheet.py
│   ├── Expenses.py
│   ├── Group.py
│   ├── Split.py
│   └── User.py
├── repository/
│   ├── GroupRepository.py
│   └── InMemoryGroupRepository.py
├── service/
│   ├── BalanceSheetService.py
│   ├── DebtSimplificationService.py
│   ├── ExpensesService.py
│   └── GroupService.py
└── strategy/
    ├── EqualSplitStrategy.py
    ├── PercentageSplitStrategy.py
    └── SplitStrategy.py
```

## How to Run

From project root:

```bash
python3 main.py
```

## Sample Output

Current demo (`main.py`) prints:

```text
UserName: Shubh, TotalPaid: 100.0, TotalExpenses: 50.0, YouOweTotal: 0, YouGetTotal: 50.0
← get 50.00 Tom
UserName: Bob, TotalPaid: 100.0, TotalExpenses: 100.0, YouOweTotal: 0, YouGetTotal: 0
UserName: Tom, TotalPaid: 0, TotalExpenses: 50.0, YouOweTotal: 50.0, YouGetTotal: 0
→ owe 50.00 Shubh
```

## End-to-End Flow

1. `GroupService.addExpenses(...)` is called.
2. `ExpenseService` uses `SplitStrategyFactory` to select strategy.
3. Strategy returns per-user `Split` entries.
4. Expense is stored in `Group`.
5. `BalanceSheetService.updateBalance(...)` updates totals and pairwise balances.
6. `DebtSimplificationService.simplifyDebts(...)` nets balances and minimizes transactions.

