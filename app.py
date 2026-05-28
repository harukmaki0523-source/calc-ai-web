from flask import Flask, request, jsonify, render_template_string
import sympy as sp
import re

app = Flask(__name__)

HTML = """
<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>Calc-AI Web</title>
</head>
<body>
<h2>Calc-AI Web</h2>
<form method="post">
<textarea name="question" rows="4" cols="50"
placeholder="例：xとyがあり、x=3のとき2x+yを求めよ"></textarea><br>
<button type="submit">解く</button>
</form>
{% if result %}
<hr>
<h3>結果</h3>
<p>{{ result }}</p>
{% endif %}
</body>
</html>
"""

def japanese_to_math(text):
    text = text.replace("＋", "+").replace("−", "-").replace("×", "*").replace("÷", "/")
    text = re.sub(r"(\d)([a-zA-Z])", r"\1*\2", text)
    return text

def solve_expression(text):
    expr = japanese_to_math(text)
    x, y = sp.symbols("x y")

    if "=" in expr:
        left, right = expr.split("=")
        result = sp.solve(sp.sympify(left) - sp.sympify(right))
        return f"解：{result}"
    else:
        result = sp.sympify(expr)
        return f"答え：{result}"

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    if request.method == "POST":
        q = request.form.get("question", "")
        try:
            result = solve_expression(q)
        except Exception as e:
            result = f"エラー：{e}"
    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(debug=True)