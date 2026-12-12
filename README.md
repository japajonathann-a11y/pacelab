# PaceLab — Performance v2

Plataforma Django educativa para corrida de rua, trail, mobilidade e fortalecimento.

## Requisitos
- Python 3.10+
- Django 5.2

## Executar localmente
```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py check
python manage.py runserver
```

Acesse http://127.0.0.1:8000/

## Páginas
- `/` início
- `/planos/` biblioteca de planos (5K, 10K, 21K, 42K, trail e retorno)
- `/mobilidade/` rotina ilustrada
- `/fortalecimento/` exercícios com pesos livres, elásticos e máquinas
- `/sobre/` metodologia

## Banco de dados
Este projeto permanece sem banco de dados. O `DATABASES = {}` é intencional. Não há login nem persistência de progresso.

## Arquivos estáticos
CSS e ilustrações ficam em `static/`. Em produção, `collectstatic` apenas coleta os arquivos; a hospedagem também precisa disponibilizar o diretório coletado. Consulte a documentação oficial do Django antes de configurar o deploy.

## Segurança
A configuração incluída é para desenvolvimento. Configure `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS` e a estratégia de arquivos estáticos antes de produção.
