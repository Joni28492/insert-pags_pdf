from pypdf import PdfReader, PdfWriter


reader = PdfReader('mudanzas.pdf')
writer = PdfWriter(reader)
fields = reader.get_fields()


# identificar los campos
# for field_name, field_data in fields.items():
#     print(f"Campo: {field_name}")

data_dict = {
    'Sujeto pasivo a efectos de tasas': 'Joni',
    'NIFNIECIF': '123456789A',
    'Dirección a efectos de notificación': 'Calle inventada',
    'Código postal': '57240',
    'Municipio': 'pingulandia',
    'Teléfonos': '+3066666666',
}

# rellenar los campos {nombre_campo: valor}
writer.update_page_form_field_values(
    writer.pages[0], data_dict
)


# guardar

with open('mudanzas_editado.pdf', "wb") as f:
    writer.write(f)
