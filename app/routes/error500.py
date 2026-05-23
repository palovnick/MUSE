from flask import render_template

from app import bp, db


@bp.errorhandler(500)
def internal_error(error):
    # Внутренняя ошибка сервера
    db.session.rollback()
    return render_template('500.html'), 500