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

Con "sns.catplot()" puedes ajustar la forma del gráfico utilizando el argumento "kind".
''')

# Cargar el Dataset "tips"
df = sns.load_dataset('tips')

# Gráfico de barras con Catplot
sns.catplot(x="day",y="total_bill",kind="bar",data=df)
plt.title("Total de la Cuenta Promedio por día")
plt.show()