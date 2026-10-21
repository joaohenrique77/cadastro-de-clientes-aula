from tkinter import *
import sqlite3

class Funcoes():
    def limpar_tela(self): #para limpar as caixas de texto quando apertar um botão por exemplo
        self.entry_cod.delete(0,END)
        self.entry_nome.delete(0,END)
        self.entry_telefone.delete(0,END)
        self.entry_endereco.delete(0,END)

    def connect_bd(self):#para conectar o codigo ao banco de dados
        self.cnt=sqlite3.connect('bd_clientes.bd') #se exixtir o banco de dados ele conecta senão exixtir ele cria um
        self.cursor=self.cnt.cursor() #para interagir com o banco de dados

    def disconnect_bd(self): #para desconctar o banco de dados ele vai parar a função connect
        self.cnt.close()

    def criarBD(self):#função para criar o bd
        self.connect_bd()
        print('conectando ao banco de dados...')
        self.cursor.execute('''
CREATE TABLE IF NOT EXISTS clientes (
cod INTEGER PRIMARY KEY AUTOINCREMENT,
nome VARCHAR(200) NOT NULL,
telefone VARCHAR(50),
endereco TEXT)
''')
        self.cnt.commit()
        print ('\033[032mBanco de dados criado\033[0m')
        self.disconnect_bd()
        print('\033[031mBanco de Dados Desconectado 1\033[0m')

    def obter_dados_cliente(self):#função para pegar os dados inseridos 
        self.cod=self.entry_cod.get()
        self.nome=self.entry_nome.get()
        self.telefone=self.entry_telefone.get()
        self.endereco=self.entry_endereco.get()

    def cadastro_cliente(self): #para cadastrar um novo cliente
        self.obter_dados_cliente()
        self.connect_bd()
        print('\033[032mBanco de Dados Conectado 2\033[0m')
        self.cursor.execute(''' 
    INSERT INTO clientes(nome,telefone,endereco)
    VALUES (?, ?, ?) ''',(self.nome,self.telefone,self.endereco)) #A ? significa que o usário que vai preencher
        self.cnt.commit()
        print('\033[032mInformações inseridas com sucesso\033[0m')
        self.exibir_clientes()
        self.limpar_tela()
        self.disconnect_bd()
        print('\033[031mBanco de Dados Desconectado 2\033[0m')

    def exibir_clientes(self): #Funçõa para exibir os clientes
        self.tv.delete(*self.tv.get_children())
        self.connect_bd()
        print('\033[032mBanco de Dados Conectado 3\033[0m')
        lista_clientes=self.cursor.execute('''
SELECT * FROM clientes
ORDER BY cod ASC''')

        for i in lista_clientes: #para mostar os dados
            self.tv.insert('',END,values=i)
        self.disconnect_bd()
        print('\033[031mBanco de Dados Desconectado 3\033[0m')

    def duploclick(self,event): #para preencher as caixas de texto com os dados que for selecionado
        self.limpar_tela()
        for i in self.tv.selection():
            col1, col2, col3,col4 =self.tv.item(i,'values')

            self.entry_cod.insert(END, col1)
            self.entry_nome.insert(END, col2)
            self.entry_telefone.insert(END, col3)
            self.entry_endereco.insert(END, col4)

    def excluir_clientes(self): #para exluir um cliente selecionado
        self.obter_dados_cliente()
        self.connect_bd()
        print('\033[032mBanco de Dados Conectado 4\033[0m')

        self.cursor.execute('''
        DELETE FROM clientes
        WHERE cod = ?''',(self.cod,))

        self.cnt.commit()
        self.disconnect_bd()
        print('\033[031mBanco de Dados Desconectado 4\033[0m')
        self.limpar_tela()
        self.exibir_clientes()

    def editar_dados(self): #para editar dados de um cliente
        self.obter_dados_cliente()
        self.connect_bd()
        print('\033[032mBanco de Dados Conectado 5\033[0m')
        self.cursor.execute(''' 
        UPDATE clientes
        SET nome = ?,telefone = ?,endereco = ?
        WHERE cod = ?''',(self.nome,self.telefone,self.endereco,self.cod))

        self.cnt.commit() #commit serve para o comando do sql seja executado
        print('\033[032mInformações alteradas com sucesso!\033[0m')
        self.exibir_clientes()

        self.disconnect_bd()
        print('\033[031mBanco de Dados Desconectado 5\033[0m')





