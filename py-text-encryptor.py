import string    
def encrypt(masseg,shift):
    alphapet=string.ascii_lowercase
    encerept_masseg=""
    for letter in masseg:
        if letter.lower()in alphapet:
            original_possition=alphapet.index(letter.lower())
            new_possition=(original_possition + shift)%26
            encerept_letter=alphapet[new_possition]
            if letter.isupper():
                encerept_letter=encerept_letter.upper()
            encerept_masseg += encerept_letter
        else:
            encerept_masseg += letter
    print(encerept_masseg)        
user_masseg=input("please enter a masseg")
shift_number=int(input("enter a sheft number"))
encrypt(user_masseg,shift_number)
