from flask import Blueprint, render_template, request, redirect, url_for
from .db import get_db
#dht_data
bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    rows = get_db().execute(
            'SELECT * FROM dht_data '
    ).fetchall()

    rows = list(reversed(rows))

    labels = [r['created_at'].strftime('%H:%M') for r in rows]
    data = [r['temperature'] for r in rows]

    return render_template('main.html', labels=labels, data= data)

@bp.route('/add')
def add():
    return render_template('add.html')

@bp.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')
