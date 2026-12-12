from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'dev-only-corrida-treino-change-before-production'
DEBUG = True
ALLOWED_HOSTS = ALLOWED_HOSTS = [
    '127.0.0.1',
    'localhost',
    'pacelab-liard.vercel.app',
    '.vercel.app',
]
ROOT_URLCONF = 'config.urls'
INSTALLED_APPS = ['django.contrib.staticfiles']  # Necessário para servir CSS/JS no desenvolvimento; não cria banco de dados.
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.middleware.common.CommonMiddleware',
]
TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'DIRS': [BASE_DIR / 'templates'],
    'APP_DIRS': True,
    'OPTIONS': {'context_processors': []},
}]
WSGI_APPLICATION = 'config.wsgi.application'
ASGI_APPLICATION = 'config.asgi.application'
DATABASES = {}  # Intencionalmente sem banco de dados.
LANGUAGE_CODE = 'pt-br'
TIME_ZONE = 'America/Sao_Paulo'
USE_I18N = True
USE_TZ = True
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
