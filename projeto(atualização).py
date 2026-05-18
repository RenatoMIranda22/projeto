import tkinter as tk
from tkinter import messagebox
def _interfacetrabalhoemgrupo():
  root = tk.Tk()
text = "Esse é um teste %s" % root.globalgetvar('tk_patchLevel')
text += "\nMais um texto: \xe7"
def _enviardados():
  empresa= coleta_empresa.get()
  mes= coleta_mes.get()
  ano= coleta_ano.get()
  valor= coleta_valor.get()
  if not(empresa and mes and ano and valor):
   messagebox.showwarning("Aviso","Preencha as informaçoes!")
   return

interfacee = tk.Tk()
interfacee.title("Cadastro Notas Fiscais")
interfacee.geometry("500x300")
interfacee.resizable(width=False, height=False)
tk.Label(interfacee, text="Empresa").pack()
coleta_empresa = tk.Entry(interfacee)
coleta_empresa.pack()
tk.Label(interfacee, text="Mês").pack()
coleta_mes = tk.Entry(interfacee)
coleta_mes.pack()
tk.Label(interfacee, text="Ano").pack()
coleta_ano = tk.Entry(interfacee)
coleta_ano.pack()
tk.Label(interfacee, text="Valor").pack()
coleta_valor = tk.Entry(interfacee)
coleta_valor.pack()
tk.Button(interfacee, text="Enviar", command=_enviardados).pack()
resultado = " ---Nota---\n "
for nota in todas_notas:
  resultado += f"ID: {nota[0]} | {nota[1]} | R$ {nota[2]} | {nota[3]}/{nota[4]}\n"
label_resultado.config(text=resultado)

label_resultado = tk.Label(
 interfacee, text="esperando...", justify="left"
 )
label_resultado.pack()
interfacee.mainloop()

import sqlite3
connection = sqlite3.connect("BancoTrabalhoEmGrupo.db")
cursor = connection.cursor()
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
todas_notas = cursor.fetchall()
connection.close()