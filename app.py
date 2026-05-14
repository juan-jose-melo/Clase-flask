from flask import Flask, render_template


app = Flask(__name__)


@app.route("/")
def inicio():

    return render_template("index.html")




@app.route("/Hola")
def Hola():

    return render_template("Hola.html")






@app.route("/Contact")
def contact():

    return render_template("Contact.html")






@app.route("/Adios")
def Adios():

    return render_template("Adios.html")





@app.route("/Trabajo")
def Trabajo():

    return render_template("Trabajo.html")



if __name__ == "__main__":

    app.run(debug=True)