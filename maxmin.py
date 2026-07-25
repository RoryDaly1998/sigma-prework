def create_and_validate_list(user_input):
    '''Returns the user input as a list of integers if the entry was correctly formatted.
    Otherwise return False.'''

    input_list = user_input.split()

    for i in range(len(input_list)):
        try:
            input_list[i] = int(input_list[i])
        except:
            print(f'{input_list[i]} is not an integer.')
            return False
    
    return input_list

user_input = input('Please provide a list of integers separated by whitespace: ')
integer_list = create_and_validate_list(user_input)

while integer_list == False:
    user_input = input('You entered an invalid input, please try again: ')
    integer_list = create_and_validate_list(user_input)

min_integer, max_integer = integer_list[0], integer_list[0]

for i in range(1,len(integer_list)):
    if integer_list[i] > max_integer:
        max_integer = integer_list[i]
    elif integer_list[i] < min_integer:
        min_integer = integer_list[i]

print(f'The smallest integer in your list is {min_integer} and the largest integer is {max_integer}.')