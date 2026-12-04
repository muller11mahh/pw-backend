from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template(
        "index.html",
        titulo="Meu site incrivel",
        mensagem="Bem-vindo(a)",
        clima="Ensolarado",
        autor="mah"
    )

if __name__ == "__main__":
    app.run(debug=True)