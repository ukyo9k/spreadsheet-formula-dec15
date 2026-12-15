# Spreadsheet Formula That Saves an Hour

![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)
![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/ukyo9k/spreadsheet-formula-dec15/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/ukyo9k/spreadsheet-formula-dec15/reward.svg)

Bounty: https://make.fun/c/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684

## Entry

```text
Google Sheets: messy column -> sorted unique list

Paste in C2:
=LET(x,ARRAYFORMULA(TRIM(A2:A1000)),SORT(UNIQUE(FILTER(x,x<>""))))

Example (· = space): A2 "··budi@mail.com·", A3 "ana@mail.com", A4 "   ", A5 "budi@mail.com", A6 " citra@mail.com", A7 "ana@mail.com "
-> C2:C4: ana@mail.com / budi@mail.com / citra@mail.com

When to use: you paste names/emails/SKUs from chat/forms and hand-delete blanks, stray spaces and repeats, then sort. This does all four at once, updating as A changes.

Error checklist:
- #REF!: spill blocked; clear cells below C2. #N/A: no non-blank rows in A2:A1000.
- UNIQUE is case-sensitive: "Ana"/"ana" both survive (wrap TRIM in LOWER(...) if unwanted); text "123" vs number 123 stay separate.
- TRIM collapses inner double spaces ("A  B"->"A B"): skip codes where spacing counts.
- Rows past 1000 are missed; a footer inside the range gets listed. Resize to fit.
- TRIM textifies numbers/dates: text lists only, not amounts to sum.```

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates the entry is 1-1000 characters and writes it as UTF-8 to `/output/entry.txt`.
