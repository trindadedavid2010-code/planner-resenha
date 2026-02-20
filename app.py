from flask import Flask, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html lang=\"pt-br\">
<head>
<meta charset=\"UTF-8\">
<meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">
<title>planner 1º ano</title>
<link href=\"https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap\" rel=\"stylesheet\">
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Poppins',sans-serif;background:linear-gradient(135deg,#0f172a,#020617);color:#e2e8f0;padding:40px}
.container{max-width:1000px;margin:auto}
h1{text-align:center;margin-bottom:30px;color:#38bdf8}
.card{background:rgba(30,41,59,0.6);backdrop-filter:blur(12px);padding:25px;border-radius:20px;margin-bottom:20px;box-shadow:0 0 20px rgba(0,0,0,0.4);transition:0.3s}
.card:hover{transform:scale(1.01)}
h2{color:#22d3ee;margin-bottom:10px}
button{padding:10px 15px;border:none;border-radius:12px;background:linear-gradient(45deg,#22c55e,#4ade80);color:white;margin:5px;cursor:pointer;transition:0.3s}
button:hover{transform:scale(1.1)}
.progress{background:#1e293b;border-radius:20px;height:25px;width:100%;overflow:hidden;margin-top:15px}
.bar{background:linear-gradient(90deg,#22c55e,#4ade80);height:25px;width:0%;transition:0.4s}
input[type=checkbox]{transform:scale(1.2);margin-right:10px}
.xpBox{font-size:22px;margin-bottom:10px}
</style>
</head>
<body>
<div class=\"container\">
<h1>planner 1º ano ensino médio</h1>
<div class=\"card\">
<div class=\"xpBox\">xp atual: <span id=\"xp\">0</span></div>
<button onclick=\"addXP(10)\">+10xp (25min)</button>
<button onclick=\"addXP(20)\">+20xp (exercicios)</button>
<button onclick=\"addXP(30)\">+30xp (revisão)</button>
<button onclick=\"addXP(50)\">+50xp (simulado)</button>
<div class=\"progress\"><div class=\"bar\" id=\"bar\"></div></div>
</div>

<div class=\"card\"><h2>fevereiro</h2>
<label><input type=\"checkbox\"> expressões algébricas</label><br>
<label><input type=\"checkbox\"> equação 1º grau</label><br>
<label><input type=\"checkbox\"> funções da linguagem</label><br>
<label><input type=\"checkbox\"> interpretação de texto</label>
</div>

<div class=\"card\"><h2>março</h2>
<label><input type=\"checkbox\"> plano cartesiano</label><br>
<label><input type=\"checkbox\"> sistemas lineares</label><br>
<label><input type=\"checkbox\"> citologia</label><br>
<label><input type=\"checkbox\"> membrana plasmática</label>
</div>

<div class=\"card\"><h2>abril</h2>
<label><input type=\"checkbox\"> cinemática</label><br>
<label><input type=\"checkbox\"> velocidade média</label><br>
<label><input type=\"checkbox\"> modelos atômicos</label>
</div>

<div class=\"card\"><h2>maio</h2>
<label><input type=\"checkbox\"> muv</label><br>
<label><input type=\"checkbox\"> queda livre</label><br>
<label><input type=\"checkbox\"> tabela periódica</label><br>
<label><input type=\"checkbox\"> ligações químicas</label>
</div>

<div class=\"card\"><h2>junho</h2>
<label><input type=\"checkbox\"> estrutura da terra</label><br>
<label><input type=\"checkbox\"> tectonismo</label><br>
<label><input type=\"checkbox\"> sócrates</label><br>
<label><input type=\"checkbox\"> platão</label>
</div>

<div class=\"card\"><h2>julho</h2>
<label><input type=\"checkbox\"> relevo</label><br>
<label><input type=\"checkbox\"> clima</label><br>
<label><input type=\"checkbox\"> aristóteles</label><br>
<label><input type=\"checkbox\"> ética</label>
</div>

<div class=\"card\"><h2>agosto</h2>
<label><input type=\"checkbox\"> função do 1º grau</label><br>
<label><input type=\"checkbox\"> leis de newton</label><br>
<label><input type=\"checkbox\"> reações químicas</label>
</div>

<div class=\"card\"><h2>setembro</h2>
<label><input type=\"checkbox\"> metabolismo</label><br>
<label><input type=\"checkbox\"> roma antiga</label><br>
<label><input type=\"checkbox\"> globalização</label>
</div>

<div class=\"card\"><h2>outubro</h2>
<label><input type=\"checkbox\"> revisão matemática</label><br>
<label><input type=\"checkbox\"> revisão português</label><br>
<label><input type=\"checkbox\"> revisão biologia</label><br>
<label><input type=\"checkbox\"> revisão física</label><br>
<label><input type=\"checkbox\"> revisão química</label>
</div>

<div class=\"card\"><h2>novembro</h2>
<label><input type=\"checkbox\"> simulado 1</label><br>
<label><input type=\"checkbox\"> simulado 2</label><br>
<label><input type=\"checkbox\"> simulado 3</label>
</div>

</div>

<script>
let xp = localStorage.getItem(\"xp\") || 0;
document.getElementById(\"xp\").innerText = xp;
updateBar();

function addXP(v){
 xp = parseInt(xp) + v;
 localStorage.setItem(\"xp\", xp);
 document.getElementById(\"xp\").innerText = xp;
 updateBar();
}

function updateBar(){
 let perc = (xp/4000)*100;
 if(perc>100) perc=100;
 document.getElementById(\"bar\").style.width = perc+\"%\";
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

if __name__ == "__main__":
    app.run(debug=True)
