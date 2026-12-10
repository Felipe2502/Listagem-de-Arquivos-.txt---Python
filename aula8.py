import os

lista_arquivos = os.listdir("Módulos e Bibliotecas08/arquivos")

for arquivo in lista_arquivos:
    if ".txt" in arquivo:
        if "22" in arquivo:
            os.rename(f"Módulos e Bibliotecas08/arquivos/{arquivo}", f"Módulos e Bibliotecas08/arquivos/22/{arquivo}")
        elif "23" in arquivo:
            os.rename(f"Módulos e Bibliotecas08/arquivos/{arquivo}", f"Módulos e Bibliotecas08/arquivos/23/{arquivo}")            
