from flask import render_template

from app import bp
from app.models.posts_model import Posts

@bp.route('/Posts',methods=['GET','POST'])
def posts():
    all_posts = Posts.query.all() [::-1]
    return render_template('posts.html',posts=all_posts)