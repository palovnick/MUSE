from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, MultipleFileField, FileField
from wtforms.validators import DataRequired, Length, Email

# from io import BytesIO
# from captcha.image import ImageCaptcha
# from PIL import Image

class SignUp(FlaskForm):
    login = StringField(
        'Email: ', validators=[DataRequired(message='Поле не должно быть пустым')]
    )
    username = StringField(
        'Имя пользователя: ', validators=[DataRequired(message='Имя пользователя '
                                                                             'может быть длинной до 30 '
                                                                             'символов')]
    )
    password = PasswordField(
        'Пароль: ', validators=[DataRequired(message='Пароль может быть длинной до '
                                                            '26 символов')]
    )
    remember_me = BooleanField(
        'Запомнить меня'
    )
    submit = SubmitField(
        'Зарегистрироваться'
    )

class SignIn(FlaskForm):
    login = StringField(
        'Введите ваш email', validators=[Email(message='Здесь должен быть Email')]
    )
    password = PasswordField(
        'Введите пароль', validators=[DataRequired(message='Обязательное поле!')]
    )
    # password_confirm = PasswordField(
    #     'Повторите пароль', validators=[EqualTo('password',message='Пароли должны совпадать')]
    # )
    submit = SubmitField(
        'Войти'
    )
    remember_me = BooleanField(
        'Запомнить меня'
    )

class NewPost(FlaskForm):
    title = StringField(
        'Заголовок', validators=[DataRequired(message='Заголовок не может быть пустым'),
                                 Length(max=50,message='Заголовок может быть '
                                                       'длинной до 50 символов')]
    )
    pic = MultipleFileField(
        'Картинка (Обложка трека или альбома и др.)'
    )
    vid = MultipleFileField(
        'Видео'
    )
    aud = MultipleFileField(
        'Трек'
    )
    text = StringField(
        'Начните писать пост!', validators=[DataRequired(message='Здесь должен быть '
                                                                 'текст вашего поста!'),
                                            Length(max=255,message='Пост может быть длинной '
                                                                   'до 255 символов!')]
    )
    submit = SubmitField('Создать пост!')

class EditProfileForm(FlaskForm):
    profile_picture = FileField(
        'Фотография пользователя'
    )
    change_username = StringField(
        'Имя пользователя', description='Новое имя пользователя'
    )
    change_login = StringField(
        'Email', description='Новый Email'
    )
    description = StringField(
        'Описание', description='Напишите что нибудь!'
    )
    submit_changes = SubmitField(
        'Принять изменения'
    )
    delete_changes = SubmitField(
        'Не применять изменения'
    )

class RedactPost(FlaskForm):
    title = StringField(
        'Заголовок', validators=[DataRequired(message='Заголовок не может быть пустым'),
                                 Length(max=50,message='Заголовок может быть '
                                                       'длинной до 50 символов')]
    )
    pic = MultipleFileField(
        'Картинка (Обложка трека или альбома и др.)'
    )
    vid = MultipleFileField(
        'Видео'
    )
    aud = MultipleFileField(
        'Трек'
    )
    text = StringField(
        'Начните писать пост!', validators=[DataRequired(message='Здесь должен быть '
                                                                 'текст вашего поста!'),
                                            Length(max=255,message='Пост может быть длинной '
                                                                   'до 255 символов!')]
    )
    submit = SubmitField('Создать пост!')

# class SearchForm(FlaskForm):
#     search_field = SearchField(
#         'Поиск', description='Найдите что-нибудь!', validators=[DataRequired()]
#     )

# class Button():
#     redirect