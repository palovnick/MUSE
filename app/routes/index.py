from flask import render_template
from flask_login import current_user

from app import bp

@bp.route('/')
@bp.route('/index')
def index():
    if current_user.is_authenticated:
        user= {'username': current_user.username_db}
    else:
        user = 'Guest'
    return render_template('index.html',title='home',user=user)