import matplotlib.pyplot as plt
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

    plt.xticks(rotation = 45)
    plt.title("Top companies by vacansies")
    plt.tight_layout()
    plt.savefig(
        "plots/top_companies.png"
    )
    plt.close()