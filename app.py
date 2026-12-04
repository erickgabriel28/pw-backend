from flask import Flask, render_template

app = Flask(__name__)

@app.route("/turma")
def turma():
    alunos = ["Ana", "Bruno", "Carlos", "Diana", "Paulo"]
    info = {
        "curso": "Programação web",
        "turno": "Manha",
        "total": len(alunos)
    }
    return render_template("Turma.html", alunos=alunos, info=info)
    
if __name__ == "__main__":
    app.run(debug=True)

