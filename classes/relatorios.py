import sqlite3
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
import webbrowser

class Relatorios():
    def __init__(self):
        pass

    def connect_bd(self):
        # Conecta ao mesmo banco de dados usado no seu projeto
        self.cnt = sqlite3.connect('bd_clientes.bd')
        self.cursor = self.cnt.cursor()

    def disconnect_bd(self):
        self.cnt.close()

    def gera_relatorio_cliente(self):
        # 1. Nome do arquivo PDF solicitado no desafio
        nome_pdf = "relatorio_clientes.pdf"
        
        # 2. Configurar o documento (SimpleDocTemplate gerencia margens e fluxo de páginas)
        doc = SimpleDocTemplate(
            nome_pdf, 
            pagesize=letter, 
            rightMargin=30, 
            leftMargin=30, 
            topMargin=30, 
            bottomMargin=30
        )
        elementos = []
        
        # Estilos base
        styles = getSampleStyleSheet()
        
        # Estilo para o Título
        titulo_style = ParagraphStyle(
            'TituloStyle',
            parent=styles['Heading1'],
            fontSize=18,
            alignment=1, # Centralizado
            spaceAfter=20
        )
        elementos.append(Paragraph("Relatório de Clientes", titulo_style))
        elementos.append(Spacer(1, 10))
        
        # 3. Consultar os clientes cadastrados no SQLite
        self.connect_bd()
        self.cursor.execute("SELECT cod, nome, telefone, endereco FROM clientes ORDER BY cod ASC")
        clientes = self.cursor.fetchall()
        self.disconnect_bd()

        # Estilos para o conteúdo das células (permitem quebra automática de linha)
        celula_style = ParagraphStyle(
            'CelulaStyle',
            parent=styles['Normal'],
            fontSize=10,
            leading=12
        )
        
        cabecalho_style = ParagraphStyle(
            'CabecalhoStyle',
            parent=styles['Normal'],
            fontSize=11,
            fontName="Helvetica-Bold",
            textColor=colors.whitesmoke,
            leading=14
        )

        # 4. Construção dos dados da tabela utilizando Paragraphs
        dados = [[
            Paragraph("Cód", cabecalho_style),
            Paragraph("Nome", cabecalho_style),
            Paragraph("Telefone", cabecalho_style),
            Paragraph("Endereço", cabecalho_style)
        ]]

        for cliente in clientes:
            codigo, nome, telefone, endereco = cliente
            dados.append([
                Paragraph(str(codigo), celula_style),
                Paragraph(str(nome), celula_style),
                Paragraph(str(telefone), celula_style),
                Paragraph(str(endereco), celula_style)
            ])

        # 5. Definir larguras fixas para cada coluna (totalizando a largura útil da página)
        # Larguras: Cód (50), Nome (150), Telefone (120), Endereço (230) = 550 pixels
        tabela = Table(dados, colWidths=[50, 150, 120, 230])
        
        # 6. Estilizar a tabela (cores, linhas e alinhamentos)
        tabela.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2196f3')), # Fundo azul no cabeçalho
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey), # Grade cinza separando as células
        ]))

        elementos.append(tabela)

        # 7. Construir e salvar o arquivo PDF automaticamente
        doc.build(elementos)
        print("\033[032mRelatório gerado com sucesso!\033[0m")
        
        # Abre o PDF automaticamente para visualizar
        webbrowser.open(nome_pdf)