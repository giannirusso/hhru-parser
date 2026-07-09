# HH.ru Vacancy Parser

CLI parser for hh.ru vacancies.

## Features

- Search vacancies by query
- Parse several pages
- Save vacancies to SQLite
- Show statistics by company and title
- Generate matplotlib plot
- Uses argparse, requests, BeautifulSoup, tqdm, dataclass, Counter, defaultdict

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage
```bash
python3 -m hhru_parser.cli --query "machine learning" --pages 3
```

## Output
- Console list of vacancies
- vacancies.db
- plots/top_companies.png