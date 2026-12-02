def is_palindrome(s: str) -> bool:
    cleaned = "".join(char.lower() for char in s if char.isalnum())
    return cleaned == cleaned[::-1]

print(is_palindrome("Racecar"))  # True
print(is_palindrome("A man, a plan, a canal: Panama"))  # True


# using string slicing
# def is_palindrome(s: str) -> bool:
#     return s == s[::-1]

# print(is_palindrome("madam"))  # True
# print(is_palindrome("hello"))  # False
