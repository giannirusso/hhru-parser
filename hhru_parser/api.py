# Communication with hh.ru API

import requests
from bs4 import BeautifulSoup
from hhru_parser.models import Vacancy

base_url = "https://hh.ru/search/vacancy"    

def fetch_vacancies(query: str, page: int = 0) -> list[Vacancy]:
    params = {
        "text": query,
        "area": 1,
        "items_on_page": 20,
        "page": page,
    }

    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    try:
        response = requests.get(
            base_url, 
            params = params,
            headers = headers,
            timeout = 10
            )
    
        print(response.url)
        print(response.status_code)

        response.raise_for_status()      #return error code    
    except requests.RequestException as error:
        print(f"Request error: {error}")
        return[]      

    soup = BeautifulSoup(response.text, "html.parser")

    vacancies = []

    for item in soup.select("[data-qa='vacancy-serp__vacancy']"):
        title = item.select_one("[data-qa='serp-item__title']")
        company = item.select_one("[data-qa='vacancy-serp__vacancy-employer-text']")
        salary = item.select_one("[data-qa='Vacancy-serp__vacancy-compensation']")

        vacancies.append(
            Vacancy(
                name = title.get_text(strip=True) if title else None,
                company = company.get_text(strip=True) if company else None,
                url = title["href"] if title and title.has_attr("href") else None,
                salary = salary.get_text(strip=True) if salary else None,
            )
        )


    return vacancies
