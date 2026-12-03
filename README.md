# bibtex-verifier

A lightweight, zero-dependency Python script that verifies DOIs in a BibTeX (`.bib`) file against the [Crossref API](https://api.crossref.org/). It checks that each DOI is live and flags potential title mismatches or hallucinated references before manuscript submission.

## Features

- **Zero external dependencies:** Uses only the Python standard library (`re`, `json`, `urllib`).
- **Live DOI resolution:** Queries Crossref to confirm every DOI resolves to an active record.
- **Title mismatch detection:** Compares the BibTeX `title` field against the official Crossref title to catch mismatched or hallucinated DOIs.
- **Clean CLI output:** Clearly marks valid entries (`[OK]`), broken/unresolvable DOIs (`[FAIL]`), and title discrepancies.

## Requirements

- Python 3.7+
- An active internet connection

## Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/bibtex-verifier.git
   cd bibtex-verifier
   ```

2. Place your BibTeX file named `reference.bib` in the repository directory (or update the filename in the script).

3. Run the verifier:
   ```bash
   python verify_bib.py
   ```

## Example Output

```text
[OK]   Keshta2023             | 10.1016/j.phycom.2023.102048
[OK]   Manzoor2021            | 10.1016/j.jnca.2020.102917
[OK]   SomeMismatchedKey      | 10.1145/1234567.1234568
       BIB: Expected Paper Title in BibTeX
       CR : Actual Paper Title Returned by Crossref
[FAIL] BrokenKey2025          | 10.1109/INVALID.2025.0000000 | HTTP Error 404: Not Found
```

## Notes & Limitations

- Entries without a `doi` field are skipped automatically.
- Title matching compares the first 25 characters (case-insensitive) of the BibTeX title against the Crossref title. Entries containing LaTeX braces (`{...}`) or special accents near the beginning of the title may trigger a false-positive mismatch warning—review those manually.
- Only DOIs registered with Crossref are supported; DOIs registered exclusively with other agencies (e.g., DataCite) may return a `404` from the Crossref API.

## License

MIT