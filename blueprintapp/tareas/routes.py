from flask import (
    request,
    render_template,
    redirect,
    url_for,
    Blueprint,
    flash
)

from blueprintapp.app import db

from blueprintapp.tareas.models import Tarea
from blueprintapp.miembros.models import Miembro
from blueprintapp.equipos.models import Equipo

bp_tarea = Blueprint(
    'bp_tarea',
    __name__,
    template_folder='templates'
)


# =====================================================
# LISTAR + BUSCAR
# =====================================================

@bp_tarea.route("/")
def index():

    buscar = request.args.get('buscar', '')

    if buscar:

        tareas = Tarea.query.filter(
            Tarea.descripcion.contains(buscar)
        ).all()

    else:
        tareas = Tarea.query.all()

    return render_template(
        'tareas/index.html',
        tareas=tareas,
        buscar=buscar
    )


# =====================================================
# CREAR
# =====================================================

@bp_tarea.route("/create", methods=['GET', 'POST'])
def create():

    if request.method == 'GET':

        equipos = Equipo.query.all()

        return render_template('tareas/create.html',
        equipos=equipos
        )

    elif request.method == 'POST':

        descripcion = request.form.get('descripcion')

        estado = request.form.get('estado')

        prioridad = request.form.get('prioridad')
        equipo_id = request.form.get('equipo_id')

        completado = (
            True if 'completado' in request.form
            else False
        )

        tarea = Tarea(
            descripcion=descripcion,
            estado=estado,
            prioridad=prioridad,
            completado=completado,
            equipo_id=equipo_id
        )

        db.session.add(tarea)
        db.session.commit()

        flash(
            'Tarea registrada correctamente',
            'success'
        )

        return redirect(url_for('bp_tarea.index'))


# =====================================================
# EDITAR
# =====================================================

@bp_tarea.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):

    tarea = Tarea.query.get_or_404(id)

    if request.method == 'GET':
        
        equipos =Equipo.query.all()

        return render_template(
            'tareas/edit.html',
            tarea=tarea,
            equipos=equipos
        )

    elif request.method == 'POST':

        tarea.descripcion = request.form.get(
            'descripcion'
        )

        tarea.estado = request.form.get(
            'estado'
        )

        tarea.prioridad = request.form.get(
            'prioridad'
        )
        
        tarea.equipo_id = request.form.get(
            'equipo_id'
        )

        tarea.completado = (
            True if 'completado' in request.form
            else False
        )

        db.session.commit()

        flash(
            'Tarea actualizada correctamente',
            'warning'
        )

        return redirect(url_for('bp_tarea.index'))


# =====================================================
# ELIMINAR
# =====================================================

@bp_tarea.route("/delete/<int:id>")
def delete(id):

    tarea = Tarea.query.get_or_404(id)

    db.session.delete(tarea)
    db.session.commit()

    flash(
        'Tarea eliminada correctamente',
        'danger'
    )

    return redirect(url_for('bp_tarea.index'))

# =====================================================
# DETALLE TAREA
# =====================================================

@bp_tarea.route("/detail/<int:id>")
def detail(id):

    tarea = Tarea.query.get_or_404(id)

    miembros = Miembro.query.filter_by(
    equipo_id=tarea.equipo_id
    ).all()

    return render_template(
        'tareas/detail.html',
        tarea=tarea,
        miembros=miembros
    )