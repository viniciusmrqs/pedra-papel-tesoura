import random
from tkinter import *
from PIL import Image, ImageTk
window = Tk()

variavel = 0
variavel_eles = 0
resultado = "0"

#titulo
titulo = Label(window, text="Pedra, papel e tesoura")
titulo.grid(row=0, column=1)

#import magens
pedra = Image.open("pedra.png")
pedra = pedra.resize((100, 100))
pedra_img = ImageTk.PhotoImage(pedra)

papel = Image.open("papel.png")
papel = papel.resize((100, 100))
papel_img = ImageTk.PhotoImage(papel)

tesoura = Image.open("tesoura.png")
tesoura = tesoura.resize((100, 100))
tesoura_img = ImageTk.PhotoImage(tesoura)


#definições
def ref_pedra():
    global teste
    global variavel_eles
    global resultado
    global tesoura_img
    global pedra_img
    global papel_img
    variavel_eles = random.randint(1, 3)
    variavel = 1
    
    if variavel_eles == 1:
        img_eles = Label(window, image=pedra_img)
    if variavel_eles == 2:
        img_eles = Label(window, image=papel_img)
    if variavel_eles == 3:
        img_eles = Label(window, image=tesoura_img)

    img_eles.grid(row=4, column=2)
    if variavel_eles == 3:
        resultado = "você ganhou"
    if variavel_eles == 2:
        resultado = "você perdeu"
    if variavel_eles == 1:
        resultado = "empate"
    
    resultado = Label(window, text=str(resultado))
    resultado.grid(row=4, column=4)
    
    

def ref_papel():
    global teste
    global variavel_eles
    global resultado
    global tesoura_img
    global pedra_img
    global papel_img
    variavel_eles = random.randint(1, 3)
    variavel = 2

    if variavel_eles == 1:
        img_eles = Label(window, image=pedra_img)
    if variavel_eles == 2:
        img_eles = Label(window, image=papel_img)
    if variavel_eles == 3:
        img_eles = Label(window, image=tesoura_img)
    
    img_eles.grid(row=4, column=2)
    
    if variavel == 2 and variavel_eles == 1:
        resultado = "você ganhou"
    if variavel == 2 and variavel_eles == 2:
        resultado = "empate"
    if variavel == 2 and variavel_eles == 3:
        resultado = "você perdeu"
    
    resultado = Label(window, text=str(resultado))
    resultado.grid(row=4, column=4)

def ref_tesoura():
    global teste
    global variavel_eles
    global resultado
    global tesoura_img
    global pedra_img
    global papel_img

    variavel_eles = random.randint(1, 3)
    variavel = 3

    if variavel_eles == 1:
        img_eles = Label(window, image=pedra_img)
    if variavel_eles == 2:
        img_eles = Label(window, image=papel_img)
    if variavel_eles == 3:
        img_eles = Label(window, image=tesoura_img)
    
    if variavel == 3 and variavel_eles == 1:
        resultado = "você perdeu"
    if variavel == 3 and variavel_eles == 2:
        resultado = "você ganhou"
    if variavel == 3 and variavel_eles == 3:
        resultado = "empate"
        
    img_eles.grid(row=4, column=2)
    resultado = Label(window, text=str(resultado))
    resultado.grid(row=4, column=4)
   

#botões
botao_pedra = Button (window, image=pedra_img, command=ref_pedra)
botao_pedra.grid(row=1, column=0)

botao_papel = Button(window, image=papel_img, command=ref_papel)
botao_papel.grid(row=1, column=1)

botao_tesoura = Button(window, image=tesoura_img, command=ref_tesoura)
botao_tesoura.grid(row=1, column=2)











window.mainloop()
