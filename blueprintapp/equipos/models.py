from blueprintapp.app import db


class Equipo(db.Model):

    __tablename__ = "equipos"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nombre = db.Column(
        db.String(100),
        nullable=False
    )

    area = db.Column(
        db.String(100),
        nullable=False
    )

    tareas = db.relationship(
        'Tarea',
        backref='equipo',
        lazy=True
    )

    miembros = db.relationship(
        'Miembro',
        backref='equipo',
        lazy=True
    )

    def __repr__(self):

        return f"<Equipo {self.nombre}>"