from flask import Flask, render_template, request, redirect
from datetime import date
import json
import os

app = Flask(__name__)

TASKS_FILE = 'tasks.json'


def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    with open(TASKS_FILE, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


tasks = load_tasks()


@app.route('/')
def index():
    return render_template('index.html', tasks=tasks)


@app.route('/add', methods=['POST'])
def add_task():
    new_task = request.form.get('task')
    if new_task:
        today = date.today().strftime('%Y-%m-%d')
        tasks.append({'text': new_task, 'date': today, 'done': False})
        save_tasks(tasks)
    return redirect('/')


@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
        save_tasks(tasks)
    return redirect('/')


@app.route('/edit/<int:task_id>', methods=['GET', 'POST'])
def edit_task(task_id):
    if request.method == 'POST':
        new_text = request.form.get('task')
        if new_text and 0 <= task_id < len(tasks):
            tasks[task_id]['text'] = new_text
            save_tasks(tasks)
        return redirect('/')
    if 0 <= task_id < len(tasks):
        return render_template('edit.html', task=tasks[task_id], task_id=task_id)
    return redirect('/')


@app.route('/toggle/<int:task_id>')
def toggle_task(task_id):
    if 0 <= task_id < len(tasks):
        tasks[task_id]['done'] = not tasks[task_id]['done']
        save_tasks(tasks)
    return redirect('/')


# Задание 1: только активные задачи
@app.route('/active')
def active_tasks():
    active = [t for t in tasks if not t['done']]
    return render_template('index.html', tasks=active)


# Задание 2: только выполненные задачи
@app.route('/completed')
def completed_tasks():
    completed = [t for t in tasks if t['done']]
    return render_template('index.html', tasks=completed)


# Задание 3: отметить все как выполненные
@app.route('/mark_all_done')
def mark_all_done():
    for task in tasks:
        task['done'] = True
    save_tasks(tasks)
    return redirect('/')


# Задание 4: снять отметку со всех
@app.route('/unmark_all')
def unmark_all():
    for task in tasks:
        task['done'] = False
    save_tasks(tasks)
    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)
