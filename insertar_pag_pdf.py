import os
from pypdf import PdfReader, PdfWriter

# todo convertir en clase para diferenciar los 2 metodos con la sobrecarga


def insertar_paginas(pdf_base='', pdf_nuevo='', paginas_a_sustituir=[]):
    reader_base = PdfReader(pdf_base.strip())
    reader_actualizacion = PdfReader(pdf_nuevo.strip())

    pdf_salida = pdf_base[:-4]+'_actualizacion.pdf'

    writer = PdfWriter()

    contador_actualizacion = 0

    for i, pagina in enumerate(reader_base.pages):
        if i in paginas_a_sustituir:
            writer.add_page(reader_actualizacion.pages[contador_actualizacion])
            contador_actualizacion += 1

        else:
            writer.add_page(pagina)

    with open(os.path.join('actualizados', pdf_salida), "wb") as f:
        writer.write(f)

    print(f"PDF Guardado como: {pdf_base}")


def agregar_final(pdf_base='', pdf_nuevo=''):
    reader_base = PdfReader(pdf_base.strip())
    reader_actualizacion = PdfReader(pdf_nuevo.strip())

    pdf_salida = pdf_base[:-4]+'_actualizacion.pdf'

    writer = PdfWriter()

    # no lo agregamos los unimos
    merger = PdfWriter()
    for pdf in [reader_base, reader_actualizacion]:
        merger.append(pdf)

    with open(os.path.join('actualizados', pdf_salida), "wb") as f:
        merger.write(f)

    print(f"PDF Guardado como: {pdf_base}")


# todo pendiente convertir en objeto para pasarlo inline
data = [
    ['TEMA 1-5 PLASTURIAS.pdf', 'pag 20 - TEMA 1-5 PLASTURIAS.pdf', [20]],
    ['TEMA 2-8 PLASTURIAS.pdf', 'Pag 40-42 - TEMA 2-8 PLASTURIAS'],
    ['TEMA 3-3 PLASTURIAS.pdf', 'Pags 4 y 5 - TEMA 3-3 PLASTURIAS.pdf', [4, 5]],
    ['TEMA 3-5 PLASTURIAS.pdf', 'Pag 4 - TEMA 3-5 PLASTURIAS.pdf', [4]],

]
# ['TEMA 1-4 PLASTURIAS.pdf',
#     'pags añadidas a TEMA 1- 4 PLASTURIAS (se incluye Titulo I - EEAA).pdf', [5, 6]],

# TODO HACER QUE FUNCIONE CON ESTA VERSION
# data = [
#     {
#         "pdf_base": 'TEMA 4-2 PLASTURIAS.pdf',
#         "pdf_nuevo": 'actualizacion pags 4 y 19 - TEMA 4-2 PLASTURIAS.pdf',
#         'paginas_a_sustituir': [4, 19]
#     },
#     {
#         "pdf_base": 'TEMA 4-5 PLASTURIAS.pdf',
#         "pdf_nuevo": 'actualizacion pags 5 y 6 - TEMA 4-5 PLASTURIAS.pdf',
#         'paginas_a_sustituir': [5, 6]
#     },
# ]


# for file in data:
#     """en formato array"""
#     insertar_paginas(file[0], file[1], file[2])


agregar_final('TEMA 2-8 PLASTURIAS.pdf', 'Pag 40-42 - TEMA 2-8 PLASTURIAS.pdf')

# pdfs = [pdf for pdf in os.listdir('.') if pdf.endswith('.pdf')]

# for pdf in pdfs:
#     print(pdf)


# ### Insercion paginas fuera funcion
# # Archivos
# pdf_base = "TEMA 4-7 PLASTURIAS.pdf"
# pdf_nuevo = "pag 4, 7 y 8 - TEMA 4-7 PLASTURIAS.pdf"
# pdf_salida = "TEMA 4-7 PLASTURIAS_actualizado.pdf"

# # cargar PDFS
# reader_base = PdfReader(pdf_base)
# reader_actualizacion = PdfReader(pdf_nuevo)

# writer = PdfWriter()

# # pagina a insertar, comienzan en 0, tener en cuenta cuando nos indican la pagina en el pdf si cuentan la portada
# # pagina_a_sustituir = 4
# pagina_a_sustituir = [4, 7, 8]


# contador_actualizacion = 0

# for i, pagina in enumerate(reader_base.pages):
#     if i in pagina_a_sustituir:
#         writer.add_page(reader_actualizacion.pages[contador_actualizacion])
#         contador_actualizacion += 1

#     else:
#         writer.add_page(pagina)

# with open(pdf_salida, "wb") as f:
#     writer.write(f)


# print(f"PDF Guardado como: {pdf_salida}")
