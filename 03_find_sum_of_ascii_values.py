def find_sum_of_ascii_values():
    input_user = input("Enter the value : ")
    sum = 0
    
    for char in input_user:
       ascii_value = ord(char)
       sum += ascii_value
       print(f"Ascii value of {char} is {ascii_value}")
    
    print(f"Sum of ascii value of given string is {sum}")
    
find_sum_of_ascii_values()