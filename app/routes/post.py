from flask import render_template

from app import bp
from app.models.posts_model import Posts

@bp.route('/post/<int:post_id>')
def post(post_id):
    post = Posts.query.get_or_404(post_id)
    return render_template('postid.html', post=post)