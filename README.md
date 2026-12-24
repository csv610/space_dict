# Air and Space Dictionary

A technical reference covering **1,543 unique entries** across five domains of aerospace science and engineering. Built with LaTeX, the dictionary uses a two-column layout, color-coded terms, and an automatically generated index.

Repository: [github.com/csv610/space_dict](https://github.com/csv610/space_dict)

## Contents

| # | Chapter | Entries | Source Lines |
|---|---------|--------:|-------------:|
| 1 | Aerodynamics | 418 | 835 |
| 2 | Aerospace | 264 | 527 |
| 3 | Rocket and Missile | 294 | 587 |
| 4 | Drones | 299 | 599 |
| 5 | Space Science | 268 | 535 |
| | **Total** | **1,543** | **3,083** |

The compiled reference is generated locally as `space_dict.pdf` and is not stored in version control.

## Features

- Over 1,500 cross-checked definitions across core aerospace disciplines
- Alphabetically organized chapters with automatic indexing
- Distinct color coding for each domain
- Source validation for entry syntax, alphabetical ordering, and duplicate terms
- Reproducible LaTeX build from source
- Lightweight Python tooling with no third-party dependencies

## Quick Start

### Clone the Repository

```bash
git clone git@github.com:csv610/space_dict.git
cd space_dict
```

### Prerequisites

- TeX Live 2023+ or MiKTeX
- Python 3.7+ (optional, for validation scripts)

Required LaTeX packages: `inputenc`, `fontenc`, `lmodern`, `microtype`, `geometry`, `multicol`, `fancyhdr`, `xcolor`, `imakeidx`, and `hyperref`.

### Build the PDF

Using `latexmk`:

```bash
latexmk -pdf space_dict.tex
```

Or with manual passes:

```bash
pdflatex space_dict.tex
makeindex space_dict
pdflatex space_dict.tex
pdflatex space_dict.tex
```

### Quick Preview

```bash
pdflatex -interaction=nonstopmode space_dict.tex
```

## Project Structure

```text
space_dict/
├── space_dict.tex                    # Master LaTeX document
├── chapters/
│   ├── chapter1_aerodynamics.tex     # 418 entries
│   ├── chapter2_aerospace.tex        # 264 entries
│   ├── chapter3_rocket_missile.tex   # 294 entries
│   ├── chapter4_drones.tex           # 299 entries
│   └── chapter5_spacescience.tex     # 268 entries
├── images/
│   └── aircraft-forces.png           # Supporting illustration
├── validate_dictionary.py            # Source validation and normalization
├── dedupe.py                         # Legacy deduplication helper
├── README.md
└── .gitignore
```

## Adding or Editing Entries

Entries are authored with the `\dictentry` command:

```latex
\dictentry{Term}{Definition text}{category}
```

For example:

```latex
\dictentry{Dynamic Pressure}{The kinetic energy per unit volume of a fluid flow...}{catAD}
```

Entries should be kept in alphabetical order within each chapter. Definitions may use `\par` to separate a concise definition from additional explanatory detail.

### Color Categories

| Category | Code | Color | Domain |
|----------|------|-------|--------|
| Aerodynamics | `catAD` | Dark Blue — RGB(0, 90, 150) | Aerodynamics |
| Aerospace | `catAE` | Light Blue — RGB(50, 120, 200) | Aerospace |
| Rocket and Missile | `catRM` | Red — RGB(180, 30, 30) | Rocket and Missile |
| Drones | `catD` | Teal — RGB(20, 140, 130) | Drones |
| Space Science | `catSS` | Purple — RGB(120, 40, 160) | Space Science |

## Validation and Normalization

Run the validator before committing changes:

```bash
python3 validate_dictionary.py
```

The validator checks:

- Entry syntax for every `\dictentry` line
- Alphabetical ordering within each chapter
- Duplicate terms across all chapters

It prints totals for entries, unique terms, and duplicates, and exits non-zero if any problem is found.

Optional normalization commands:

```bash
# Sort entries alphabetically in each chapter
python3 validate_dictionary.py --fix-order

# Sort and remove/rename the project’s known duplicate entries
python3 validate_dictionary.py --fix-duplicates --fix-order
```

> **Note:** `dedupe.py` is a legacy helper kept for reference and contains a hardcoded local path. Use `validate_dictionary.py` for routine maintenance.

## Build Artifacts

The `.gitignore` excludes generated LaTeX auxiliary files (`.aux`, `.log`, `.out`, `.toc`, `.idx`, `.ind`, and related files) as well as PDF build outputs. Only source files are tracked.

## Author

Chaman Singh Verma

## License

This is a personal reference work. For reuse or redistribution, contact the author.
