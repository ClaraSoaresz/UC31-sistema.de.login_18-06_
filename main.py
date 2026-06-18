from flask import Flask, render_template, request, redirect, session, url_for

app = Flask(__name__)

app.secret_key = "biblioteca123"

USUARIO = "aluno"
SENHA = "1234"


@app.route("/")
def inicio():
    livros = [
        "Dom Casmurro",
        "O Pequeno Príncipe",
        "Harry Potter",
        "Capitães da Areia",
        "A Revolução dos Bichos"
    ]
    return render_template("index.html", livros=livros)


@app.route("/login", methods=["GET", "POST"])
def login():
    erro = None

    if request.method == "POST":
        usuario = request.form["usuario"]
        senha = request.form["senha"]

        if usuario == USUARIO and senha == SENHA:
            session["usuario"] = usuario
            return redirect(url_for("dashboard"))
        else:
            erro = "Usuário ou senha inválidos."

    return render_template("login.html", erro=erro)


@app.route("/dashboard")
def dashboard():
    if "usuario" not in session:
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        usuario=session["usuario"]
    )


@app.route("/logout")
def logout():
    session.pop("usuario", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)