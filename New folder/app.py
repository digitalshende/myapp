from flask import Flask, render_template, request, jsonify
from datetime import datetime
import json

app = Flask(__name__)

# Sample data storage (in production, use a database)
tasks = []
notes = []

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/api/tasks', methods=['GET', 'POST'])
def manage_tasks():
    """Get all tasks or create a new task"""
    if request.method == 'POST':
        data = request.json
        task = {
            'id': len(tasks) + 1,
            'title': data.get('title'),
            'description': data.get('description'),
            'priority': data.get('priority', 'medium'),
            'completed': False,
            'created_at': datetime.now().isoformat()
        }
        tasks.append(task)
        return jsonify(task), 201
    
    return jsonify(tasks), 200

@app.route('/api/tasks/<int:task_id>', methods=['GET', 'PUT', 'DELETE'])
def task_detail(task_id):
    """Get, update, or delete a specific task"""
    task = next((t for t in tasks if t['id'] == task_id), None)
    
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    
    if request.method == 'GET':
        return jsonify(task), 200
    
    elif request.method == 'PUT':
        data = request.json
        task.update(data)
        return jsonify(task), 200
    
    elif request.method == 'DELETE':
        tasks.remove(task)
        return jsonify({'message': 'Task deleted'}), 200

@app.route('/api/notes', methods=['GET', 'POST'])
def manage_notes():
    """Get all notes or create a new note"""
    if request.method == 'POST':
        data = request.json
        note = {
            'id': len(notes) + 1,
            'title': data.get('title'),
            'content': data.get('content'),
            'color': data.get('color', '#FFE5B4'),
            'created_at': datetime.now().isoformat()
        }
        notes.append(note)
        return jsonify(note), 201
    
    return jsonify(notes), 200

@app.route('/api/notes/<int:note_id>', methods=['GET', 'PUT', 'DELETE'])
def note_detail(note_id):
    """Get, update, or delete a specific note"""
    note = next((n for n in notes if n['id'] == note_id), None)
    
    if not note:
        return jsonify({'error': 'Note not found'}), 404
    
    if request.method == 'GET':
        return jsonify(note), 200
    
    elif request.method == 'PUT':
        data = request.json
        note.update(data)
        return jsonify(note), 200
    
    elif request.method == 'DELETE':
        notes.remove(note)
        return jsonify({'message': 'Note deleted'}), 200

@app.route('/api/stats')
def get_stats():
    """Get app statistics"""
    completed_tasks = sum(1 for t in tasks if t['completed'])
    return jsonify({
        'total_tasks': len(tasks),
        'completed_tasks': completed_tasks,
        'total_notes': len(notes),
        'pending_tasks': len(tasks) - completed_tasks
    }), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)