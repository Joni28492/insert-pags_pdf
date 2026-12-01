import pandas as pd


df_gasolina = pd.read_excel("Plantilla_nominas.xlsx", sheet_name="GASOLINA")

# print(df_gasolina.head())
# print(df_gasolina.tail())


df_gasolina.loc[len(df_gasolina)] = ["02-04-2026", 10, 5.3, "no", "aaaa"]

df_gasolina.to_excel("Plantilla_nominas.xlsx",
                     sheet_name="GASOLINA")
