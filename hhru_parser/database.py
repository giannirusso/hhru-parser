import sqlite3 
from hhru_parser.models import Vacancy

db_name = "vacancies.db"

def create_table():
    with sqlite3.connect(db_name) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS vacancies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                company TEXT, 
                url TEXT
            )
            """
        )
def save_vacancies(vacancies: list[Vacancy]):

    with sqlite3.connect(db_name) as conn:
        
        cursor = conn.cursor()

        for vacancy in vacancies:

            cursor.execute(
                """
                INSERT INTO vacancies
                (name, company, url)
                VALUES (?, ?, ?)
                """,
                (
                    vacancy.name,
                    vacancy.company,
                    vacancy.url,
                )
            )
