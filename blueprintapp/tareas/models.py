from blueprintapp.app import db


class Tarea(db.Model):

    __tablename__ = "tareas"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    descripcion = db.Column(
        db.String(200),
        nullable=False
    )

    estado = db.Column(
        db.String(50),
        default="Pendiente"
    )

    prioridad = db.Column(
        db.String(50),
        default="Media"
    )

    completado = db.Column(
        db.Boolean,
        default=False
    )
    
    equipo_id = db.Column(
    db.Integer,
    db.ForeignKey(
        'equipos.id',
        name='fk_tareas_equipos'
    )
    )
    
    comentarios = db.relationship(
    'Comentario',
    backref='tarea',
    lazy=True,
    cascade="all, delete"
    )
    
    def __repr__(self):

        return f"<TAREA: {self.descripcion}>"