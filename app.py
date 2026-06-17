from flask import (
    Flask, jsonify, redirect, render_template, request, session
)
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = 'smarttasksecret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///taskmanager.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    status = db.Column(db.String(20), default='Pending')

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('user.id')
    )


@app.route('/', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        user = User.query.filter_by(
            email=email,
            password=password
        ).first()

        if user:
            session['user_id'] = user.id
            session['username'] = user.username

            return redirect('/dashboard')

        else:
            return "Invalid Email or Password"

    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        new_user = User(
            username=username,
            email=email,
            password=password
        )

        db.session.add(new_user)
        db.session.commit()

        return redirect('/')

    return render_template('register.html')


@app.route('/dashboard')
def dashboard():

    tasks = Task.query.filter_by(
        user_id=session['user_id']
    ).all()

    total_tasks = len(tasks)

    completed_tasks = len([
        task for task in tasks
        if task.status == 'Completed'
    ])

    pending_tasks = total_tasks - completed_tasks

    if total_tasks > 0:
        completion_percent = int(
            (completed_tasks / total_tasks) * 100
        )
    else:
        completion_percent = 0

    return render_template(
        'dashboard.html',
        tasks=tasks,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks,
        completion_percent=completion_percent
    )


@app.route('/add-task', methods=['POST'])
def add_task():

    task_title = request.form['task']

    new_task = Task(
        title=task_title,
        user_id=session['user_id']
    )

    db.session.add(new_task)
    db.session.commit()

    return redirect('/dashboard')


@app.route('/delete-task/<int:task_id>')
def delete_task(task_id):

    task = Task.query.get(task_id)

    if task and task.user_id == session['user_id']:

        db.session.delete(task)
        db.session.commit()

    return redirect('/dashboard')


@app.route('/complete-task/<int:task_id>')
def complete_task(task_id):

    task = Task.query.get(task_id)

    if task and task.user_id == session['user_id']:

        task.status = 'Completed'

        db.session.commit()

    return redirect('/dashboard')


@app.route('/api/tasks')
def get_tasks():

    tasks = Task.query.filter_by(
        user_id=session['user_id']
    ).all()

    task_list = []

    for task in tasks:

        task_list.append({
            'id': task.id,
            'title': task.title,
            'status': task.status
        })

    return jsonify(task_list)


with app.app_context():
    db.create_all()

    # Ensure an admin user exists for convenience
    # (username: admin, email: admin@gmail.com)
    if not User.query.filter_by(email='admin@gmail.com').first():
        admin_user = User(
            username='admin',
            email='admin@gmail.com',
            password='123'
        )
        db.session.add(admin_user)
        db.session.commit()


if __name__ == '__main__':
    app.run(debug=True)