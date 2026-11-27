kmh = int(input("Введите скорость в км/ч: "))
ms = int(input("Введите скорость в м/с: "))

kmh_in_ms = kmh * 1000 / 3600

if kmh_in_ms > ms:
    print("Скорость в км/ч больше скорости в м/с")
elif kmh_in_ms < ms:
    print("Скорость в м/с больше скорости в км/ч")
else:
    print("Скорости равны")