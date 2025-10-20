# input_validation.py

def select_item(prompt="Please type yes or no: ", error_message="Answer must be yes or no!", choices=["Yes", "No"], map=None):
    value_dict = {}
    for choice in choices:
        value_dict[choice.lower()] = choice
    if map is not None:
        for key in map:
            value_dict[key.lower()] = map[key]
    while True:
        value = input(prompt).lower()
        if value in value_dict:
            return value_dict[value]
        print(error_message)

def input_int(prompt="Please enter a whole number", error_message = "Invalid input! Enter a whole number", gt=None, ge=None, lt=None, le=None):
    """
    Asking the user to enter a whole number with input validation.
    :param prompt: default prompt.
    :param error_message: sending an error message if the user type invalid input.
    :param gt: greater than.
    :param ge: greater than or equal.
    :param lt: less than.
    :param le: less than or equal.
    :return: depending on the choice created.
    """
    while True:
        try:
            val = int(input(prompt))
            if gt is not None and val <= gt:
                print(F"Value must be greater than {gt}!")
                continue
            if ge is not None and val < ge:
                print(F"Value must be greater than or equal to {ge}!")
                continue
            if lt is not None and val >= lt:
                print(F"Value must be less than {lt}!")
                continue
            if le is not None and val > le:
                print(F"Value must be less than or equal to {le}!")
                continue
            return val
        except ValueError:
            print(error_message)

def input_string(
    prompt="Enter a text: ",
    error_message="Invalid input!",
    valid=None):
    if valid is None:
        valid = lambda x: x!=""
    while True:
        user_input = input(prompt)
        if valid(user_input):
            return user_input
        else:
            print(error_message)

def yes_or_no(prompt = "Please enter yes or no ", error_message = "Invalid input! Enter y/n"):
    """
    Asking the user to enter a yes or no prompt.
    :param prompt: Default prompt.
    :param error_message: Sending an error message if the user type invalid input.
    :return: string, yes or no
    """
    while True:
        val = input(prompt).lower()
        if val in ['yes', 'y']:
            return True
        elif val in ['no', 'n']:
            return False
        else:
            print(error_message)

def input_float(prompt="Please enter a real number", error_message = "Invalid input! Enter a real number", gt=None, ge=None, lt=None, le=None):
    """
    Asking the user to enter a real number with input validation.
    :param prompt: default prompt.
    :param error_message: sending an error message if the user type invalid input.
    :param gt: greater than.
    :param ge: greater than or equal.
    :param lt: less than.
    :param le: less than or equal.
    :return: depending on the choice created.
    """
    while True:
        try:
            val = float(input(prompt))
            if ge is not None and val < ge:
                print(F"Value must be greater than or equal to {ge}!")
                continue
            if gt is not None and val <= gt:
                print(F"Value must be greater than {gt}!")
                continue
            if lt is not None and val >= lt:
                print(F"Value must be less than {lt}!")
                continue
            if le is not None and val > le:
                print(F"Value must be less than or equal to {le}!")
                continue
            return val
        except ValueError:
            print(error_message)
