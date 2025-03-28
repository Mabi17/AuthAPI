from flask import Flask, render_template, redirect, url_for, flash, request
from flask import session
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import InputRequired, Length, EqualTo
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import logging
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'ClavePrivada'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

log_dir = "logs"
log_file = os.path.join(log_dir, "registro_tareas.log")

if not os.path.exists(log_dir):
    os.makedirs(log_dir)

logging.basicConfig(
    level=logging.INFO,  # Nivel de logging
    format="%(asctime)s - %(levelname)s - Usuario: %(user)s - %(message)s",
    encoding="utf-8"
)

file_handler = logging.FileHandler(log_file, encoding="utf-8")
file_handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - Usuario: %(user)s - %(message)s"))

logger = logging.getLogger()
logger.addHandler(file_handler)

class UserLoggerAdapter(logging.LoggerAdapter):
    def process(self, msg, kwargs):
        user = session.get("username", "Desconocido")
        kwargs["extra"] = {"user": user}
        return msg, kwargs

app.logger = UserLoggerAdapter(logger, {})

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
        
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'

class RegisterForm(FlaskForm):
    username = StringField('Username', validators=[InputRequired(), Length(min=4, max=80)])
    password = PasswordField('Password', validators=[InputRequired(), Length(min=6)])
    password2 = PasswordField('Confirm Password', validators=[InputRequired(), EqualTo('password')])
    submit = SubmitField('Register')

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[InputRequired()])
    password = PasswordField('Password', validators=[InputRequired()])
    submit = SubmitField('Login')

class Tarea(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.Text, nullable=False)
    fecha_fin = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    form = RegisterForm()
    if form.validate_on_submit():
        existing_user = User.query.filter_by(username=form.username.data).first()
        if existing_user is None:
            user = User(username=form.username.data)
            user.set_password(form.password.data)
            db.session.add(user)
            db.session.commit()
            flash('¡Registro exitoso! Ahora inicia sesión.')
            return redirect(url_for('login'))
        flash('El nombre de usuario ya está en uso.')
    return render_template('registro.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            session['username'] = user.username
            flash('¡Bienvenido!')
            app.logger.info(f'Inicio de sesion')
            return redirect(url_for('dashboard'))
        flash('Nombre de usuario o contraseña incorrectos')
    return render_template('login.html', form=form)

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        flash('Debes iniciar sesión primero')
        return redirect(url_for('login'))
    return render_template('dashboard.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    flash('Sesión finalizada, ¡Vuelve pronto!')
    return redirect(url_for('login'))

#CRUD TAREAS
@app.route('/tareas')
def listar_tareas():
    tareas = Tarea.query.all()
    return render_template('tareas.html', tareas=tareas)

@app.route('/tareas/nueva', methods=['GET', 'POST'])
def nueva_tarea():
    if request.method == 'POST':
        nombre = request.form['nombre']
        descripcion = request.form['descripcion']
        fecha_fin = datetime.strptime(request.form['fecha_fin'], '%Y-%m-%d')
        nueva_tarea = Tarea(nombre=nombre, descripcion=descripcion, fecha_fin=fecha_fin)
        db.session.add(nueva_tarea)
        db.session.commit()
        app.logger.info(f'Tarea creada: {nombre}, Descripción: {descripcion}, Fecha límite: {fecha_fin}')
        flash('Tarea creada con éxito', 'success')
        return redirect(url_for('listar_tareas'))
    return render_template('tareas.html')

@app.route('/tareas/editar/<int:id>', methods=['GET', 'POST'])
def editar_tarea(id):
    tarea = Tarea.query.get_or_404(id)
    if request.method == 'POST':
        tarea.nombre = request.form['nombre']
        tarea.descripcion = request.form['descripcion']
        tarea.fecha_fin = datetime.strptime(request.form['fecha_fin'], '%Y-%m-%d')
        db.session.commit()
        app.logger.info(f'Tarea editada: {tarea.nombre}')
        flash('Tarea actualizada', 'success')
        return redirect(url_for('listar_tareas'))
    return render_template('tareas.html', tarea=tarea)

@app.route('/tareas/eliminar/<int:id>', methods=['POST'])
def eliminar_tarea(id):
    tarea = Tarea.query.get_or_404(id)
    db.session.delete(tarea)
    db.session.commit()
    app.logger.info(f'Tarea eliminada: {tarea.nombre}')
    flash('Tarea eliminada', 'danger')
    return redirect(url_for('listar_tareas'))

if __name__ == '__main__':
    app.run(debug=True)
