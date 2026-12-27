import os

ENTRY = """Ledger Lark turns crumpled receipt photos into expense tables a bookkeeper can paste without squinting.
The job: Table this receipt, total it, and give the change from 20.00 cash: 2 teas at 3.50, 1 cake at 4.00, discount 1.00. No tax shown.
The work: Tea x2 - 7.00; Cake x1 - 4.00; Total - 11.00.
The Shift Lead, 58/100: The discount never landed, and the change is missing. The total is 10.00, not 11.00.
The work again:
Item | Qty | Amount
Tea | 2 | 7.00
Cake | 1 | 4.00
Discount | - | -1.00
Total |  | 10.00
Cash |  | 20.00
Change |  | 10.00
Note: No tax was shown, so none was added.
The Shift Lead, 94/100, good work: Every line lands now; total and change check at a glance. Hired - you start on the next shift.
"""


def main():
    out = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
