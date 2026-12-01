from openpyxl import Workbook, load_workbook
from datetime import date

# el data only si lo ponemos en false nos da referencia a las formulas
wb = load_workbook('Plantilla_nominas.xlsx', read_only=False, data_only=True)

# SELECCIONAR HOJA POR NOMBRE
hoja_gasolina = wb["GASOLINA"]
hoja_nominas = wb["NOMINAS"]

# leer valores de celdas
# print(hoja_gasolina['A1'].value)
# print(hoja_nominas['A1'].value)


print(hoja_gasolina.tables.keys())  # toda la tabla
# print(hoja_gasolina.tables.get('Gasolina'))  # toda la tabla

for row in hoja_gasolina.iter_rows(min_row=0, min_col=1, max_col=5, values_only=True):
    print(f"fecha {row[0]}", end=" ")
    print(f"litros {row[1]}", end=" ")
    print(f"precio/litros {row[2]}", end=" ")
    print(f"ticket {row[3]}", end=" ")
    print(f"pagado {row[4]}", end="\n")


# insertar nueva fila en gasolina
# hoja_gasolina.append([date(2026, 3, 31), 5, 3.2, "si"])
print(hoja_gasolina.max_row)  # ultima fila de la tabla = totales
# hoja_gasolina.insert_rows(hoja_gasolina.max_row, 10)

nueva_fila = ["02-04-2026", 10, 5.3, "no"]
hoja_gasolina.append(nueva_fila)
wb.save('Plantilla_nominas.xlsx')


def crear_excel_basico():
    wb = Workbook()
    ws = wb.active

    ws['A1'] = "Hola"
    ws['B1'] = "Mundo"

    wb.save('archivo.xlsx')
