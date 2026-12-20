# Strings: Palindrome Check (Without Built-in Functions)

text = "google"
reversed_text = text[::-1]

print("String:", text)
print("Reversed:", reversed_text)

if text == reversed_text:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")
