from flask import Flask, render_template, request, redirect, url_for
import database as db

app = Flask(__name__)
@app.route('/debug/db')
def debug_db():
    import sqlite3
    conn = sqlite3.connect('todo.db')
    conn.row_factory = sqlite3.Row
    rows = conn.execute('SELECT * FROM tasks').fetchall()
    conn.close()
    return render_template('debug_db.html', rows=rows)
@app.route('/')
def index():
    """Display all tasks."""
    tasks = db.get_all_tasks()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['GET', 'POST'])
def add_task():
    """Add a new task."""
    if request.method == 'POST':
        title = request.form['title']
        if title.strip():
            db.add_task(title)
        return redirect(url_for('index'))
    return render_template('add_task.html')

@app.route('/toggle/<int:task_id>')
def toggle_task(task_id):
    """Toggle the completed status of a task."""
    tasks = db.get_all_tasks()
    task = next((t for t in tasks if t['id'] == task_id), None)
    if task:
        new_status = not task['completed']
        db.update_task_status(task_id, new_status)
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    """Delete a task."""
    db.delete_task(task_id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    db.init_db()  # Ensure the database table exists
    app.run(debug=True)