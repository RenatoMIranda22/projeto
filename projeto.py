import tkinter

def _interfacetrabalhoemgrupo():
    root = tkinter.Tk()
    text = "Esse é um teste %s" % root.globalgetvar('tk_patchLevel')
    text += "\nMais um texto: \xe7"

import tkinter as tk
import tkinter as ttk

interfacee = tk.Tk()
interfacee.title("Cadastro Notas Fiscais")
interfacee.geometry("500x300")
interfacee.resizable(width=False, height=False)

tk.Label(interfacee, text="Empresa").pack()
entrada_texto = tk.Entry(interfacee)
entrada_texto.pack()

tk.Label(interfacee, text="Mês").pack()
Mes = tk.Entry(interfacee).pack()

tk.Label(interfacee, text="Ano").pack()
Ano = tk.Entry(interfacee).pack()

tk.Label(interfacee, text="Valor").pack()
entrada_valor = tk.Entry(interfacee).pack()

tk.Button(interfacee, text="Enviar").pack()

interfacee.mainloop()


## FAZ IMPORT DO SQLITE3
import sqlite3
connection = sqlite3.connect("BancoTrabalhoEmGrupo.db")
cursor = connection.cursor()

## DEFINE A BASE DA TABELA
cursor.execute("""
CREATE TABLE IF NOT EXISTS NotasFiscais (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
               NomeDaEmpresa TEXT,
               ValorArrecadado INT,
               Mes INT,
               Ano INT
               )
""")


cursor.execute("INSERT INTO NotasFiscais (NomeDaEmpresa, ValorArrecadado, Mes, Ano) VALUES ('sicks & seven', '60000','07', '1999')")

connection.commit()

cursor.execute("SELECT * FROM NotasFiscais")
print(cursor.fetchall()) 

connection.close()