import os, uuid

from flask import render_template, redirect, url_for, current_app, request, flash
from flask_login import login_required

from app import bp, db
from app.forms import RedactPost
from app.models.posts_model import Posts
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

@bp.route('/redact_post/<int:post_id>', methods=['GET','POST'])
@login_required
def redact_post(post_id):
    post = Posts.query.get_or_404(post_id)
    form = RedactPost()
    if request.method == 'GET':
        form.title.data = post.title_db
        form.text.data = post.text_db
    if form.validate_on_submit():
        post.title_db = form.title.data
        post.text_db = form.text.data
        if form.pic.data and any(f.filename for f in form.pic.data):
            if post.pic_db:
                for f in post.pic_db.split(';'):
                    path = os.path.join(current_app.root_path, 'static', IMG_FOLDER, f)
                    if os.path.exists(path):
                        os.remove(path)
            pic_filenames = []
            for file in form.pic.data:
                if file and file.filename:
                    ext = file.filename.rsplit('.', 1)[1].lower()
                    if ext in ALLOWED_EXTENSIONS['img']:
                        pic_filenames.append(save_file(file, IMG_FOLDER))
            post.pic_db = ';'.join(pic_filenames) if pic_filenames else None
        if form.vid.data and any(f.filename for f in form.vid.data):
            if post.vid_db:
                for f in post.vid_db.split(';'):
                    path = os.path.join(current_app.root_path, 'static', VID_FOLDER, f)
                    if os.path.exists(path):
                        os.remove(path)
            vid_filenames = []
            for file in form.vid.data:
                if file and file.filename:
                    ext = file.filename.rsplit('.', 1)[1].lower()
                    if ext in ALLOWED_EXTENSIONS['vid']:
                        vid_filenames.append(save_file(file, VID_FOLDER))
            post.vid_db = ';'.join(vid_filenames) if vid_filenames else None
        if form.aud.data and any(f.filename for f in form.aud.data):
            if post.aud_db:
                for f in post.aud_db.split(';'):
                    path = os.path.join(current_app.root_path, 'static', AUD_FOLDER, f)
                    if os.path.exists(path):
                        os.remove(path)
            aud_filenames = []
            for file in form.aud.data:
                if file and file.filename:
                    ext = file.filename.rsplit('.', 1)[1].lower()
                    if ext in ALLOWED_EXTENSIONS['aud']:
                        aud_filenames.append(save_file(file, AUD_FOLDER))
            post.aud_db = ';'.join(aud_filenames) if aud_filenames else None
        db.session.commit()
        return redirect(url_for('main.posts'))
    return render_template('redact_post.html', form=form, post=post)
