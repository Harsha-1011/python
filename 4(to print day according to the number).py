def get_day_name(day_number):
    days = ["sun", "mon", "Tue", "Wed", "Thu", "Fri", "sat"]
    if 1 <= day_number <= 7:
        return days[day_number - 1]
    else:
        return("Invalid day")
day_num = int(input("Enter a day number (1-7): "))
print("Day:", get_day_name(day_num))
