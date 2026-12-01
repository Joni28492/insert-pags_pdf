import openpyxl


excel_book = openpyxl.Workbook()

# creamos una hoja
sheet = excel_book.active
sheet.title = "nombre_hoja"

data = [
    ("Name", "Age", "Company"),
    ("Jhon", 21, "Facebook"),
    ("Hannah", 21, "Appel"),
    ("camila", 27, "Toyota"),
    ("Steven", 32, "google")
]


for index, row in enumerate(data):
    sheet[f'A{index + 1}'] = row[0]
    sheet[f'B{index + 1}'] = row[1]
    sheet[f'C{index + 1}'] = row[2]


excel_book.save("my_excel_file.xlsx")
