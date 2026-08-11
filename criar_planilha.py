import openpyxl
planilha = openpyxl.Workbook()
aba = planilha.active
aba.append(["Chamado", "Setor", "Status", "Data"])
aba.append(["1001", "TI", "Aberto", "01/08/2026"])
aba.append(["1002", "Financeiro", "Fechado", "02/08/2026"])
aba.append(["1003", "TI", "Em andamento", "03/08/2026"])
aba.append(["1004", "RH", "Fechado", "04/08/2026"])
aba.append(["1005", "TI", "Aberto", "05/08/2026"])
planilha.save("chamados_ficticios.xlsx")
