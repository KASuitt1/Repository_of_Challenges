s = input("Enter your word or phrase: ") 
# Example input/entry: KAY a k
s = s.replace(" ", "").lower()
if s == s[::-1]:
    print(s)
    print("This is a palindrome.")
else:
    print("This is not a palindrome.")
