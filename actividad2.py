import pandas as pd


# Lee el archivo CSV
df = pd.read_csv('titanic.csv')
# muestra las primeras filas del DataFrame
df.head()
# Observa las primeras líneas
print(df.head())
# Descripción estadística del DF
df.describe()
# Con manera de texto
print(df.describe)