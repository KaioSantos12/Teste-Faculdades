from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    resultado = ""  # variável para mostrar o resultado
    if request.method == "POST":
        nome = request.form.get("nome")
        n1 = float(request.form.get("n1"))
        n2 = float(request.form.get("n2"))
        n3 = request.form.get("n3")

        media = (n1 + 2 * n2) / 3

        if media >= 7:
            resultado = f"✅ {nome} foi aprovado direto! Média = {media:.2f}"
        elif media >= 5:
            if n3:
                n3 = float(n3)
                if n3 >= 6:
                    resultado = f"✅ {nome} aprovado na recuperação! Média final = {n3:.2f}"
                else:
                    resultado = f"❌ {nome} reprovado na recuperação! Média final = {n3:.2f}"
            else:
                resultado = f"⚠️ {nome} está de recuperação! Informe a nota da recuperação."
        else:
            resultado = f"❌ {nome} reprovado direto! Média = {media:.2f}"

    return render_template("index.html", resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)
