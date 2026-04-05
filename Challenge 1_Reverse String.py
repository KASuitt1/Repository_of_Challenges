# Reverse_String
txt = input("Please enter your message to be reversed: ") [::-1]
print(txt)

# String_Slicing
def reverse_string(text: str):
    return text[::-1]

message = input("Please enter your message to be reversed: ")

print(f"Original: {message}")
print(f"Reversed: {reverse_string(message)}")