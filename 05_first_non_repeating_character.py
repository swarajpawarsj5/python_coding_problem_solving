s = "leetcode"

def first_non_repeating_char(input):
    char_count = {}

    # Step 1: Count character frequency
    for char in input:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1

    # Step 2: Find first character with frequency 1
    for char in input:
        if char_count[char] == 1:
            return char

    return None


result = first_non_repeating_char(s)

print(result if result else "No non-repeating character found")



# using list based approach

# s = "leetcode"

# def first_non_repeating_char(input):
#     for char in input:
#         if input.count(char) == 1:
#             return char

#     return None


# result = first_non_repeating_char(s)

# if result:
#     print("First non-repeating character:", result)
# else:
#     print("No non-repeating character found")