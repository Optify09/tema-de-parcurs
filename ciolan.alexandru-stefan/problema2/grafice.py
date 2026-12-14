import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

X = len("Alexandru-Stefan")
Y = len("Ciolan")

grafic1 = df.plot(title = "Toate valorile")
plt.show()

primele_X = df.head(X)[["Durata", "Puls", "Calorii"]]
grafic2 = primele_X.plot(title = f"Primele {X} valori")
plt.show()

ultimele_Y = df.tail(Y)[["Durata", "Puls"]]
grafic3 = ultimele_Y.plot(title = f"Ultimele {Y} valori", color = ["orange", "blue"], marker = ".")
plt.show()