import os
# basedir = basedir

class Config:
    #SECRET_KEY = Ваш секретный ключ
    #SQLALCHEMY_DATABASE_URI = путь к вашей БД
    IMG_FOLDER = 'img'
    VID_FOLDER = 'vid'
    AUD_FOLDER = 'aud'
    AVATAR_FOLDER = 'avatar'
    ALLOWED_EXTENSIONS = {'img':['png', 'jpg', 'jpeg'],
                          'vid':['gif', 'wav', 'mp4'],
                          'aud':['mp3', 'webp']
                          }
    # JSON_FOLDER = 'static/js' удалено из проекта
    MAX_CONTENT_LENGTH: int = 500 * 1024 * 1024