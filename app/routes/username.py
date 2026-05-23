from flask import render_template, flash, url_for
from flask_login import current_user, login_required

from app import bp
from app.models.logins_model import LoginsDB
from app.models.posts_model import Posts
from app.models.profile_model import ProfileDB

@bp.app_template_global()
def media(folder, filename):
    return url_for('static', filename=f'{folder}/{filename}')


@bp.route('/profile/<string:username>')
@login_required
def public_username(username):
    user = LoginsDB.query.filter_by(username_db=username).first()
    if not user:
        flash('Пользователь не найден.', 'warning')
        return 'Пользователь не найден', 404
    editable = current_user.is_authenticated and current_user.username_db == username
    avatar = ProfileDB.query.filter_by(author=username).first()
    description = user.description_db
    num_of_subs = 67
    num_of_subps = 52
    my_library = [
        {'Songs': {'Song1', 'Song2', 'Song3'}},
        {'Genres': {'Genre1', 'Genre2', 'Genre3'}},
        {'Playlists': {'Playlist1', 'Playlist2', 'Playlist3'}},
        {'Artists': {'Artist1', 'Artist2', 'Artist3'}},
        {'Albums': {'Album1', 'Album2', 'Album3'}}
    ]
    your_posts = Posts.query.filter_by(author=username) [::-1]
    return render_template('profile_username.html', user=username, description=description,
                           num_of_subs=num_of_subs, num_of_subps=num_of_subps, my_library=my_library, posts=your_posts,
                           avatar=avatar,editable=editable)