from flask import Flask, render_template, request

app = Flask(__name__)

def classificar_pagador(percentual):
    if percentual < 5:
        return ("Mão de Vaca", "danger", "🤏")
    elif percentual <= 15:
        return ("Legal", "warning", "👍")
    else:
        return ("Generoso", "success", "🤩")

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    erro = None

    if request.method == "POST":
        try:
            conta = float(request.form["conta"].replace(",", "."))
            pessoas = int(request.form["pessoas"])
            percentual = float(request.form["percentual"].replace(",", "."))

            if conta <= 0 or pessoas <= 0 or percentual < 0:
                erro = "Por favor, insira valores válidos e positivos."
            else:
                gorjeta = conta * (percentual / 100)
                total_com_gorjeta = conta + gorjeta
                por_pessoa = total_com_gorjeta / pessoas
                classificacao, badge, emoji = classificar_pagador(percentual)

                resultado = {
                    "conta": f"{conta:.2f}",
                    "percentual": f"{percentual:.1f}",
                    "gorjeta": f"{gorjeta:.2f}",
                    "total": f"{total_com_gorjeta:.2f}",
                    "pessoas": pessoas,
                    "por_pessoa": f"{por_pessoa:.2f}",
                    "classificacao": classificacao,
                    "badge": badge,
                    "emoji": emoji,
                }
        except (ValueError, ZeroDivisionError):
            erro = "Entrada inválida. Verifique os campos e tente novamente."

    return render_template("index.html", resultado=resultado, erro=erro)

if __name__ == "__main__":
    app.run(debug=True)