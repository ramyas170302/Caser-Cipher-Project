def program():


    type=input("Type 'encrypt' for encrypting or 'decrypt' for decrypting:\n")
    message=input("Type your message:\n").lower()
    shift=int(input("Type the shift number:"))
    alpa=['a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z']

    def encrypt():
        final_cipher_text=" "
        for char in message:
           position=alpa.index(char)
           cipher_text=(alpa[(position+shift)%26])
           final_cipher_text=final_cipher_text+cipher_text
        print(final_cipher_text)
    def decrypt():
        final_plain_text=" "
        for char in message:
            position=alpa.index(char)
            plain_text=(alpa[(position-shift%26)])
            final_plain_text=final_plain_text+plain_text
        print(final_plain_text)
    if type=='encrypt':
        encrypt()
    elif type=='decrypt':
        decrypt()
program()
while True:

    next=input("if you want to continue,type 'y' else type'n':\n")
    if next=='y':
        program()
    else:
        print("Ok bye")
        break