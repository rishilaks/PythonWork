from flask import Flask, jsonify, render_template, request
import ast
import operator

app = Flask(__name__)

ALLOWED_BINOPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}

ALLOWED_UNARYOPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def safe_eval(node):
    if isinstance(node, ast.Expression):
        return safe_eval(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in ALLOWED_BINOPS:
        left = safe_eval(node.left)
        right = safe_eval(node.right)
        return ALLOWED_BINOPS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in ALLOWED_UNARYOPS:
        operand = safe_eval(node.operand)
        return ALLOWED_UNARYOPS[type(node.op)](operand)
    raise ValueError("Unsupported expression")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json(silent=True) or {}
    expression = (data.get("expression") or "").strip()

    if not expression:
        return jsonify({"error": "Please enter an expression."}), 400

    try:
        tree = ast.parse(expression, mode="eval")
        result = safe_eval(tree)
        return jsonify({"result": result})
    except (SyntaxError, ValueError, ZeroDivisionError, TypeError):
        return jsonify({"error": "Invalid expression."}), 400


if __name__ == "__main__":
    app.run(debug=True)
