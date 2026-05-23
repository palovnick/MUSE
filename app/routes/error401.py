from flask import render_template

from app import bp


@bp.errorhandler(401)
def unauthorized_error(error):
    # Ошибка авторизации (если не сработал редирект flask-login)
    return render_template('401.html'), 401