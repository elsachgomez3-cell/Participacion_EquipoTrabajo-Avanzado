from blueprintapp.app import db


class Comentario(db.Model):

    __tablename__ = "comentarios"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    contenido = db.Column(
        db.String(300),
        nullable=False
    )

    tarea_id = db.Column(
        db.Integer,
        db.ForeignKey(
            'tareas.id',
            name='fk_comentarios_tareas'
        )
    )

    miembro_id = db.Column(
        db.Integer,
        db.ForeignKey(
            'miembros.id',
            name='fk_comentarios_miembros'
        )
    )

    def __repr__(self):

        return f"<Comentario {self.id}>"