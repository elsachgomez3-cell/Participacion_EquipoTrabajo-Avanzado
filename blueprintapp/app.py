from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__, 
    template_folder='templates')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bd_equipo.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'sistema_equipo_2026'
    db.init_app(app)
    migrate.init_app(app,db)
    
    # 1. Importación del blueprint (Para cada modulo)
    from blueprintapp.miembros.routes import bp_miembro
    from blueprintapp.core.routes import bp_core
    from blueprintapp.tareas.routes import bp_tarea
    from blueprintapp.equipos.models import Equipo
    from blueprintapp.miembros.models import Miembro
    from blueprintapp.tareas.models import Tarea
    from blueprintapp.equipos.routes import bp_equipo
    from blueprintapp.comentarios.models import Comentario
    from blueprintapp.comentarios.routes import bp_comentario
    
    # 2. Registrar el blueprint (Para cada modulo)
    app.register_blueprint(bp_miembro,url_prefix="/miembros")
    app.register_blueprint(bp_core,url_prefix="/")
    app.register_blueprint(bp_tarea,url_prefix="/tareas")
    app.register_blueprint(bp_equipo,url_prefix="/equipos")
    app.register_blueprint(bp_comentario,url_prefix="/comentarios")
    
    return app