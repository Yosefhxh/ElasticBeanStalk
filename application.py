from flask import Flask, render_template, request, jsonify

# CAMBIO: La variable de Flask ahora se llama 'application'
application = Flask(__name__)

# Ruta principal
# CAMBIO: El decorador ahora usa 'application'
@application.route('/')
def index():
    """Renderiza la página principal"""
    return render_template('index.html')

# Ruta para obtener datos (ejemplo de API)
# CAMBIO: El decorador ahora usa 'application'
@application.route('/api/data', methods=['GET'])
def get_data():
    """Retorna datos en formato JSON"""
    data = {
        'message': 'Bienvenido a Flask',
        'status': 'success'
    }
    return jsonify(data)

# Ruta para procesar datos (ejemplo POST)
# CAMBIO: El decorador ahora usa 'application'
@application.route('/api/process', methods=['POST'])
def process_data():
    """Procesa datos enviados por POST"""
    data = request.get_json()
    
    # Procesar los datos
    result = {
        'received': data,
        'status': 'processed'
    }
    
    return jsonify(result)

# Ruta con parámetro dinámico
# CAMBIO: El decorador ahora usa 'application'
@application.route('/user/<name>')
def greet_user(name):
    """Saluda a un usuario por su nombre"""
    return f'¡Hola, {name}!'

# Manejo de errores
# CAMBIO: El decorador ahora usa 'application'
@application.errorhandler(404)
def not_found(error):
    """Maneja errores 404"""
    return jsonify({'error': 'Ruta no encontrada'}), 404

# CAMBIO: El decorador ahora usa 'application'
@application.errorhandler(500)
def internal_error(error):
    """Maneja errores 500"""
    return jsonify({'error': 'Error interno del servidor'}), 500

if __name__ == '__main__':
    # CAMBIO: Se ejecuta 'application'
    application.run(debug=True)