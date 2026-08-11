import smtplib
import getpass
from email.mime.text import MIMEText

remetente = "davi.santos@abiackel.com.br"

corpo = "Relatório de chamados:\n\nAberto: 2\nEm andamento: 1\nFechado: 2"
mensagem = MIMEText(corpo)
mensagem["Subject"] = "Relatório Automático de Chamados"
mensagem["From"] = remetente
mensagem["To"] = remetente

print("=== SIMULANDO ENVIO DE E-MAIL ===")
print("De:", mensagem["From"])
print("Para:", mensagem["To"])
print("Assunto:", mensagem["Subject"])
print("Corpo:")
print(corpo)
print("=== E-mail 'enviado' com sucesso (simulação) ===")
