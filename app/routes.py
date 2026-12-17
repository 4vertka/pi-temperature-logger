from flask import Blueprint, render_template
from .db import get_db
#dht_data
bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    cur = get_db().cursor()

    return render_template('main.html')

@bp.route('/add')
def add():
    return render_template('add.html')

@bp.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')
