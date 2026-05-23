import hashlib
import os

from flask import redirect, url_for, render_template, flash

from app import bp, db
from app.models.logins_model import LoginsDB
from app.forms import SignUp

@bp.route('/SighUp',methods=['GET','POST'])
def signup():
    form = SignUp()
    if form.validate_on_submit():
        salt = os.urandom(16)
        hashing = hashlib.blake2b(form.password.data.encode(),salt=salt)
        hashed_password = hashing.hexdigest()
        logins = LoginsDB()
        logins.login_db = form.login.data
        logins.username_db = form.username.data
        logins.password_db = hashed_password
        logins.salt_db = salt
        db.session.add(logins)
        db.session.commit()
        return redirect(url_for('main.signin'))
    return render_template('signup.html',title='Sign Up',form=form)