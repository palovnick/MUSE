import os
import json
from flask import render_template
from app import bp

@bp.route('/about')
def about():
    json_path = os.path.join(bp.root_path, '..', 'data', 'about.json')

    with open(json_path, 'r', encoding='utf-8') as f:
        project_data = json.load(f)
    return render_template('about.html', data=project_data)
