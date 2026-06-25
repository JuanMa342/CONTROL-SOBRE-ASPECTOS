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

El argumento "hue" te permite añadir una dimensión adicional al gráfico, lo cuál puede cambiar la orientación 
visual.
''')

# Cargar el Dataset "tips"
df = sns.load_dataset('tips')

# Creación del Gráfico
plt.figure(figsize=(10,6))
sns.scatterplot(x="total_bill",y="tip",hue="day",style="day",data=df)
plt.title("Propina vs Total de la Cuenta por Día")
plt.show()