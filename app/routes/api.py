import hashlib, json, re, os

from flask import jsonify, flash
from app import bp
from config import Config

JSON_FOLDER = Config.JSON_FOLDER

def safe_filename(name: str) -> str:
    name = name.strip()
    name = re.sub(r'[^a-zA-Z0-9_-]', '', name)
    return name or 'answer'

def dump_json(data, filename):
    filepath = os.path.join(JSON_FOLDER, filename + '.json')
    with open(filepath, 'w', encoding='utf-8') as answer:
        json.dump(data, answer, indent='\t', ensure_ascii=False)

@bp.route('/api/hash/<string:value>')
def hash_string(value: str):
    data = {
        'input': value,
        'hash': hashlib.sha256(value.encode()).hexdigest()
    }
    safe_name = safe_filename(value)
    dump_json(data, safe_name)
    return jsonify(data)