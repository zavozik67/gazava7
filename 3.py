phone_book = {
    "Иван": "+79991112233",
    "Мария": "+79994445566",
    "Алексей": "+79997778899"
}

while True:
    print("\nМеню: 1 - Показать | 2 - Добавить | 3 - Удалить | 4 - Выйти")
    choice = input("Выберите действие: ")
    
    if choice == "1":
        for name, phone in phone_book.items():
            print(f"{name}: {phone}")
    elif choice == "2":
        name = input("Введите имя: ")
        if name in phone_book:
            print("Контакт с таким именем уже есть!")
        else:
            phone = input("Введите телефон: ")
            phone_book[name] = phone
            print("Контакт добавлен.")
    elif choice == "3":
        name = input("Введите имя для удаления: ")
        if name in phone_book:
            del phone_book[name]
            print("Контакт удалён.")
        else:
            print("Такого контакта не существует.")
    elif choice == "4":
        exit()
    else:
        print("Неверный пункт меню.")