import os
from flask import Flask

from .db import close_db, init_db

def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
            SECRET_KEY='dev',
            DATABASE=os.path.join(app.instance_path, 'temperatures_database.sqlite'),
    )

    if (test_config is None):
        app.config.from_pyfile('config.py', silent=True)
    else:
        app.config.from_mapping(test_config)

    os.makedirs(app.instance_path, exist_ok=True)

    app.teardown_appcontext(close_db)
    init_db(app)

    from . import routes
    app.register_blueprint(routes.bp)

    return app
