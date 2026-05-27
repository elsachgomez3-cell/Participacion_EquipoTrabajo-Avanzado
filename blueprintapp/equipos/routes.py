from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from blueprintapp.app import db

from blueprintapp.equipos.models import Equipo


bp_equipo = Blueprint(
    'bp_equipo',
    __name__,
    template_folder='templates'
)


# =====================================================
# LISTAR
# =====================================================

@bp_equipo.route("/")
def index():

    equipos = Equipo.query.all()

    return render_template(
        'equipos/index.html',
        equipos=equipos
    )


# =====================================================
# CREAR
# =====================================================

@bp_equipo.route("/create", methods=['GET', 'POST'])
def create():

    if request.method == 'GET':

        return render_template(
            'equipos/create.html'
        )

    elif request.method == 'POST':

        nombre = request.form.get('nombre')

        area = request.form.get('area')

        equipo = Equipo(
            nombre=nombre,
            area=area
        )

        db.session.add(equipo)
        db.session.commit()

        flash(
            'Equipo registrado correctamente',
            'success'
        )

        return redirect(
            url_for('bp_equipo.index')
        )


# =====================================================
# ELIMINAR
# =====================================================

@bp_equipo.route("/delete/<int:id>")
def delete(id):

    equipo = Equipo.query.get_or_404(id)

    db.session.delete(equipo)
    db.session.commit()

    flash(
        'Equipo eliminado correctamente',
        'danger'
    )

    return redirect(
        url_for('bp_equipo.index')
    )