from flask import Flask

app = Flask(__name__)

menu = """
<nav>
    <a href="/">Inicio</a> |
    <a href="/sobre">Sobre</a> |
    <a href="/contato">Contato</a>
</nav>
<br>
"""

@app.route("/")
def inicio():
    return menu + "<h1>Página inicial!</h1><p>Bem-vindo(a) ao meu site</"

@appr.route("/sobre")
def sobre():
    return menu + "<h1>Sobre</h1><p>Site feito com python e Flask</p>"

@app.route("/contato")
def contato():
    return menu + (
        "<h1>Contato</h1>"
        "<p>Email: contato@meusite.com</p>"
        "<p>Tel: (51) 99999-9999</p>"
    )

if  __name__ == "__main__":
    app.run(debug=True)