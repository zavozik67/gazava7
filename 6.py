from random import randint, choice

print("CRM система Ларька", input("Введите имя: "))

counter = {"Яблоко": {"max": 10, "current": 5}, "Банан": {"max": 10, "current": 5}}
store = {"Яблоко": {"max": 20, "current": 10}, "Банан": {"max": 20, "current": 10}}
price = {
    "Яблоко": {"sale_price": 50, "purchase_price": 30},
    "Банан": {"sale_price": 80, "purchase_price": 50},
}
money = 500

for day in range(1, 11):
    print(f"\nДень {day}, денег: {money}")
    for f in price:
        price[f]["sale_price"] += randint(-5, 5)

    if randint(1, 100) <= 20:
        f = choice(list(counter))
        stolen = counter[f]["current"] * randint(5, 10) // 10
        counter[f]["current"] -= stolen
        print(f"Ашот украл {stolen} {f}")

    while (cmd := input("1-выложить 2-заказать 3-продать 4-конец дня: ")) != "4":
        if cmd == "1":
            f = choice(list(counter))
            m = min(store[f]["current"], counter[f]["max"] - counter[f]["current"])
            store[f]["current"] -= m
            counter[f]["current"] += m
            print("На прилавок:", m, f)
        elif cmd == "2":
            f = choice(list(store))
            if money >= price[f]["purchase_price"] * 5:
                money -= price[f]["purchase_price"] * 5
                store[f]["current"] += 5
                print("Закуплено 5", f)
            else:
                print("Нет денег")
        elif cmd == "3" and randint(1, 100) <= 70:
            f = choice(list(counter))
            if counter[f]["current"] > 0:
                counter[f]["current"] -= 1
                money += price[f]["sale_price"]
                print("Продано:", f)

    if money <= 0:
        print("Банкротство!")
        break
else:
    print("Победа! Ашота поймали.")