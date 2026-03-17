import requests
import json

URL = "https://www.cbr-xml-daily.ru/daily_json.js"
FILE_NAME = "resource/save.json"


def getCurrencies():
    try:
        response = requests.get(URL)
        data = response.json()
        return data["Valute"]
    except:
        print("Ошибка загрузки данных")
        return None


def showAll(currencies):
    if not currencies:
        return

    print("\nКУРСЫ ВАЛЮТ:")
    print("-" * 50)
    for code in currencies:
        name = currencies[code]["Name"]
        value = currencies[code]["Value"]
        nominal = currencies[code]["Nominal"]
        print(f"{code}: {nominal} {name} = {value} руб.")
    print("-" * 50)


def findCurrency(currencies, code):
    code = code.upper()
    if code in currencies:
        c = currencies[code]
        print(f"\n{code}: {c['Nominal']} {c['Name']} = {c['Value']} руб.")
    else:
        print("Валюта не найдена")


def loadGroups():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print("Ошибка чтения файла. Создаем новый.")
        return {}


def saveGroups(groups):
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            json.dump(groups, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Ошибка при сохранении: {e}")


def createGroup(groups):
    name = input("Введите название группы: ")
    if name not in groups:
        groups[name] = []
        print(f"Группа '{name}' создана")
    else:
        print("Такая группа уже есть")


def showGroups(groups, currencies):
    if not groups:
        print("Нет созданных групп")
        return

    print("\nГРУППЫ ВАЛЮТ:")
    for group in groups:
        print(f"\n{group}:")
        if not groups[group]:
            print("  (пусто)")
        for code in groups[group]:
            if code in currencies:
                value = currencies[code]["Value"]
                print(f"  {code}: {value} руб.")
            else:
                print(f"  {code}: (нет данных)")


def addToGroup(groups, currencies):
    showGroups(groups, currencies)

    group = input("Введите название группы: ")
    if group not in groups:
        print("Группа не найдена")
        return

    code = input("Введите код валюты: ").upper()
    if code in currencies:
        if code not in groups[group]:
            groups[group].append(code)
            print(f"{code} добавлен в группу {group}")
        else:
            print("Такая валюта уже есть в группе")
    else:
        print("Валюта не найдена")


def removeFromGroup(groups):
    showGroups(groups, {})

    group = input("Введите название группы: ")
    if group not in groups:
        print("Группа не найдена")
        return

    code = input("Введите код валюты: ").upper()
    if code in groups[group]:
        groups[group].remove(code)
        print(f"{code} удален из группы {group}")
    else:
        print("Валюты нет в группе")


def main():
    currencies = getCurrencies()
    if not currencies:
        return

    groups = loadGroups()

    while True:
        print("\n" + "-" * 30)
        print(" " * 7, "МОНИТОР ВАЛЮТ")
        print("-" * 30)
        print("1. Показать все валюты")
        print("2. Найти валюту по коду")
        print("3. Создать группу")
        print("4. Показать все группы")
        print("5. Добавить валюту в группу")
        print("6. Удалить валюту из группы")
        print("7. Выход")
        print("-" * 30)

        choice = input("Выберите действие: ")

        if choice == "1":
            showAll(currencies)
        elif choice == "2":
            code = input("Введите код валюты (например USD): ")
            findCurrency(currencies, code)
        elif choice == "3":
            createGroup(groups)
            saveGroups(groups)
        elif choice == "4":
            showGroups(groups, currencies)
        elif choice == "5":
            addToGroup(groups, currencies)
            saveGroups(groups)
        elif choice == "6":
            removeFromGroup(groups)
            saveGroups(groups)
        elif choice == "7":
            print("До свидания!")
            break
        else:
            print("Неверный выбор")

        input("\nНажмите Enter для продолжения...")


if __name__ == "__main__":
    main()