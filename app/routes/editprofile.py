import os, uuid

from flask import redirect, url_for, render_template, current_app, flash
from flask_login import login_required, current_user

from app import bp, db
from app.models.posts_model import Posts
from app.models.profile_model import ProfileDB
from app.forms import EditProfileForm
from config import Config

AVATAR_FOLDER = Config.AVATAR_FOLDER
ALLOWED_EXTENSIONS = Config.ALLOWED_EXTENSIONS

def save_file(file, folder):
    ext = file.filename.rsplit('.', 1)[1].lower()
    filename = f"{uuid.uuid4()}.{ext}"
    path = os.path.join(current_app.root_path, 'static', folder, filename)
    file.save(path)
    return filename

@bp.route('/EditProfile', methods=['GET','POST'])
@login_required
def edit_profile():
    form = EditProfileForm()
    user = current_user
    username = current_user.username_db
    if form.validate_on_submit() and form.submit_changes.data:
        file = form.profile_picture.data
        if file:
            filename = save_file(file, AVATAR_FOLDER)
            profile = ProfileDB.query.filter_by(author=username).first()
            if not profile:
                profile = ProfileDB(author=username)
            profile.avatar_db = filename
            db.session.add(profile)
        if form.change_username.data:
            user.username_db = form.change_username.data
            ProfileDB.query.filter_by(author=username).update({"author": form.change_username.data})
            Posts.query.filter_by(author=username).update({"author": form.change_username.data})
        if form.change_login.data:
            user.login_db = form.change_login.data
        if form.description.data:
            user.description_db = form.description.data
        else:
            user.description_db = None
        db.session.commit()
        flash('Профиль успешно обновлен!', 'success')
        return redirect(url_for('main.public_username', username=user.username_db))
    else:
        if form.validate_on_submit() and form.delete_changes:
            flash('Изменения отменены.', 'info')
            return redirect(url_for('main.public_username', username=user.username_db))
    return render_template('edit_profile.html', form=form)

