import seaborn as sns
import matplotlib.pyplot as plt

print('''
Vamos a moficiar el control de aspecto en nuestros gráficos en Seaborn.
La Librería "Seaborn" para Python nos permite modificar el tamaño, la forma, la orientación de nuestros 
gráficos para controlar diversos aspectos y generar gráficos qué se adecúen a las necesidades epecíficas 
de visualización.
La Librería "Seaborn" es una librería que está basada en la librería "matplotlib" así que vamos a utilizar 
muchas funciones de "matplotlib" para personalizar nuestros gráficos y hacerlos que sean más intuitivos y 
más atractivos.

Puedes cambiar la orientación de los gráficos de barras de vertical a horizontal.
''')

# Cargar el Dataset "tips"
df = sns.load_dataset('tips')

# Gráfico de barras verticales
plt.figure(figsize=(10,6))
sns.barplot(x="day",y="total_bill",data=df)
plt.title("Total de la Cuenta Promedio por día")
plt.show()

# Gráfico de barras horizontal
plt.figure(figsize=(10,6))
sns.barplot(x="total_bill",y="day",data=df)
plt.title("Total de la Cuenta Promedio por Día")
plt.show()