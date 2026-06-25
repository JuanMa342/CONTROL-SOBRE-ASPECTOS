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

La librería Seaborn se basa en la librería Matplotlib para la creación de gráficos, así que podemos utilizar 
funciones de Matplotlib para ajustar el tamaño del gráfico.
''')

# Cargar el Dataset "tips"
df = sns.load_dataset('tips')

# Gráfico Personalizado
plt.figure(figsize=(8,5)) # Tamaño del gráfico: 10x6 pulgadas
sns.scatterplot(x="total_bill",y="tip",data=df)
plt.title("Propina vs Total de la Cuenta")
plt.show()