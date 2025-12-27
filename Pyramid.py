import math

try:
    number_of_layers = int(input("Input number of layers for pyramid: "))
except ValueError:
    print("Invalid input. Please enter an integer value.")

blocks = '*'

def calculate_pyramid(num):
    return 2*num-1

for i in range(number_of_layers+1):
    line = ''
    max_width = calculate_pyramid(number_of_layers)
    current_block_width = calculate_pyramid(i)
    spaces = max_width - current_block_width
    spaces = math.floor(spaces/2)
    for j in range(spaces):
        line += ' '
    for k in range(current_block_width):
        line += '*'
    print(line)