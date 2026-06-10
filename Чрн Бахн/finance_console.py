import json
import os
from datetime import datetime

DATA_FILE = "finance.json"

INCOME_CATEGORIES = {
    "1": "Зарплата",
    "2": "Фриланс",
    "3": "Подарок",
    "4": "Кэшбэк",
    "5": "Другое"
}

EXPENSE_CATEGORIES = {
    "1": "Еда",
    "2": "Транспорт",
    "3": "Развлечения",
    "4": "Коммуналка",
    "5": "Одежда",
    "6": "Здоровье",
    "7": "Другое"
}

def load_data():
    if not os.path.exists(DATA_FILE):
        return {"transactions": [], "balance": 0}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def clear_all_data(data):
    print("\n--- ОЧИСТКА ВСЕХ ДАННЫХ ---")
    print("ВНИМАНИЕ! Это удалит ВСЕ доходы, расходы и обнулит баланс!")
    
    confirm = input("Точно хочешь стереть всё? (да/нет): ")
    if confirm.lower() != "да":
        print("Очистка отменена")
        return
    
    confirm2 = input("Ещё раз спрошу: ВСЕ ЗАПИСИ БУДУТ УДАЛЕНЫ. Уверен? (да/нет): ")
    if confirm2.lower() != "да":
        print("Очистка отменена")
        return
    
    data["transactions"] = []
    data["balance"] = 0
    save_data(data)
    print("ВСЕ ЗАПИСИ УДАЛЕНЫ. Баланс обнулен.")

def add_income(data):
    print("\n--- ДОХОД (0 - выход) ---")
    amount_input = input("Сумма: ")
    if amount_input == "0":
        print("Отмена добавления дохода")
        return
    
    try:
        amount = float(amount_input)
    except ValueError:
        print("Некорректная сумма. Операция отменена")
        return
    
    print("\nВыбери категорию (0 - выход):")
    for key, value in INCOME_CATEGORIES.items():
        print(f"  {key}. {value}")
    
    while True:
        choice = input("Твой выбор (цифра): ")
        if choice == "0":
            print("Отмена добавления дохода")
            return
        if choice in INCOME_CATEGORIES:
            category = INCOME_CATEGORIES[choice]
            break
        else:
            print(f"Некорректный выбор. Введи цифру от 1 до {len(INCOME_CATEGORIES)} или 0 для выхода")
    
    note = input("Примечание (можно пропустить, 0 - отмена): ")
    if note == "0":
        print("Отмена добавления дохода")
        return
    
    transaction = {
        "type": "income",
        "amount": amount,
        "category": category,
        "note": note,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    data["transactions"].append(transaction)
    data["balance"] += amount
    save_data(data)
    print(f"Доход {amount} руб ({category}) добавлен. Баланс: {data['balance']} руб")

def add_expense(data):
    print("\n--- РАСХОД (0 - выход) ---")
    amount_input = input("Сумма: ")
    if amount_input == "0":
        print("Отмена добавления расхода")
        return
    
    try:
        amount = float(amount_input)
    except ValueError:
        print("Некорректная сумма. Операция отменена")
        return
    
    print("\nВыбери категорию (0 - выход):")
    for key, value in EXPENSE_CATEGORIES.items():
        print(f"  {key}. {value}")
    
    while True:
        choice = input("Твой выбор (цифра): ")
        if choice == "0":
            print("Отмена добавления расхода")
            return
        if choice in EXPENSE_CATEGORIES:
            category = EXPENSE_CATEGORIES[choice]
            break
        else:
            print(f"Некорректный выбор. Введи цифру от 1 до {len(EXPENSE_CATEGORIES)} или 0 для выхода")
    
    note = input("Примечание (можно пропустить, 0 - отмена): ")
    if note == "0":
        print("Отмена добавления расхода")
        return
    
    transaction = {
        "type": "expense",
        "amount": amount,
        "category": category,
        "note": note,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    data["transactions"].append(transaction)
    data["balance"] -= amount
    save_data(data)
    print(f"Расход {amount} руб ({category}) записан. Баланс: {data['balance']} руб")

def show_report(data):
    print("\n--- ОТЧЕТ ---")
    print(f"ТЕКУЩИЙ БАЛАНС: {data['balance']} руб\n")
    
    if not data["transactions"]:
        print("Пока нет ни одной операции")
        return
    
    print("Последние 10 операций:")
    print("-" * 60)
    for t in data["transactions"][-10:]:
        type_symbol = "+" if t["type"] == "income" else "-"
        print(f"{type_symbol} {t['date']} | {t['category']:12} | {t['amount']:8} руб | {t['note']}")
    
    expenses_by_cat = {}
    for t in data["transactions"]:
        if t["type"] == "expense":
            expenses_by_cat[t["category"]] = expenses_by_cat.get(t["category"], 0) + t["amount"]
    
    if expenses_by_cat:
        print("\nРасходы по категориям:")
        for cat, amount in sorted(expenses_by_cat.items(), key=lambda x: x[1], reverse=True):
            print(f"   {cat}: {amount} руб")

def delete_last(data):
    if not data["transactions"]:
        print("Нет операций для удаления")
        return
    
    last = data["transactions"].pop()
    if last["type"] == "income":
        data["balance"] -= last["amount"]
    else:
        data["balance"] += last["amount"]
    
    save_data(data)
    print(f"Удалена последняя операция ({last['type']} {last['amount']} руб)")

def main():
    print("Добро пожаловать в учет доходов/расходов!")
    data = load_data()
    
    while True:
        print("\n" + "="*40)
        print("1. Добавить доход")
        print("2. Добавить расход")
        print("3. Показать отчет")
        print("4. Удалить последнюю запись")
        print("5. Стереть ВСЕ записи")
        print("6. Выход")
        print("="*40)
        
        choice = input("Выбери действие: ")
        
        if choice == "1":
            add_income(data)
        elif choice == "2":
            add_expense(data)
        elif choice == "3":
            show_report(data)
        elif choice == "4":
            delete_last(data)
        elif choice == "5":
            clear_all_data(data)
        elif choice == "6":
            print("До встречи!")
            break
        else:
            print("Не понял, выбери 1-6")

if __name__ == "__main__":
    main()