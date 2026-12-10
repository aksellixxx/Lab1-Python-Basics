import hashlib

class PythonBasics:
    # --- ЗАВДАННЯ 1: Робота з текстом ---
    def analyze_text(self, text):
        clean_text = text.lower().replace(".", "").replace(",", "").replace("!", "").replace("?", "")
        words = clean_text.split()
        counts = {}
        for w in words:
            counts[w] = counts.get(w, 0) + 1
        frequent = [w for w, c in counts.items() if c > 3]
        return counts, frequent

    # --- ЗАВДАННЯ 2: Інвентаризація ---
    def update_inventory(self, inventory, name, qty):
        if name in inventory:
            inventory[name] += qty
            if inventory[name] <= 0:
                del inventory[name]
        elif qty > 0:
            inventory[name] = qty

    # --- ЗАВДАННЯ 3: Статистика продажів ---
    def calc_income(self, sales):
        result = {}
        for item in sales:
            p = item["продукт"]
            total = item["кількість"] * item["ціна"]
            result[p] = result.get(p, 0) + total
        return result

    # --- ЗАВДАННЯ 4: Управління задачами ---
    def add_task(self, tasks, name, status="очікує"):
        tasks[name] = status

    def remove_task(self, tasks, name):
        if name in tasks:
            del tasks[name]

    def change_status(self, tasks, name, new_status):
        if name in tasks:
            tasks[name] = new_status

    # --- ЗАВДАННЯ 5: Аутентифікація ---
    def get_hash(self, password):
        return hashlib.md5(password.encode()).hexdigest()

# === ГОЛОВНА ПРОГРАМА ===
if __name__ == "__main__":
    app = PythonBasics()

    # 1. Текст
    text = "Python це круто. Python це цікаво. Python це мова. Мені подобається Python."
    counts, frequent = app.analyze_text(text)
    print("--- Завдання 1 ---")
    print("Словник:", counts)
    print("Часті слова (>3):", frequent)

    # 2. Інвентаризація
    print("\n--- Завдання 2 ---")
    inv = {"Яблука": 10, "Банани": 3, "Молоко": 1}
    app.update_inventory(inv, "Яблука", 5)
    app.update_inventory(inv, "Молоко", -1)
    print("Склад:", inv)
    low = [k for k, v in inv.items() if v < 5]
    print("Менше 5 шт:", low)

    # 3. Продажі
    print("\n--- Завдання 3 ---")
    sales = [
        {"продукт": "Яблука", "кількість": 10, "ціна": 25},
        {"продукт": "Банани", "кількість": 20, "ціна": 30},
        {"продукт": "Яблука", "кількість": 5, "ціна": 25},
        {"продукт": "Молоко", "кількість": 50, "ціна": 40}
    ]
    income = app.calc_income(sales)
    print("Дохід:", income)
    high = [k for k, v in income.items() if v > 1000]
    print("Дохід > 1000:", high)

    # 4. Задачі
    print("\n--- Завдання 4 ---")
    tasks = {}
    app.add_task(tasks, "Помити посуд", "виконано")
    app.add_task(tasks, "Зробити ДЗ")
    app.change_status(tasks, "Зробити ДЗ", "в процесі")
    app.remove_task(tasks, "Помити посуд")
    print("Задачі:", tasks)
    pending = [k for k, v in tasks.items() if v == "очікує"]
    print("В очікуванні:", pending)

    # 5. Аутентифікація
    print("\n--- Завдання 5 ---")
    users = {"admin": {"hash": app.get_hash("123456"), "name": "Шевченко Тарас"}}
    login = input("Введіть логін: ")
    password = input("Введіть пароль: ")
    if login in users and app.get_hash(password) == users[login]["hash"]:
        print(f"Вітаємо, {users[login]['name']}!")
    else:
        print("Невірний логін або пароль")
