year = int(input())
date = 13
month = "09"

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0): date = 12

zeros=""
if year < 10:
    zeros+="0"
if year < 100:
    zeros +="0"
if year < 1000:
    zeros +="0"

print(f"{str(date)}/{month}/{zeros}{str(year)}")