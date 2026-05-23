from flask import redirect, url_for, session, flash

from app import bp


@bp.route('/logout')
def logout():
    session.clear()
    flash('Вы вышли из системы. Ждем вас снова!', 'info')
    return redirect(url_for('main.signin'))