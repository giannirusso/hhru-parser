import matplotlib.pyplot as plt
import re
from collections import Counter 
from hhru_parser.models import Vacancy

def plot_top_companies(vacancies: [Vacancy]):
    companies = [
        vacancy.company
        for vacancy in vacancies
        if vacancy.company
    ]

    counter = Counter(companies)
    top = counter.most_common(10)

    names = [
        item[0]
        for item in top
    ]

    counts = [
        item[1]
        for item in top
    ]

    plt.figure(figsize=(10,5))

    plt.bar(
        names,
        counts
    )

    plt.xticks(rotation = 90)
    plt.title("Top companies by vacansies")
    plt.tight_layout()
    plt.savefig(
        "plots/top_companies.png"
    )
    plt.close()

def extract_salary_number(salary: str | None) -> int | None:
    if not salary:
        return None
    
    numbers = re.findall(r"\d[\d\s]*", salary)

    if not numbers:
        return None
    
    values = [
        int(number.replace(" ", ""))
        for number in numbers
    ]

    return max(values)

def plot_top_salaries(vacancies: list[Vacancy]):
    salary_data = []

    for vacancy in vacancies:
        salary_value = extract_salary_number(vacancy.salary)

        if salary_value:
            salary_data.append(
                vacancy.name, salary_value
            )
    
    salary_data = sorted(
        salary_data,
        key = lambda item: item[1],
        reverse = True
    )[:10]

    if not salary_data:
        print("No salary data found for plot")

    names = [item[0] for item in salary_data]
    salaries = [item[1] for item in salary_data]

    plt.figure(figsize = (10,5))
    plt.bar (names, salaries)
    plt.xticks(rotation = 45)
    plt.title("Top salaries by vacancy")
    plt.tight_layout()
    plt.savefig("plots/top_salaries.png")
    plt.close