amount = int(input("Введите количество чисел, которые вы бы хотели ввести: "))

numbers = []

for i in range(amount):
    numbers.append(int(input(f"Введите число {i+1}: ")))

print(numbers)
print(numbers[0])
print(numbers[len(numbers) - 1])