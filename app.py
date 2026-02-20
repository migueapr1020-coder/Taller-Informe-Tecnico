from flask import Flask, render_template, request

app = Flask(__name__)

# Base de datos simulada en memoria
datos_clientes = []

@app.route('/')
def inicio():
    return "<h1>Sistema de Información V1.0 - En Línea</h1>"

@app.route('/registro', methods=['POST'])
def registrar():
    # Lógica para procesar requerimientos del cliente
    usuario = request.form.get('nombre')
    datos_clientes.append(usuario)
    return f"Usuario {usuario} registrado con éxito."

if __name__ == '__main__':
    app.run(debug=True)