# Air and Space Dictionary

A technical reference covering **1,544 unique entries** across five domains of aerospace science. Built with LaTeX using a two-column dictionary layout with category-colored terms and an auto-generated index.

## Contents

| # | Chapter | Entries | Lines |
|---|---------|---------|-------|
| 1 | Aerodynamics | 419 | 837 |
| 2 | Aerospace | 264 | 527 |
| 3 | Rocket and Missile | 294 | 587 |
| 4 | Drones | 299 | 599 |
| 5 | Space Science | 268 | 535 |

## Quick Start

### Prerequisites

- TeX Live 2023+ or MiKTeX
- Python 3.6+ (for deduplication script)

### Build the PDF

```bash
pdflatex space_dict.tex
makeindex space_dict
pdflatex space_dict.tex
pdflatex space_dict.tex
```

### Single Pass (Quick Preview)

```bash
pdflatex -interaction=nonstopmode space_dict.tex
```

## Project Structure

```
SpaceDict/
├── space_dict.tex                        # Master document
├── space_dict.pdf                        # Compiled output (245 pages)
├── chapters/
│   ├── chapter1_aerodynamics.tex         # 412 entries
│   ├── chapter2_aerospace.tex            # 261 entries
│   ├── chapter3_rocket_missile.tex       # 286 entries
│   ├── chapter4_drones.tex               # 301 entries
│   └── chapter5_spacescience.tex         # 261 entries
├── dedupe.py                             # Legacy deduplication helper
└── validate_dictionary.py                # Source validation and normalization
```

## Adding Entries

Each entry uses the `\dictentry` command:

```latex
\dictentry{Term}{Definition text}{category}
```

### Color Categories

| Category | Code | Color | Domain |
|----------|------|-------|--------|
| `catAD` | Blue | RGB(0, 90, 150) | Aerodynamics |
| `catAE` | Light Blue | RGB(50, 120, 200) | Aerospace |
| `catRM` | Red | RGB(180, 30, 30) | Rocket & Missile |
| `catD` | Teal | RGB(20, 140, 130) | Drones |
| `catSS` | Purple | RGB(120, 40, 160) | Space Science |

## Validation

Run the validator before building. It checks entry syntax and duplicate terms; the normalization options sort chapters and apply the project’s duplicate policy.

```bash
python3 validate_dictionary.py
python3 validate_dictionary.py --fix-duplicates --fix-order
```

## Requirements

| Package | Purpose |
|---------|---------|
| `glossaries` | Auto-generated index |
| `multicol` | Two-column layout |
| `fancyhdr` | Page headers |
| `hyperref` | Clickable cross-references |
| `xcolor` | Entry color coding |
| `microtype` | Typography refinement |
| `geometry` | Page margins |

## License

This is a personal reference work. For reuse, contact the author.
