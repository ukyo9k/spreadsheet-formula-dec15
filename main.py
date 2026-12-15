"""Write the spreadsheet-formula entry to /output/entry.txt."""

import os

ENTRY = 'Google Sheets: messy column -> sorted unique list\n\nPaste in C2:\n=LET(x,ARRAYFORMULA(TRIM(A2:A1000)),SORT(UNIQUE(FILTER(x,x<>""))))\n\nExample (· = space): A2 "··budi@mail.com·", A3 "ana@mail.com", A4 "   ", A5 "budi@mail.com", A6 " citra@mail.com", A7 "ana@mail.com "\n-> C2:C4: ana@mail.com / budi@mail.com / citra@mail.com\n\nWhen to use: you paste names/emails/SKUs from chat/forms and hand-delete blanks, stray spaces and repeats, then sort. This does all four at once, updating as A changes.\n\nError checklist:\n- #REF!: spill blocked; clear cells below C2. #N/A: no non-blank rows in A2:A1000.\n- UNIQUE is case-sensitive: "Ana"/"ana" both survive (wrap TRIM in LOWER(...) if unwanted); text "123" vs number 123 stay separate.\n- TRIM collapses inner double spaces ("A  B"->"A B"): skip codes where spacing counts.\n- Rows past 1000 are missed; a footer inside the range gets listed. Resize to fit.\n- TRIM textifies numbers/dates: text lists only, not amounts to sum.'


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry must be 1-1000 chars, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
