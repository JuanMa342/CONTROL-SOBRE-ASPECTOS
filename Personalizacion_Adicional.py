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

Puedes añadir títulos, etiquetas y leyendas para hacer los gráficos más informativos.
''')

# Cargar el Dataset "tips"
df = sns.load_dataset('tips')

# Creación del gráfico
plt.figure(figsize=(10,6))
sns.scatterplot(x="total_bill",y="tip",hue="day",style="day",data=df)
plt.title("Propina vs Total de la Cuenta")
plt.xlabel("Total de la Cuenta ($)")
plt.ylabel("Propina ($)")
plt.legend(title="Día")
plt.show()