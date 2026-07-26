import datetime

def validate_and_format_input(date_of_birth, today):
    '''Returns the user input as a date object.
    Returns false if the input cannot be formatted or is a date in the future.'''

    date_format = '%d/%m/%Y'

    try:
        formatted_date_of_birth = datetime.datetime.strptime(date_of_birth, date_format).date()
    except:
        return False

    if formatted_date_of_birth > today:
        return False

    return formatted_date_of_birth

today = datetime.datetime.now().date()

print('This program will tell you your age.')
date_of_birth = input('Please type in your date of birth in the format dd/mm/yyyy: ')

formatted_input = validate_and_format_input(date_of_birth, today)

while formatted_input is False:
    new_date_of_birth = input(
        'Please enter a valid input (you must enter a date which is in the past and is in the format dd/mm/yyyy): '
        )
    formatted_input = validate_and_format_input(new_date_of_birth, today)

time_difference = today - formatted_input

year = datetime.timedelta(days=365)
age = time_difference // year

print(f'You are {age} years old.')