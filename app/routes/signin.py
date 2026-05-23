import hashlib

from flask import redirect, url_for, render_template, flash
from flask_login import login_user

from app import bp
from app.models.logins_model import LoginsDB
from app.forms import SignIn

@bp.route('/signIn', methods=['GET','POST'])
def signin():
    form = SignIn()
    if form.validate_on_submit():
        user = LoginsDB.query.filter_by(login_db=form.login.data).first()
        if user:
            salt_in_db = user.salt_db
            hashing = hashlib.blake2b(form.password.data.encode(),salt=salt_in_db)
            hashed_password = hashing.hexdigest()
            if user and hashed_password == user.password_db:
                login_user(user)
                flash(f'Добро пожаловать, {user.username_db}!', 'success')
                return redirect(url_for('main.public_username',username=user.username_db))
            else:
                flash('Неверный пароль или email. Попробуйте снова.', 'danger')
                return redirect(url_for('main.signin'))
        else:
            flash('Пользователь с таким логином не найден.', 'danger')
    return render_template('signin.html',title='Sign In', form=form)