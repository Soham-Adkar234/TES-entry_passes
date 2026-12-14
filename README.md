# TES Entry Pass Generator

Reads a registrations CSV and makes an entry pass (PNG) for each person.
Each pass shows the name, event, year, branch and a QR code containing a unique ticket ID.

## Requirements
pip install qrcode pillow

## Run
python make_passes.py

Passes are saved in the `passes/` folder as `<TICKET_ID>.png`.
On success it prints the number of people and the number of unique IDs, which should match.

## How it handles messy data
- Blank rows and rows with a missing name, email, year or branch are skipped.
- Emails are trimmed and lowercased, so "ONE@x.test " and "one@x.test" count as the same person. Only the first row is kept.
- Rows with an invalid email (no "@" or no domain dot) are skipped.
- Rows with a year that is not a number from 1 to 5 are skipped. The limit is 5 because IMT and IMG are 5-year branches.
- Names are trimmed and title-cased. Long names shrink to fit the pass.
- Branches are not restricted, so every branch in the data gets a pass.

## Ticket IDs
Ticket ID = "TES-" + the first 10 characters of SHA-256(email + event name), in uppercase.
- It is the same every time the script runs.
- It is unique per person, and the script stops with an error if two IDs ever clash.

## Validate a scanned ID (bonus)
python validate.py TES-XXXXXXXXXX

Or run `python validate.py` with no argument, then type or scan IDs one by one.
It rebuilds the valid IDs from the CSV and prints VALID with the person's name, year and branch, or INVALID.

## Files
- make_passes.py: loads and cleans the CSV, makes the IDs and generates the passes
- validate.py: checks whether an ID belongs to a registered person
- registrations.csv: input data
- TES-*.png: sample generated entry passes
- passes/: folder created automatically when running the script to store all generated passes

## AI use

- **Tools used:** Perplexity, Gemini
- **Mistakes AI did:**
  1. At first the loader only checked `name` and `email`, so rows missing `year` or `branch` could still get through with blanks on the pass. I changed it to require all four fields before making a pass.
  2. It also didn't check email or year values properly, letting stuff like `notanemail` or year `9` slip in. I added checks for a basic email format and years `1` to `5`, and tested with two bad rows in the CSV to make sure they got skipped and the count stayed at 26.
  3. Since ticket IDs only use the first 10 hex chars of the hash, two entries could theoretically clash and overwrite a pass file. I added a `ValueError` check before adding to `ids` so it catches duplicates instead.
  3. Since ticket IDs only use the first 10 hex chars of the hash, two entries could theoretically clash and overwrite a pass file. I added a `ValueError` check before adding to `ids` so it catches duplicates instead.
