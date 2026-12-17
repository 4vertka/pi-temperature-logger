from flask import Blueprint, render_template, redirect, url_for, jsonify, current_app
from .db import get_db
from .capture import start_capture, stop_capture, is_running

bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    return render_template('main.html', capturing=is_running())


@bp.route('/database')
def database():
    cur = get_db().execute(
        'SELECT id, temperature, humidity FROM dht_data ORDER BY id DESC LIMIT 200'
    )
    columns = [c[0] for c in cur.description]
    rows = cur.fetchall()
    return render_template('database.html', columns=columns, rows=rows)


@bp.route('/api/data')
def api_data():
    cur = get_db().execute(
        'SELECT id, temperature, humidity FROM dht_data ORDER BY id'
    )
    rows = [
        {'id': i, 'temperature': t, 'humidity': h}
        for i, t, h in cur.fetchall()
    ]
    return jsonify(rows)


@bp.route('/toggle', methods=['POST'])
def toggle():
    if is_running():
        stop_capture()
    else:
        start_capture(current_app._get_current_object())
    return redirect(url_for('.index'))
