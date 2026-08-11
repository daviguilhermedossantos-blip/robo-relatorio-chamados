import openpyxl

planilha = openpyxl.load_workbook("chamados_ficticios.xlsx")
aba = planilha.active

contagem = {"Aberto": 0, "Em andamento": 0, "Fechado": 0}

for linha in aba.iter_rows(min_row=2, values_only=True):
    status = linha[2]
    contagem[status] = contagem[status] + 1

print(contagem)
