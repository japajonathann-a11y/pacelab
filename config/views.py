from django.http import Http404
from django.shortcuts import render

PLANS = [
    {
        'slug': 'do-zero-aos-5k', 'tag': 'INICIANTE', 'title': 'Do zero aos 5 km',
        'subtitle': 'Construa consistência, alternando caminhada e corrida.',
        'duration': '8 semanas', 'level': 'Começando do zero', 'terrain': 'Rua ou esteira',
        'color': 'mint',
        'weeks': [
            ('Semanas 1–2', '3 sessões por semana', '5 min caminhando + 1 min trotando, repetir 6 vezes. Finalize com 5 min caminhando.'),
            ('Semanas 3–4', '3 sessões por semana', '5 min caminhando + 2 a 3 min trotando, repetir 5 vezes. Mantenha o ritmo confortável.'),
            ('Semanas 5–6', '3 sessões por semana', 'Alternar 3 min de caminhada e 6 a 8 min de corrida leve, por 25 a 30 min.'),
            ('Semanas 7–8', '3 sessões por semana', 'Corrida leve contínua de 20 a 30 min. O objetivo é completar os 5 km sem preocupação com pace.'),
        ],
        'note': 'Avance somente se terminar as sessões bem e estiver recuperado no dia seguinte. Repita uma semana se necessário.'
    },
    {
        'slug': 'retorno-pos-lesao', 'tag': 'RETORNO PROGRESSIVO', 'title': 'Volta à corrida pós-lesão',
        'subtitle': 'Um caminho conservador para reconstruir tolerância ao impacto.',
        'duration': '6 etapas', 'level': 'Retorno gradual', 'terrain': 'Plano e previsível',
        'color': 'blue',
        'weeks': [
            ('Etapa 1 · Base', 'Caminhada', 'Caminhe 20 a 30 min em terreno plano, sem mancar e sem aumento de sintomas.'),
            ('Etapa 2 · Introdução', 'Caminhar + trotar', '1 min de trote leve + 2 min caminhando, repetir 6 a 8 vezes, com pelo menos 48 h entre sessões.'),
            ('Etapa 3 · Construção', 'Intervalos leves', '2 a 3 min de trote + 2 min caminhando, repetir 6 vezes, se a etapa anterior foi bem tolerada.'),
            ('Etapa 4 · Continuidade', 'Corrida fácil', 'Blocos de 5 a 8 min de corrida leve intercalados com caminhada.'),
            ('Etapa 5 · Volume', 'Corrida contínua', 'Aumente gradualmente o tempo total, mantendo intensidade fácil e dias de recuperação.'),
            ('Etapa 6 · Consolidação', 'Rotina regular', 'Consolide 2 a 3 corridas leves por semana antes de introduzir velocidade, subidas ou trilhas.'),
        ],
        'note': 'Este conteúdo não substitui avaliação médica ou fisioterapêutica. Só comece com liberação profissional. Dor crescente, inchaço, travamento, falseio ou alteração da passada são sinais para interromper e buscar avaliação.'
    },
    {
        'slug': 'corrida-de-rua-10k', 'tag': 'CORRIDA DE RUA', 'title': 'Construção para 10 km',
        'subtitle': 'Desenvolva resistência e ritmo sem pular etapas.',
        'duration': '10 semanas', 'level': 'Já corre 5 km confortável', 'terrain': 'Asfalto / parque',
        'color': 'orange',
        'weeks': [
            ('Semanas 1–2', '3 treinos', '1 rodagem fácil de 25–35 min; 1 sessão com 6 × 1 min moderado / 2 min leve; 1 rodagem longa de 40 min.'),
            ('Semanas 3–4', '3 a 4 treinos', 'Rodagem fácil; 5 × 3 min moderado com 2 min leve; longo de 45–55 min.'),
            ('Semanas 5–7', '4 treinos', 'Duas rodagens fáceis, uma sessão controlada de ritmo e longo de 55–65 min.'),
            ('Semanas 8–9', '4 treinos', 'Mantenha o volume, pratique blocos de ritmo confortável-forte e longo de até 70 min.'),
            ('Semana 10', 'Redução', 'Reduza o volume, mantenha corridas curtas e leves e chegue descansado ao teste ou prova.'),
        ],
        'note': 'Os tempos são referências gerais, não metas obrigatórias. Use o teste da fala: fácil = consegue conversar. Inclua descanso e força.'
    },
    {
        'slug': 'trail-running', 'tag': 'TRAIL RUNNING', 'title': 'Primeiros passos no trail',
        'subtitle': 'Prepare pernas, equilíbrio e técnica para terrenos variados.',
        'duration': '8 semanas', 'level': 'Base de corrida já estabelecida', 'terrain': 'Terra / trilha',
        'color': 'forest',
        'weeks': [
            ('Semanas 1–2', 'Base', 'Duas corridas fáceis em terreno regular e uma caminhada em trilha leve, observando o piso.'),
            ('Semanas 3–4', 'Subidas', 'Inclua caminhadas em subidas curtas. Desça controlando a passada, sem acelerar.'),
            ('Semanas 5–6', 'Terreno misto', 'Uma sessão fácil em terra batida, uma corrida leve e um treino mais longo em percurso conhecido.'),
            ('Semanas 7–8', 'Especificidade', 'Aumente o tempo em trilha gradualmente. Treine hidratação, alimentação e leitura do terreno.'),
        ],
        'note': 'Priorize segurança: trilhas conhecidas, clima adequado, celular carregado e aviso a alguém sobre o percurso. Caminhar nas subidas faz parte do trail.'
    },
]

def home(request):
    return render(request, 'home.html', {'plans': PLANS})

def plans(request):
    return render(request, 'plans.html', {'plans': PLANS})

def plan_detail(request, slug):
    plan = next((item for item in PLANS if item['slug'] == slug), None)
    if plan is None:
        raise Http404('Plano não encontrado')
    return render(request, 'plan_detail.html', {'plan': plan})

def about(request):
    return render(request, 'about.html')
