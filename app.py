from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/sumar', methods=['GET'])
def sumar():
    # Obtiene los números de la URL (ej: /sumar?a=5&b=10)
    a = request.args.get('a', default=0, type=float)
    b = request.args.get('b', default=0, type=float)
    resultado = a + b
    return jsonify({"operacion": "suma", "a": a, "b": b, "resultado": resultado})

if __name__ == '__main__':
    # Escuchando en 0.0.0.0 para que Docker lo exponga correctamente
    app.run(host='0.0.0.0', port=5000)
