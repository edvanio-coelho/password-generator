import random
from datetime import datetime
from pathlib import Path

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))
site = input("Para que é esta senha? (ex.: Gmail)\n")
#easy level

#password = ""
#for i in range(0, nr_symbols):
 #  password += random.choice(symbols)

#for i in range(0, nr_letters):
 #  password += random.choice(letters)

#for i in range(0, nr_numbers):
 #   password += random.choice(numbers)

#print(password)


#Hard level
password_list = []
for i in range(0, nr_symbols):
   password_list.append(random.choice(symbols))

for i in range(0, nr_letters):
   password_list.append(random.choice(letters))

for i in range(0, nr_numbers):
    password_list.append(random.choice(numbers))

print(password_list)
random.shuffle(password_list)
print(password_list)

password = ""

for char in password_list:
    password += char
print(f"Your password is: {password}")

ficheiro_senhas = Path(__file__).parent / "senhas.txt"
with open(ficheiro_senhas, "a", encoding="utf-8") as ficheiro:
    ficheiro.write(f"{datetime.now():%Y-%m-%d %H:%M} | {site} | {password}\n")

import tkinter as tk

def copiar():
    janela.clipboard_clear()
    janela.clipboard_append(password)
    botao.config(text="Copiado!")

janela = tk.Tk()
janela.title("Password Generator")

caixa = tk.Entry(janela, font=("Arial", 32, "bold"), justify="center", width=len(password) + 2)
caixa.insert(0, password)
caixa.config(state="readonly")
caixa.pack(padx=30, pady=(30, 10))

botao = tk.Button(janela, text="Copiar", font=("Arial", 14), command=copiar)
botao.pack(pady=(0, 30))

janela.mainloop()


