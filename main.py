"""Santa's Backup Reindeer — make.fun one-line naming entry.

Gate: 1-160 characters in /output/entry.txt. The judge wants a name
that is clearly Santa's second-string reindeer, witty, original, and
economical — not the first dim-nose pun that comes to mind.

Lowbeam borrows the car headlight setting: instantly the lesser
setting next to Rudolph's high beam. The AA batteries explain why
he is only the backup without the line explaining itself.
"""

import os

LINE = (
    "Meet Lowbeam, Santa's backup reindeer — "
    "his nose runs on two AA batteries and pure optimism."
)


def main():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        target = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
