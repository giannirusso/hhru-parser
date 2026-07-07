import argparse
from hhru_parser.api import fetch_vacancies
from hhru_parser.database import create_table, save_vacancies
from tqdm import tqdm


def main():

    parser = argparse.ArgumentParser(
        description = "HH.ru vacancy parser"
    )

    parser.add_argument(
        "--query",
        required = True,
        help = "Search query"
    )

    parser.add_argument(     
        "--pages",
        type = int, 
        default = 1,
        help = "Number of pages to parse",
    )

    args = parser.parse_args()
    vacancies = fetch_vacancies(args.query)

    all_vacancies = []

    for page in tqdm(range(args.pages), desc = "Parsing pages"):
        vacancies = fetch_vacancies(args.query, page = page)
        all_vacancies.extend(vacancies)

    create_table()
    save_vacancies(all_vacancies)

    for vacancy in all_vacancies:
        print(
            vacancy.name,
            "-",
            vacancy.company
        )

    print(f"\nTotal vacancies: {len(all_vacancies)}")

if __name__ == "__main__":
    main()