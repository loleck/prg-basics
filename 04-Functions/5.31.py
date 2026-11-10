###
# Functions to read different data types from the keyboard
#

def input_string(message):
    value = input(message)
    return value


def input_integer(message):
    value = input(message)
    return int(value)


def input_real(message):
    value = input(message)
    return float(value)


def input_boolean(message):
    value = input(message).strip().lower()
    return value in ('y', 'yes', 'true', '1')
