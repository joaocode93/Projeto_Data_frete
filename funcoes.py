import csv
import os
import tkinter as tk
# "os" é as funçoes do sistema operacional
 
dados_fretes = "dados_fretes.csv"
# dizendo o nome do arquivo
 
dados_clientes = "dados_clientes.csv"
 
campo_fretes = ["Registro_frete","Origem","Destino","Cliente","Produto","Status"]
# informar todos os campos do frete
 
campo_clientes = ["Registro_cliente","Nome","Sobrenome","Cidade","Bairro"]
 
# Funçoes
 
# adicioanr_registros_frete - segurança pro sistema
# abrir_o_formulario_do_frete o frete - criar uma tela para add as infos
# salvar_o_frete - atualizar o csv
 
def abrir_formulario_frete():
    popup_frete = tk.Toplevel()
    popup_frete.title("Adicionar Fretes")
    popup_frete.geometry("350x350")
 
    labels_fretes = ["Registro_frete","Origem","Destino","Cliente","Produto","Status"]
    fretes = {}
 
    # Vou sequenciar campo com dados
    for campo_dados in labels_fretes:
        # para cada campo que o usario digita
        tk.Label(popup_frete, text=campo_dados).pack(pady=5)
        # essa linha cria todos os textos para o usuario
        entrada_fretes = tk.Entry(popup_frete)
        # Entry é o input (caixa de texto)
        entrada_fretes.pack()
        fretes[campo_dados] = entrada_fretes
 
    def salvar():
        dados = {campo:fretes[campo].get() for campo in fretes}
        add_fretes(dados)
        # fechar automatico uma janela
        popup_frete.destroy()  
 
    tk.Button(popup_frete, text="SALVAR", command=salvar).pack(pady=20)
    tk.Button(popup_frete, text="LIMPAR", pady=20).pack()
 
def add_fretes(registro):
    # para manipular o arquivo
    arquivo = os.path.isfile(dados_fretes)
 
    # add valores
    # smepre que usamos o with open informamos
    # 1 - arquivo, 2 - modo, 3 - novas linhas, 4 - utf-8
    with open(dados_fretes, "a", newline="", encoding="utf-8") as arquivo_fretes:
        escrever = csv.DictWriter(arquivo_fretes, fieldnames=campo_fretes)
       
        # para adicionar os dados no CSV
        escrever.writerow(registro)
 
 
def abrir_formulario_cliente():
    popup_cliente = tk.Toplevel()
    popup_cliente.title("Adicionar Clientes")
    popup_cliente.geometry("350x350")
 
    labels_clientes = ["Registro_cliente","Nome","Sobrenome","Cidade","Bairro"]
    clientes = {}
 
    # Vou sequenciar campo com dados
    for campo_dados in labels_clientes:
        # para cada campo que o usario digita
        tk.Label(popup_cliente, text=campo_dados).pack(pady=5)
        # essa linha cria todos os textos para o usuario
        entrada_clientes = tk.Entry(popup_cliente)
        # Entry é o input (caixa de texto)
        entrada_clientes.pack()
        clientes[campo_dados] = entrada_clientes
 
    def salvar():
        dados = {campo:clientes[campo].get() for campo in clientes}
        add_clientes(dados)
        # fechar automatico uma janela
        popup_cliente.destroy()  
 
    tk.Button(popup_cliente, text="SALVAR", command=salvar).pack(pady=20)
    tk.Button(popup_cliente, text="LIMPAR", pady=20).pack()
 
def add_clientes(registro_clientes):
    # para manipular o arquivo
    arquivo = os.path.isfile(dados_clientes)
 
    # add valores
    # smepre que usamos o with open informamos
    # 1 - arquivo, 2 - modo, 3 - novas linhas, 4 - utf-8
    with open(dados_clientes, "a", newline="", encoding="utf-8") as arquivo_clientes:
        escrever = csv.DictWriter(arquivo_clientes, fieldnames=campo_clientes)
       
        # para adicionar os dados no CSV
        escrever.writerow(registro_clientes)