import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SECRET_KEY = 'crowd-ai-secret-key'

DEBUG = True

ALLOWED_HOSTS = ['*']

CSRF_TRUSTED_ORIGINS = [
    'https://*.app.github.dev',
    'https://*.githubpreview.dev',
    'http://localhost:8000',
    'http://127.0.0.1:8000',
]


# =========================
# INSTALLED APPS
# =========================

INSTALLED_APPS = [

    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'crowd',

]


# =========================
# MIDDLEWARE
# =========================

MIDDLEWARE = [

    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',

]


# =========================
# URLS
# =========================

ROOT_URLCONF = 'crowd_ai.urls'


# =========================
# TEMPLATES
# =========================

TEMPLATES = [

{
'BACKEND':'django.template.backends.django.DjangoTemplates',

'DIRS':[os.path.join(BASE_DIR,'templates')],

'APP_DIRS':True,

'OPTIONS':{

'context_processors':[

'django.template.context_processors.debug',
'django.template.context_processors.request',
'django.contrib.auth.context_processors.auth',
'django.contrib.messages.context_processors.messages',

]

},

}

]


# =========================
# WSGI
# =========================

WSGI_APPLICATION='crowd_ai.wsgi.application'


# =========================
# DATABASE
# =========================

DATABASES={

'default':{

'ENGINE':'django.db.backends.sqlite3',

'NAME':os.path.join(BASE_DIR,'db.sqlite3'),

}

}


# =========================
# PASSWORD VALIDATION
# =========================

AUTH_PASSWORD_VALIDATORS=[]


# =========================
# LANGUAGE / TIME
# =========================

LANGUAGE_CODE='en-us'

TIME_ZONE='UTC'

USE_I18N=True

USE_L10N=True

USE_TZ=True


# =========================
# MEDIA FILES (VIDEO UPLOAD)
# =========================

MEDIA_URL = '/media/'

MEDIA_ROOT = os.path.join(BASE_DIR, 'media')


# =========================
# STATIC FILES
# =========================

STATIC_URL='/static/'

STATICFILES_DIRS=[os.path.join(BASE_DIR,'static')]


# =========================
# DEFAULT PRIMARY KEY
# =========================

DEFAULT_AUTO_FIELD='django.db.models.BigAutoField'