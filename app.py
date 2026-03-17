from flask import Flask, request, jsonify

app = Flask(__name__)

# Base de datos simulada
tareas = [
    {"id": 1, "titulo": "Estudiar Python", "descripcion": "Repasar Flask", "estado": "pendiente"}
]

# 1. CONSULTAR TODAS LAS TAREAS (GET)
@app.route('/tareas', methods=['GET'])
def obtener_tareas():
    return jsonify(tareas)

# 2. CREAR UNA NUEVA TAREA (POST)
@app.route('/tareas', methods=['POST'])
def crear_tarea():
    datos = request.get_json()
    nueva_tarea = {
        "id": len(tareas) + 1,
        "titulo": datos['titulo'],
        "descripcion": datos['descripcion'],
        "estado": datos.get('estado', 'pendiente')
    }
    tareas.append(nueva_tarea)
    return jsonify(nueva_tarea), 201

# 3. ACTUALIZAR UNA TAREA (PUT)
@app.route('/tareas/<int:id>', methods=['PUT'])
def actualizar_tarea(id):
    datos = request.get_json()
    for tarea in tareas:
        if tarea['id'] == id:
            tarea['titulo'] = datos.get('titulo', tarea['titulo'])
            tarea['descripcion'] = datos.get('descripcion', tarea['descripcion'])
            tarea['estado'] = datos.get('estado', tarea['estado'])
            return jsonify(tarea)
    return jsonify({"error": "Tarea no encontrada"}), 404

# 4. ELIMINAR UNA TAREA (DELETE)
@app.route('/tareas/<int:id>', methods=['DELETE'])
def eliminar_tarea(id):
    global tareas
    tareas = [t for t in tareas if t['id'] != id]
    return jsonify({"mensaje": "Tarea eliminada correctamente"}), 200

if __name__ == '__main__':
    app.run(debug=True)