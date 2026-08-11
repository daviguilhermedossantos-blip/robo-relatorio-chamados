import openpyxl
from email.mime.text import MIMEText

# 1. Ler a planilha
planilha = openpyxl.load_workbook("chamados_ficticios.xlsx")
aba = planilha.active

# 2. Contar os chamados por status
contagem = {"Aberto": 0, "Em andamento": 0, "Fechado": 0}

for linha in aba.iter_rows(min_row=2, values_only=True):
    status = linha[2]
    contagem[status] = contagem[status] + 1

# 3. Montar o corpo do e-mail com o resumo
corpo = "Relatório de chamados:\n\n"
corpo += "Aberto: " + str(contagem["Aberto"]) + "\n"
corpo += "Em andamento: " + str(contagem["Em andamento"]) + "\n"
corpo += "Fechado: " + str(contagem["Fechado"])

remetente = "davi.santos@abiackel.com.br"
mensagem = MIMEText(corpo)
mensagem["Subject"] = "Relatório Automático de Chamados"
mensagem["From"] = remetente
mensagem["To"] = remetente

# 4. Simular o envio
print("=== SIMULANDO ENVIO DE E-MAIL ===")
print("De:", mensagem["From"])
print("Para:", mensagem["To"])
print("Assunto:", mensagem["Subject"])
print("Corpo:")
print(corpo)
print("=== E-mail 'enviado' com sucesso (simulação) ===")
