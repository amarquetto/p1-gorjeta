from flask import Flask, render_template, request

app = Flask(__name__)

def classconsumo(consumo):
    if consumo < 8:
        return "Beberrão"
    elif consumo <= 15:
        return "Padrão"
    elif consumo <= 18:
        return "Economico"
    else:
        return "Super Economico"

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    erro = None

    if request.method == "POST":
        try:
            preco_litro = float(request.form["preco_litro"].replace(",", "."))
            distancia = float(request.form["distancia"].replace(",", "."))
            consumo = float(request.form["consumo"].replace(",", "."))

            if preco_litro <= 0 or distancia <= 0 or consumo <= 0:
                erro = "Por favor, insira valores válidos e positivos."

            else:
                classificacao = classconsumo(consumo)
                litros_necessarios = ( distancia / consumo ) 
                custo_total = ((distancia / consumo) * preco_litro)
                custo_km = (((distancia / consumo) * preco_litro) / distancia)
                
            
            resultado =  {  
            
            "litros_necessarios": f"{litros_necessarios:.2f}",
            "custo_total": f"{custo_total:.2f}",
            "custo_km": f"{custo_km:.2f}",
            "classificacao": classificacao
            }

        except (ValueError, ZeroDivisionError):
            erro = "Entrada inválida. Verifique os campos e tente novamente."

    return render_template("index.html", resultado=resultado, erro=erro)

if __name__ == "__main__":
    app.run(debug=True)