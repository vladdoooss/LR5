import sys

def print_menu():
    """
    Виводить на екран головне меню,
    адаптоване під завдання з футболом.
    """
    print("            МЕНЕДЖЕР ТУРНІРНОЇ ТАБЛИЦІ")
    print("Якщо ви бажаєте виведення усіх значень (очок), тоді натисніть   -> 1 <-")
    print("Якщо ви бажаєте добавити нову команду, тоді натисніть          -> 2 <-")
    print("Якщо ви бажаєте видалення команди, тоді натисніть               -> 3 <-")
    print("Якщо ви бажаєте перегляд таблиці за назвами, тоді натисніть     -> 4 <-")
    print("Якщо ви бажаєте визначити 1-ше, 2-ге і 3-тє місця, тоді натисніть -> 5 <-")
    print("Якщо ви бажаєте визначити команду, яка посіла останнє місце, тоді натисніть -> 6 <-")
    print("Якщо ви бажаєте вийти з програми, тоді натисніть                 -> 0 <-")

def press_enter_to_continue():
    input("\nPress Enter to continue...")

def print_all_scores(scores_dict):
    """
        Виводить на екран всі очки зі словника.
    """
    print("\n1. Список усіх набраних очок")
    if not scores_dict:
        print("Таблиця порожня.")
        return
    # Виводимо лише список значень (очок)
    all_scores = list(scores_dict.values())
    print(all_scores)

def add_team_entry(scores_dict):
    """
    Додає нову команду та її очки до словника.
    """
    print("\n2. Додавання нової команди ")
    name = input("Введіть назву команди: ")
    if not name:
        print("Помилка: назва команди не може бути порожньою.")
        return
    try:
        score_str = input(f"Введіть кількість очок для команди '{name}': ")
        score = int(score_str)
    except ValueError:
        # Якщо введено не число
        print(f"Помилка: '{score_str}' не є дійсним числом. Запис не додано.")
        return
    # Перевірка на унікальність очок
    if score in scores_dict.values():
        print(f"Помилка: Команда з {score} очками вже існує. Запис не додано.")
        return
    # Додаємо або оновлюємо запис у словнику
    scores_dict[name] = score
    print(f"Успішно додано/оновлено команду: {name} (Очки: {score})")


def remove_team_entry(scores_dict):
    """
    Видаляє команду зі словника.
    """
    print("\n3. Видалення команди")
    name = input("Введіть назву команди для видалення: ")
    # Метод .pop() безпечно видаляє ключ
    removed_score = scores_dict.pop(name, None)
    if removed_score is not None:
        print(f"Успішно видалено команду: {name} (Очки: {removed_score})")
    else:
        print(f"Помилка: Команду з назвою '{name}' не знайдено.")

def print_sorted_by_key(scores_dict):
    """
    (Меню 4) Виводить вміст словника, відсортований за ключами (назвами команд).
    """
    print("\n--- 4. Таблиця, відсортована за НАЗВОЮ (в алфавітному порядку) ---")
    if not scores_dict:
        print("Таблиця порожня.")
        return
    # sorted() за замовчуванням сортує ключі словника
    sorted_team_names = sorted(scores_dict.keys())
    # Використовуємо :<15 для гарного вирівнювання
    for team in sorted_team_names:
        print(f"Команда: {team:<15} Очки: {scores_dict[team]}")

def print_prize_winners(scores_dict):
    """
    Вирішує основне завдання: визначає та виводить 1-ше, 2-ге та 3-тє місця.
    """
    print("\n5. Визначення переможців (1-ше, 2-ге, 3-тє місця)")
    # Перевірка, чи достатньо команд
    if len(scores_dict) < 3:
        print("Помилка: Недостатньо команд (потрібно принаймні 3) для визначення переможців.")
        return
    # Сортуємо словник за очками (значеннями) від найбільшого до найменшого
    sorted_teams_list = sorted(scores_dict.items(), key=lambda item: item[1], reverse=True)
    # а) Назва команди, яка стала чемпіоном
    champion_name, champion_score = sorted_teams_list[0]
    print(f"🏆 1-ше місце (Чемпіон): {champion_name} (Очки: {champion_score})")
    # б) Назви команд, які посіли друге і третє місця
    second_place_name, second_place_score = sorted_teams_list[1]
    print(f"🥈 2-ге місце: {second_place_name} (Очки: {second_place_score})")
    third_place_name, third_place_score = sorted_teams_list[2]
    print(f"🥉 3-тє місце: {third_place_name} (Очки: {third_place_score})")

def find_last_place(scores_dict):
    """
    "Знайти найменше" - Визначає команду, яка посіла останнє місце.
    """
    print("\n6. Визначення останнього місця")
    if not scores_dict:
        print("Таблиця порожня.")
        return
    # Сортуємо словник за очками (значеннями) від найменшого до найбільшого
    sorted_teams_list = sorted(scores_dict.items(), key=lambda item: item[1])
    # Останнє місце - це перший елемент у відсортованому за зростанням списку
    last_place_name, last_place_score = sorted_teams_list[0]
    print(f"📉 Останнє місце: {last_place_name} (Очки: {last_place_score})")

def main():
    """
    Головна функція, яка запускає меню та керує вибором користувача.
    """

    # Початковий словник з вашого першого завдання
    team_scores = {
        "Динамо": 68,
        "Шахтар": 74,
        "Зоря": 55,
        "Ворскла": 49,
        "Колос": 41,
        "Дніпро-1": 61,
        "Металіст": 30,
        "Кривбас": 52,
        "Рух": 35,
        "Полісся": 65
    }

    # Головний цикл програми
    while True:
        print_menu()
        choice = input("Введіть пункт меню: ")
        if choice == '1':
            print_all_scores(team_scores)
        elif choice == '2':
            add_team_entry(team_scores)
        elif choice == '3':
            remove_team_entry(team_scores)
        elif choice == '4':
            print_sorted_by_key(team_scores)
        elif choice == '5':
            # Це і є виконання вашого головного завдання (a і б)
            print_prize_winners(team_scores)
        elif choice == '6':
            find_last_place(team_scores)
        elif choice == '0':
            print("\nЗавершення роботи програми. До побачення!")
            sys.exit()  # Коректний вихід з програми
        else:
            print("\nПомилка: Невірний пункт меню. Будь ласка, оберіть від 0 до 6.")
        # Виклик функції очікування, як на вашому скріншоті
        press_enter_to_continue()

if __name__ == "__main__":
    main()
