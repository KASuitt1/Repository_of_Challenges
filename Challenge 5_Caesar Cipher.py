last_char_code = 90
char_range = 26

def caesar_cipher(text, shift):
    result = ""  

    for char in text.upper():
        if char .isalpha():
            char_code = ord(char)
            new_char_code = char_code + shift

            if new_char_code > last_char_code:
               new_char_code -= char_range 

            new_char = chr(new_char_code)
            result += new_char
        else:
            result = result + char 

    print(result)

caesar_cipher("Happy Coding!", 4)
caesar_cipher("Welcome, to the world of Python!", 8)