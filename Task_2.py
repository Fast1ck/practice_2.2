import psutil


def SYSTEM_MONITOR():
    cpu = psutil.cpu_percent(interval=1)
    print(f"Загрузка CPU: {cpu}%")
    memory = psutil.virtual_memory()
    print(f"Использовано RAM: {memory.percent}%")
    disk = psutil.disk_usage('/')
    print(f"Загруженность диска: {disk.percent}%")


def main():
    print("СИСТЕМНЫЙ МОНИТОР")
    print("-" * 30)

    SYSTEM_MONITOR()

    print("-" * 30)



    input("\nНажмите Enter для выхода...")


if __name__ == "__main__":
    main()