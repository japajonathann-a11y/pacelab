# PaceLab — site de planilhas de corrida (Django)

Projeto inicial em Django, sem banco de dados, sem models, sem migrations e sem painel administrativo.

## Requisitos
- Python 3.10+
- Django 5.2 ou superior (compatível com Django 5.x)

## Executar no Windows
```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
py manage.py runserver
```
Abra http://127.0.0.1:8000/

## Executar no macOS/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```
Abra http://127.0.0.1:8000/

## O que já existe
- Página inicial PaceLab responsiva.
- Biblioteca de planos: do zero aos 5 km, retorno pós-lesão, 10 km de rua e trail running.
- Página individual para cada plano.
- Página sobre o método e avisos de segurança.
- Conteúdo guardado em listas Python (`config/views.py`), não em banco de dados.

## Observações
O plano de retorno pós-lesão é educativo e não substitui avaliação e liberação de médico/fisioterapeuta. Não avance com dor crescente, inchaço, travamento, falseio ou alteração da passada.

O projeto usa `DATABASES = {}` e `INSTALLED_APPS = []` intencionalmente. Quando quiser adicionar cadastro, histórico ou planilhas personalizadas, podemos decidir juntos se vale introduzir banco de dados.
