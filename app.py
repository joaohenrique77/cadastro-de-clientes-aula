import customtkinter as ctk #Biblioteca para utilizar as janelas
from tkinter import ttk
from tkinter import *
from PIL import Image #Biblioteca para utilizar imagens
from classes.funcoes import Funcoes
from classes.relatorios import Relatorios


class Aplicacao(Funcoes,Relatorios):
    def __init__(self,janela):
        self.janela=janela
        self.tela()
        self.imagem()       
        self.frames_janelas()
        self.botoes()
        self.labels_entrys()
        self.logo()
        self.menus()
        self.criarBD()
        
        self.treeview()   
        self.exibir_clientes()     
        janela.mainloop() #para abrir a janela e manter aberta

    def tela(self):
        self.janela.title('Cadastro de Clientes') #para definir o nome da janela
        self.janela.configure(fg_color="#1565c0")#escolher cor, da pra escrever o nome da cor ou o hexadecimal
        self.janela.geometry('1300x800') #para ajustar o tamanho que a janela vai abrir
        self.janela.resizable(False,False) #para ajustar oque pode se ajustado na janela, o false evita que a janela seja ajustada pelo usuario(eixo x,y)
        self.janela.maxsize(width=1920, height=1080) #é o maximo que o usuario pode aumentar a janela
        self.janela.minsize(width=300, height=200) #é o minimo que o usuario pode diminuir a janela

    def frames_janelas(self):
        cor_frame="#00072d"
        self.frame_sup=ctk.CTkFrame(self.janela, corner_radius=10,fg_color=cor_frame) #cria o frame e puxa a janela por parametro, o corner radius é para arredondar as bordas da imagem
        self.frame_sup.place (relx=0.03, rely=0.03, relwidth= 0.94, relheight=0.45) #a posição e tamanho do frame na janela
        self.frame_inf=ctk.CTkFrame(self.janela, corner_radius=10,fg_color=cor_frame) 
        self.frame_inf.place (relx=0.03, rely=0.5, relwidth= 0.94, relheight=0.45) 

    def imagem(self):
        self.img=Image.open("imagens/fundo/Fundo_Azul.jpg") #para importar uma imagem
        self.img = self.img.resize((600,400),Image.Resampling.LANCZOS) #para redimensionar a imagem
        self.img_ctk=ctk.CTkImage(self.img,size=(1600,1000)) #transforma a imagem 'usável' no tkinter
        self.img_label = ctk.CTkLabel(self.janela,image=self.img_ctk,text="")#é o retangulo para colocar a imagem dentro
        self.img_label.place(x=0, y=0.5, relwidth=1 , relheight=1)#posição a label na janela para colocar a imagem

    def botoes(self): #para configurar os botoes
        cor_fundo='#2196f3'
        cor_letra='White'
        fonte="Roboto"
        fonte_tam=16

        col1 = 0.655 #posição das colunas
        col2 = 0.81
        
        row1 = 0.40 # posição das linhas
        row2 = 0.555
        row3 = 0.7135

        self.btn_cadastrar = ctk.CTkButton(self.frame_sup, text='Cadastrar',fg_color=cor_fundo,
        text_color=cor_letra,font=(fonte,fonte_tam,"bold"),command=self.cadastro_cliente)
        self.btn_cadastrar.place(relx=col1, rely=row1, relwidth=0.15, relheight=0.15)

        self.btn_pesquisar = ctk.CTkButton(self.frame_sup, text='Pesquisar',fg_color=cor_fundo,
        text_color=cor_letra,font=(fonte,fonte_tam,"bold"))
        self.btn_pesquisar.place(relx=col2, rely=row1, relwidth=0.15, relheight=0.15)
        
        self.btn_excluir = ctk.CTkButton(self.frame_sup, text='Excluir',fg_color=cor_fundo,
        text_color=cor_letra,font=(fonte,fonte_tam,"bold"),command=self.excluir_clientes)
        self.btn_excluir.place(relx=col1, rely=row2, relwidth=0.15, relheight=0.15)
        
        self.btn_alterar = ctk.CTkButton(self.frame_sup, text='Alterar',fg_color=cor_fundo,
        text_color=cor_letra,font=(fonte,fonte_tam,"bold"), command=self.editar_dados)
        self.btn_alterar.place(relx=col2, rely=row2, relwidth=0.15, relheight=0.15)
                
        self.btn_limpar = ctk.CTkButton(self.frame_sup, text='Limpar',fg_color=cor_fundo,
        text_color=cor_letra,font=(fonte,fonte_tam,"bold"), command=self.limpar_tela)
        self.btn_limpar.place(relx=col1, rely=row3, relwidth=0.15, relheight=0.15)

        self.btn_relatorio = ctk.CTkButton(self.frame_sup, text='Relatório PDF', fg_color=cor_fundo,
        text_color=cor_letra, font=(fonte, fonte_tam, "bold"), command=self.gera_relatorio_cliente)
        self.btn_relatorio.place(relx=col2, rely=row3, relwidth=0.15, relheight=0.15)

    def labels_entrys(self): #caixa de texto para o usuário escrever nela
        cor_label='White' #cor de fundo da caixa de texto
        fonte="San Francisco" #fonte da caixa de texto
        fonte_tam=12 #tamanho da fonte da caixa de texto
        cor_entry='Black' #Cor da letra da caixa de texto
        altura_label=0.10 #altura da caixa de texto
        largura_label=0.29 #largura da caixa de texto

        self.lb_cod=ctk.CTkLabel(self.frame_sup, text='Código:')
        self.lb_cod.place(relx=0.03, rely=0.33)
        self.entry_cod=ctk.CTkEntry(self.frame_sup,fg_color=cor_label,font=(fonte,fonte_tam,"bold"),text_color=cor_entry)
        self.entry_cod.place(relx=0.03,rely=0.40, relwidth=0.14, relheight=altura_label)

        self.lb_telefone=ctk.CTkLabel(self.frame_sup, text='Telefone:')
        self.lb_telefone.place(relx=0.18, rely=0.33)
        self.entry_telefone=ctk.CTkEntry(self.frame_sup,fg_color=cor_label,font=(fonte,fonte_tam,"bold"),text_color=cor_entry)
        self.entry_telefone.place(relx=0.18,rely=0.40, relwidth=0.14, relheight=altura_label)

        self.lb_nome=ctk.CTkLabel(self.frame_sup, text='Nome:')
        self.lb_nome.place(relx=0.03, rely=0.51)
        self.entry_nome=ctk.CTkEntry(self.frame_sup,fg_color=cor_label,font=(fonte,fonte_tam,"bold"),text_color=cor_entry)
        self.entry_nome.place(relx=0.03,rely=0.58, relwidth=largura_label, relheight=altura_label)

        self.lb_endereco=ctk.CTkLabel(self.frame_sup, text='Endereço:')
        self.lb_endereco.place(relx=0.03, rely=0.68)
        self.entry_endereco=ctk.CTkEntry(self.frame_sup,fg_color=cor_label,font=(fonte,fonte_tam,"bold"),text_color=cor_entry)
        self.entry_endereco.place(relx=0.03,rely=0.75, relwidth=largura_label, relheight=altura_label)

    def logo(self):
        self.img_logo = Image.open("imagens/fundo/xerek.jpg") 
        self.img_logo = self.img_logo.resize((100, 100), Image.Resampling.LANCZOS) 
        self.logo_ctk = ctk.CTkImage(light_image=self.img_logo, dark_image=self.img_logo, size=(100, 50)) 
        self.logo_label = ctk.CTkLabel(self.frame_sup, image=self.logo_ctk, text="")
        self.logo_label.place(relx=0.00, rely=0.0, relwidth=0.20, relheight=0.30)

    def treeview(self): #Criar tabela para mostrar os dados
        self.tv=ttk.Treeview(self.frame_inf, height=3, columns=('col1','col2','col3','col4'))
        self.tv.heading("#0",text= ' ') #para dizer o nome de cada coluna
        self.tv.heading("#1",text= 'Código')
        self.tv.heading("#2",text= 'Nome')
        self.tv.heading("#3",text= 'Telefone')
        self.tv.heading("#4",text= 'Endereço')

        self.tv.column("#0",width= 0) #para definir o tamanho de cada coluna
        self.tv.column("#1",width= 30)
        self.tv.column("#2",width= 100)
        self.tv.column("#3",width= 70)
        self.tv.column("#4",width= 100)

        self.tv.place(relx=0.01,rely=0.03,relwidth=0.95, relheight=0.85) #para posicionar a tabela no frame
        self.scroll= Scrollbar(self.frame_inf,orient='vertical')#para scrollar vertical
        self.tv.configure(yscroll=self.scroll.set)#para conectar ao treeview atual
        self.scroll.place(relx=0.96,rely=0.03,relwidth=0.015,relheight=0.90)

        self.scroll= Scrollbar(self.frame_inf,orient='horizontal')#para scrollar horizontal
        self.tv.configure(xscroll=self.scroll.set)#para conectar ao treeview atual
        self.scroll.place(relx=0.01, rely=0.89, relwidth=0.95, relheight=0.04)

        self.tv.bind('<Double-1>',self.duploclick) #para chamar a função duplo clique

    def menus(self): #para criar uma barra de menus superior
        menubar = Menu(self.janela)
        self.janela.config(menu=menubar)

        menu_arquivo= Menu(menubar, tearoff=0)
        menu_editar= Menu(menubar, tearoff=0)
        menu_ajuda= Menu(menubar, tearoff=0)

        menubar.add_cascade(label = 'Arquivo', menu=menu_arquivo) #para criar uma label para cada um na barra
        menubar.add_cascade(label = 'Editar', menu=menu_editar)
        menubar.add_cascade(label = 'Ajuda', menu=menu_ajuda)

        menu_arquivo.add_command(label='Gerar PDF', command= self.gera_relatorio_cliente)#cria uma opção dentro da aba arquivo



        def sair():
            self.janela.destroy()

     
        
def main():
    ctk.set_appearance_mode('dark')
    ctk.set_default_color_theme('blue')
    janela = ctk.CTk()
    Aplicacao(janela)

if __name__=='__main__':
    main()