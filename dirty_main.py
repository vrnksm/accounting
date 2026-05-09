import datetime

from application import *


if __name__ == '__main__':
    today = datetime.date.today()
    print(f"Дата запуска (dirty_main): {today}")
    print("-" * 40)

    get_employees()
    calculate_salary()