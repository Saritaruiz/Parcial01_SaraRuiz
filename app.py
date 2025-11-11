from flask import Flask, jsonify
import math

app = Flask(__name__)

@app.route('/factorial/<int:numero>')
def calcular_factorial(numero):
    factorial = math.factorial(numero)
    etiqueta = "par" if numero % 2 == 0 else "impar"
    
    return jsonify({
        "numero": numero,
        "factorial": factorial,
        "etiqueta": etiqueta
    })

if __name__ == '__main__':
    app.run(debug=True)
