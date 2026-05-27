from flask import (
    Blueprint,
    request,
    redirect,
    url_for,
    flash
)

from blueprintapp.app import db

from blueprintapp.comentarios.models import Comentario


bp_comentario = Blueprint(
    'bp_comentario',
    __name__
)


# =====================================================
# CREAR COMENTARIO
# =====================================================

@bp_comentario.route("/create", methods=['POST'])
def create():

    contenido = request.form.get('contenido')

    tarea_id = request.form.get('tarea_id')

    miembro_id = request.form.get('miembro_id')

    comentario = Comentario(
        contenido=contenido,
        tarea_id=tarea_id,
        miembro_id=miembro_id
    )

    db.session.add(comentario)
    db.session.commit()

    flash(
        'Comentario agregado correctamente',
        'success'
    )

    return redirect(
        url_for(
            'bp_tarea.detail',
            id=tarea_id
        )
    )