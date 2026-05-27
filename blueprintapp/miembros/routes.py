# Librerías
from flask import (
    request,
    render_template,
    redirect,
    url_for,
    Blueprint,
    flash
)

# Base de datos
from blueprintapp.app import db

# Modelo
from blueprintapp.miembros.models import Miembro
from blueprintapp.equipos.models import Equipo


bp_miembro = Blueprint(
    'bp_miembro',
    __name__,
    template_folder='templates'
)


# =====================================================
# LISTAR + BUSCAR
# =====================================================

@bp_miembro.route("/")
def index():

    buscar = request.args.get('buscar', '')

    if buscar:

        miembros = Miembro.query.filter(
            Miembro.nombre.contains(buscar)
        ).all()

    else:
        miembros = Miembro.query.all()

    return render_template(
        'miembro/index.html',
        miembros=miembros,
        buscar=buscar
    )


# =====================================================
# CREAR
# =====================================================

@bp_miembro.route("/create", methods=['GET', 'POST'])
def create():

    if request.method == 'GET':
        return render_template('miembro/create.html')

    elif request.method == 'POST':

        nombre = request.form.get('nombre')
        email = request.form.get('email')

        miembro = Miembro(
            nombre=nombre,
            email=email
        )

        db.session.add(miembro)
        db.session.commit()

        flash(
            'Miembro registrado correctamente',
            'success'
        )

        return redirect(url_for('bp_miembro.index'))


# =====================================================
# EDITAR
# =====================================================

@bp_miembro.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):

    miembro = Miembro.query.get_or_404(id)

    if request.method == 'GET':

        equipos = Equipo.query.all()

        return render_template(
            'miembro/edit.html',
            miembro=miembro,
            equipos=equipos
        )

    elif request.method == 'POST':

        miembro.nombre = request.form.get('nombre')

        miembro.email = request.form.get('email')

        miembro.equipo_id = request.form.get('equipo_id')

        db.session.commit()

        flash(
            'Miembro actualizado correctamente',
            'warning'
        )

        return redirect(url_for('bp_miembro.index'))
# =====================================================
# ELIMINAR
# =====================================================

@bp_miembro.route("/delete/<int:id>")
def delete(id):

    miembro = Miembro.query.get_or_404(id)

    db.session.delete(miembro)
    db.session.commit()

    flash(
        'Miembro eliminado correctamente',
        'danger'
    )

    return redirect(url_for('bp_miembro.index'))