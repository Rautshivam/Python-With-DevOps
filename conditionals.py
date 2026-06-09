day_of_week = input ("enter day of week ").lower() # taking input from user & storing in variable day_of_week - converting the input to lowercase
print(day_of_week) # printing the value of day_of_week
day_of_week = input ("enter day of week ").upper() # taking input from user & storing in variable day_of_week - converting the input to lowercase
print(day_of_week) # printing the value of day_of_week
if day_of_week == "saturday" or day_of_week == "sunday":
    print("it is a weekend")
else:
    print("it is a weekday")
    