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

Si deseas ajustar el tamaño de todos los gráficos que generas con Seaborn, puedes usar la función 
"seaborn.set()".
''')

# Cargar el Dataset "tips"
df = sns.load_dataset('tips')

# Cargar el Dataset "tips"
sns.set(rc={"figure.figsize":(12,8)}) # Tamaño Global del gráfico: 12x8 pulgadas
sns.scatterplot(x="total_bill",y="tip",data=df)
plt.title("Propina vs Total de la Cuenta")
plt.show()