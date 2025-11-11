from mc_table import mc_table,reverse_mc_table

def decode(to_decode):
    to_decode = to_decode.split()
    plain_text = ""
    for i in to_decode:
        try:
            plain_text += mc_table[i]
            plain_text += " "
        except KeyError:
            print(f"There was an error! {i} is not a valid code!")
    return plain_text

def code(to_code):
    to_code = to_code.upper()
    code = ""
    for i in to_code:
        if i in reverse_mc_table.keys():
            code += reverse_mc_table[i]
        else:
            code += i
        code += " "
    return code

choice = ""
while not choice:
    choice = input("What would you like to do?\n1 - Convert text to morse code\n2 - Convert morse code to text\n")
    if choice == "1":
        decoding=False
    elif choice == "2":
        decoding=True
    else:
        print("Invalid input, please try again")
        choice=""

text = input(f"Please enter the text to {"decode" if decoding else "code" }: ")
if decoding:
    text = decode(text)
else:
    text = code(text)

print(f"Here is your result: {text}")
