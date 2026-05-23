from flask import render_template

from app import bp


@bp.errorhandler(403)
def forbidden_error(error):
    # Доступ запрещен
    return render_template('403.html'), 403