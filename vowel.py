num = int(input("Enter a number: "))
if num%2 == 0:
    print(f"The number {num} is even")  
else:
    print(f"The number {num} is odd")

vov = input("Enter a character: ").lower()
vov_lst = ['a', 'e', 'i', 'o', 'u']
if vov in vov_lst:
    print(f"The character {vov} is a vowel")  
elif vov.lstrip() in vov_lst or vov.rstrip() in vov_lst or vov.strip() in vov_lst:
    print(f"The character {vov} is a vowel")
else:
    print(f"The character {vov} is a consonant")