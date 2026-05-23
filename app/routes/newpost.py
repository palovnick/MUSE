import os, uuid, datetime

from flask import redirect, url_for, render_template, current_app, flash
from flask_login import login_required, current_user

from app import bp, db
from app.models.posts_model import Posts
from app.forms import NewPost
from config import Config

IMG_FOLDER = Config.IMG_FOLDER
VID_FOLDER = Config.VID_FOLDER
AUD_FOLDER = Config.AUD_FOLDER
ALLOWED_EXTENSIONS = Config.ALLOWED_EXTENSIONS

def save_file(file, folder):
    ext = file.filename.rsplit('.', 1)[1].lower()
    filename = f"{uuid.uuid4()}.{ext}"
    path = os.path.join(current_app.root_path, 'static', folder, filename)
    file.save(path)
    return filename

@bp.route('/NewPost', methods=['GET','POST'])
@login_required
def new_post():
    form = NewPost()
    user=current_user
    if form.validate_on_submit():
        pic_filenames = []
        vid_filenames = []
        aud_filenames = []
        for file in form.pic.data:
            if not file:
                continue
            ext = file.filename.rsplit('.', 1)[1].lower()
            if ext in ALLOWED_EXTENSIONS['img']:
                pic_filenames.append(save_file(file, IMG_FOLDER))
        for file in form.vid.data:
            if not file:
                continue
            ext = file.filename.rsplit('.', 1)[1].lower()
            if ext in ALLOWED_EXTENSIONS['vid']:
                vid_filenames.append(save_file(file, VID_FOLDER))
        for file in form.aud.data:
            if not file:
                continue
            ext = file.filename.rsplit('.', 1)[1].lower()
            if ext in ALLOWED_EXTENSIONS['aud']:
                aud_filenames.append(save_file(file, AUD_FOLDER))
        pic_filename = ';'.join(pic_filenames) if pic_filenames else None
        vid_filename = ';'.join(vid_filenames) if vid_filenames else None
        aud_filename = ';'.join(aud_filenames) if aud_filenames else None
        date = datetime.datetime.now()
        print(date)
        post=Posts(
            title_db=form.title.data,
            text_db=form.text.data,
            author=user.username_db,
            pic_db=pic_filename,
            vid_db=vid_filename,
            aud_db=aud_filename,
            date = date
        )
        db.session.add(post)
        db.session.commit()
        flash('Ваш пост успешно опубликован!', 'success')
        return redirect(url_for('main.posts'))
    return render_template('new_post.html', form=form)
