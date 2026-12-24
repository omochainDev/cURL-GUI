import tkinter as tk
from tkinter import messagebox
import os
import re
import threading
import requests
import subprocess

root = tk.Tk()
root.geometry("450x500")
root.title("cURL GUI")
root.config(bg="black")
root.resizable(False, False)

# Variaveis
url = ""

def about():
    conjam = tk.Toplevel(root)
    conjam.geometry("700x500")
    conjam.title("cURL GUI")
    conjam.resizable(False, False)
    conjam.config(bg="gray5")
    aboutFrame = tk.Frame(conjam, bg="gray5", width=450, height=450)
    aboutFrame.place(x=220, y=25)

    versionLabel = tk.Label(aboutFrame, bg="gray5", text="cURL GUI \n Version 0.3 \n Criado por Omochain \n \n Um software livre e de \n código aberto com a licensa GNU. \n \n Me segue no Youtube: \n @Omochain", font=("default", 11), fg="white")
    versionLabel.place(x=5, y=5)

def baixar():
    url = entryURL.get()

    shejam = tk.Toplevel(root)
    shejam.geometry("650x300")
    shejam.config(bg="gray15")
    shejam.title("Baixando...")
    shejam.resizable(False, False)

    shejam.baxTitle = tk.Label(shejam, text="Baixando da URL...", font=("default", 50), fg="white", bg="gray15")
    shejam.baxTitle.place(x=70, y=10)

    #percentBar = ctk.CTkProgressBar(shejam, width=550, height=40, progress_color="blue")
    #percentBar.set(0.0)
    #percentBar.place(x=25, y=150)

    shejam.percentLabel = tk.Label(shejam, text="Calma, esse download pode demorar algum tempo. \n Quando acabar, aparecerá uma janela dizendo que concluiu.", font=("default", 15), fg="white", bg="gray15")
    shejam.percentLabel.place(x=40, y=150)
    
    try:
        download_path = os.path.join(os.path.expanduser("~"), "Downloads")  # eu nem sabia disso, mas vou usar kekekekeke
        os.chdir(download_path)
        print("Pasta de Downloads Acessada")
        messagebox.showinfo("Quer baixar?", "Clique em OK para iniciar")
        subprocess.run(["curl", "-O", url], check=True)
        shejam.destroy()
        messagebox.showinfo("Baixado", "Salvo na pasta Downloads!")
    except subprocess.CalledProcessError:
        messagebox.showinfo("Erro", "Ocorreu um erro!")

initFrame = tk.Frame(root, bg="gray10", width=440, height=490)
initFrame.place(x=5, y=5)

title = tk.Label(initFrame, bg="gray10", fg="white", text="cURL GUI Downloader", font=("default", 25))
title.place(x=40, y=9)

digiteLabel = tk.Label(initFrame, bg="gray10", fg="white", text="Digite a url:", font=("default", 20))
digiteLabel.place(x=10, y=100)

entryURL = tk.Entry(initFrame, width=15, font=("default", 30))
entryURL.place(x=10, y=150)

submitBtn = tk.Button(initFrame, fg="purple", text="Baixar", font=("default", 25), command=baixar)
submitBtn.place(x=10, y=215)

configBtn = tk.Button(initFrame, fg="purple", text="Sobre...", font=("default", 25), command=about)
configBtn.place(x=10, y=425)

root.mainloop()
