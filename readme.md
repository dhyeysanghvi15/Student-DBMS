# Student record manager

A Python command-line application for adding, displaying, searching and deleting student records. This academic project uses Python’s built-in `csv` module to show how file handling and menu-driven control flow work together.

## Run locally

Use Python 3 and a disposable working copy. The creation routines open their CSV files in write mode, which replaces existing rows. Use fictitious records only.

```bash
git clone https://github.com/dhyeysanghvi15/Student-DBMS.git
cd Student-DBMS
```

```bash
python3 "comp project 12.py"
```

Run from the repository root so the relative file paths resolve correctly. Start with the display menu, then search for a record and compare the result with its CSV row. Enter `0` at the main menu to exit.

## How the data is organized

| File | Contents |
| --- | --- |
| `studentgeneralinformation.csv` | Student names, grades, divisions and identifiers |
| `studentsubjectinformation.csv` | Subject selections |
| `studentmarkinformation.csv` | Marks |
| `studentparentinformation.csv` | Parent information |

[Read the Python implementation](comp%20project%2012.py) · [Project report](comp%20project%2012%20final.pdf)

## Design limits

CSV keeps the records easy to inspect. The application relies on the operator to maintain consistency across files. A multi-user version would need access controls, transactional writes and input validation.
