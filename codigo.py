#abrir site
#fazer login
#fazer cadastro dos produtos
import pyautogui
import time

#Passo 1: Abrir o site
pyautogui.PAUSE = 0.5
link = "https://dMOLO000251lp.hashtagtreinamentos.com/python/intensivao/login"
pyautogui.press("win")
pyautogui.write("Chrome")
pyautogui.press("enter")
pyautogui.write(link)
pyautogui.press("enter")
time.sleep (1)blabla@gmail.com  Santos1912  


#Passo  :Fazer Login
pyautogui.click(x=869, y=463)
pyautogui.write("blabla@gmail.com") 
pyautogui.press("tab")
pyautogui.write("Santos1912")
pyautogui.press("tab")
pyautogui.press("enter")

#Passo 3: Importar a base de dados
import pandas
tabela = pandas.read_csv("produtos.csv")

#Passo 4: Cadastrar Produto
for linha in tabela.index:
    pyautogui.click(x=683, y=324)
    #Preencher Código
    pyautogui.write(str(tabela.loc[linha,"codigo"]))
    pyautogui.press("tab")
    #Preencher Marca
    pyautogui.write(str(tabela.loc[linha,"marca"]))
    pyautogui.press("tab")
    #Preencher Tipo
    pyautogui.write(str(tabela.loc[linha,"tipo"]))
    pyautogui.press("tab")
    #Preencher Categoria
    pyautogui.write(str(tabela.loc[linha,"categoria"]))
    pyautogui.press("tab")
    #Preencher Preço
    pyautogui.write(str(tabela.loc[linha,"preco_unitario"]))
    pyautogui.press("tab")
    #Preencher Custoblabla@gmail.com    
    pyautogui.write(str(tabela.loc[linha,"custo"]))
    pyautogui.press("tab")
    #Preencher Obs
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(str(tabela.loc[linha,"obs"]))
    pyautogui.press("tab")
    pyautogui.press("enter")
    #Volta pro começo da tela
    pyautogui.scroll(5000)
    