
# NCT Accounting Recommendation Engine

A local Python application that recommends NCT
accounting codes from French invoice designations.

## Technologies

- Python 3.11
- Sentence Transformers
- Multilingual MPNet
- NumPy
- RapidFuzz
- SQLite

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Import NCT reference

```bash
python -m src.main import
```

## Search accounting accounts

```bash
python -m src.main search
```

## Features

- French designation processing
- Semantic embeddings
- Fuzzy matching
- Account recommendation ranking
- Local SQLite storage

## Future improvements

- Accounting context analysis
- Purchase and sales classification
- Accountant validation
- Learning from validated examples
- Recommendation explanations
