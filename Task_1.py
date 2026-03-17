import requests


sites = [
    "https://github.com/",
    "https://www.binance.com/en",
    "https://tomtit.tomsk.ru/",
    "https://jsonplaceholder.typicode.com/",
    "https://moodle.tomtit-tomsk.ru/"
]

print("Результаты проверки сайтов:")
print("-" * 50)

for site in sites:
    try:
        response = requests.get(site, timeout=5)
        code = response.status_code

        if code == 200:
            status = "Доступен"
        elif code == 403:
            status = "Вход запрещен"
        elif code == 404:
            status = "Не найден"
        else:
            status = f"Код {code}"

    except:
        status = "Не доступен"
        code = "Ошибка"

    print(f"{site} – {status} – {code}")

print("-" * 50)