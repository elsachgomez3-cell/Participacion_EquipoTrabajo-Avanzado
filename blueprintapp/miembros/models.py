from blueprintapp.app import db


class Miembro(db.Model):

    __tablename__ = "miembros"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nombre = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(100),
        nullable=False
    )


    equipo_id = db.Column(
        db.Integer,
        db.ForeignKey(
            'equipos.id',
            name='fk_miembros_equipos'
        )
    )
    
    comentarios = db.relationship(
    'Comentario',
    backref='miembro',
    lazy=True
    )
    
    def __repr__(self):

        return f"<MIEMBRO: {self.nombre}>"