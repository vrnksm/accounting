import datetime

from application.salary import calculate_salary
from application.db.people import get_employees

if __name__ == '__main__':
    today = datetime.date.today()
    print(f"Дата запуска программы: {today}")
    print("-" * 40)

    get_employees()
    calculate_salary()