from openpyxl import load_workbook

fichier = r'C:\Users\SIMPLON\Desktop\inventaire.xlsx'

wb = load_workbook(fichier)
print("📋 Liste des onglets dans ton fichier :")
for sheet in wb.sheetnames:
    print(f"   - {sheet}")
wb.close()