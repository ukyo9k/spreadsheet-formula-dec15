"""Emit the spreadsheet-formula entry text to /output/entry.txt.

The entry itself is a single Google Sheets formula plus a worked
example and an error checklist. Keeping it as one constant here makes
the deliverable easy to audit: what is written to disk is exactly the
text below, with no templating or transformation in between.
"""

import os

# The complete entry, reproduced verbatim. Length is validated at
# runtime so an accidental edit that pushes it over the limit fails
# loudly instead of producing an invalid submission file.
ENTRY_TEXT = '''Google Sheets: messy column -> sorted unique list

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
- TRIM textifies numbers/dates: text lists only, not amounts to sum.'''

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text):
    """Raise ValueError unless the entry is usable and within bounds.

    Beyond the raw length check, reject text that is empty or made
    only of whitespace: such a file would satisfy a naive character
    count while carrying no actual entry, so failing early with a
    clear message is better than writing a blank deliverable.
    """
    if not text or not text.strip():
        raise ValueError("entry text must not be empty or whitespace-only")
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {count}"
        )
    return count


def write_entry(text):
    """Write the entry as UTF-8, creating /output if needed.

    The output directory is only ever created, never removed, so
    anything else already present there is left untouched.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    count = validate(ENTRY_TEXT)
    write_entry(ENTRY_TEXT)
    print(f"wrote {count} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
