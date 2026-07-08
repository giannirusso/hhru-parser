from collections import Counter
from hhru_parser.models import Vacancy
from collections import defaultdict

def print_title_stats(vacancies: list[Vacancy]):
    groups = defaultdict(int)
    for vacancy in vacancies:
        first_word = vacancy.name.split()[0]
        groups[first_word] += 1
    
    print("\nVacansies by title")

    for title, count in groups.items():
        print(f"{title}: {count}")


def print_company_stats(vacancies: list[Vacancy], top_n: int = 10):
    companies = [vacancy.company for vacancy in vacancies if vacancy.company]

    counter = Counter(companies)

    print("\nTop companies:")

    for company, count in counter.most_common(top_n):
        print(f"{company}: {count}")