from flask import Flask, render_template
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from grafice import read_data, create_plots

app = Flask(__name__)

@app.route("/")
def index():
    df = read_data()
    g1, g2, g3 = create_plots(df)
    g1.get_figure().savefig("static/grafic1.png")
    g2.get_figure().savefig("static/grafic2.png")
    g3.get_figure().savefig("static/grafic3.png")
    plt.close("all")
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug = True)