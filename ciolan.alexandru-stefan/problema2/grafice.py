import pandas as pd
import matplotlib.pyplot as plt

X = len("Alexandru-Stefan")
Y = len("Ciolan")

def read_data():
    return pd.read_csv("data.csv")

def create_plots(df):
    grafic1 = df.plot(title = "Toate valorile")

    primele_X = df.head(X)[["Durata", "Puls", "Calorii"]]
    grafic2 = primele_X.plot(title = f"Primele {X} valori")
    
    ultimele_Y = df.tail(Y)[["Durata", "Puls"]]
    grafic3 = ultimele_Y.plot(title = f"Ultimele {Y} valori", color = ["orange", "blue"], marker = ".")

    return grafic1, grafic2, grafic3

if __name__ == "__main__":
    df = read_data()
    create_plots(df)
    plt.show()