from dataclasses import dataclass

@dataclass
class Vacancy:
    name: str
    company: str
    url: str
    salary: str | None = None
