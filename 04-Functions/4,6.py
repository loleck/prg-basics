###
# Function that returns the full name of a day of the week
# based on its number
#
def day_name(day_number):
    if day_number == 1:
        return 'Monday'
    elif day_number == 2:
        return 'Tuesday'
    elif day_number == 3:
        return 'Wednesday'
    elif day_number == 4:
        return 'Thursday'
    elif day_number == 5:
        return 'Friday'
    elif day_number == 6:
        return 'Saturday'
    elif day_number == 7:
        return 'Sunday'
    else:
        return 'Invalid day number'


# Function usage
print('The name of day 5 in the week is', day_name(5))
print('The name of day 3 in the week is', day_name(3))
print('The name of day 7 in the week is', day_name(7))
