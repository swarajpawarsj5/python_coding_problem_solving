def count_Vowels_in_string():
    vowels = "aeiou"
    count = 0
    vowels_present_in_string = []
    user_input = input("Please enter a string: ")
    if user_input.isalpha():
        input_string = user_input.lower()
        
        for char in input_string:
            if char in vowels:
               vowels_present_in_string.append(char)
               count += 1
    
        print(f"Numbers of vowels present in string are {count} and they are {vowels_present_in_string} ")
        
    else:
        print("Invalid input! Please enter only alphabets.")
            
count_Vowels_in_string()