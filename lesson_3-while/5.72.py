day_1 = 10

day_10 = 10
day_i = 0
while day_i < 10:
    print(f"Day {day_i + 1}: {day_10*1.1:.2f}")
    day_10 += day_10*1.1
    day_i += 1
