import calendar

yy = 2025
mm = 1

active = True
while active:
    if mm == 13:
        mm = 1
        yy = yy + 1
    data = calendar.month(yy,mm)
    print(data)
    with open("calender.txt" , "a+") as wfile:
        wfile.write(data)
    if yy == 2030 and mm == 12:
        break
    mm = mm + 1