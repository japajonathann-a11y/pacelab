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
        'slug': 'meia-maratona-21k', 'tag': 'MEIA MARATONA', 'title': 'Construção para 21 km',
        'subtitle': 'Evolua dos 10 km para a meia maratona com volume progressivo e recuperação.',
        'duration': '12 semanas', 'level': 'Já corre 10 km confortavelmente', 'terrain': 'Rua / percurso plano',
        'color': 'orange',
        'weeks': [
            ('Semanas 1–2 · Adaptação', '4 sessões por semana', 'Duas rodagens fáceis de 30–45 min, uma sessão moderada curta e um longo de 60–75 min. Mantenha esforço confortável.'),
            ('Semanas 3–4 · Base', '4 sessões por semana', 'Duas rodagens fáceis, uma sessão controlada com 3 × 8 min moderados e longo de 75–90 min. Faça a quarta semana mais leve se precisar.'),
            ('Semanas 5–7 · Construção', '4 sessões por semana', 'Aumente gradualmente o tempo total. Inclua uma sessão de ritmo controlado e longos de 90–110 min, com recuperação entre sessões.'),
            ('Semana 8 · Recuperação', '3–4 sessões por semana', 'Reduza o volume, mantenha a maioria das corridas fáceis e faça um longo menor, de aproximadamente 75–85 min.'),
            ('Semanas 9–10 · Específica', '4 sessões por semana', 'Pratique blocos em ritmo sustentável de meia maratona, sem transformar todos os treinos em testes. Longo de 100–120 min conforme experiência.'),
            ('Semana 11 · Redução', '3–4 sessões por semana', 'Diminua o volume e preserve apenas pequenos estímulos moderados. Priorize sono, alimentação e recuperação.'),
            ('Semana 12 · Prova', '2–3 sessões leves + prova', 'Faça corridas curtas e fáceis, descanse antes da prova e comece em ritmo conservador.'),
        ],
        'note': 'Plano geral para quem já completa 10 km sem desconforto e mantém rotina regular. Ajuste pelo tempo de corrida, não por obrigação de pace. Não aumente volume e intensidade ao mesmo tempo; reduza a carga se houver fadiga persistente ou dor.'
    },
    {
        'slug': 'maratona-42k', 'tag': 'MARATONA', 'title': 'Caminho até os 42 km',
        'subtitle': 'Uma preparação de longo prazo para completar sua primeira maratona com consistência.',
        'duration': '18 semanas', 'level': 'Experiente: já corre 21 km e treina regularmente', 'terrain': 'Rua / percurso previsível',
        'color': 'forest',
        'weeks': [
            ('Semanas 1–3 · Base específica', '4 corridas por semana', 'Consolide uma rotina estável: duas rodagens fáceis, uma sessão moderada controlada e um longo confortável. Não comece este ciclo sem base prévia.'),
            ('Semanas 4–6 · Construção', '4–5 corridas por semana', 'Aumente o volume aos poucos, mantendo a maior parte das sessões fáceis. Longos progressivos, com uma semana de redução ao final do bloco.'),
            ('Semanas 7–9 · Resistência', '4–5 corridas por semana', 'Inclua trechos curtos em ritmo sustentável dentro de uma sessão e amplie gradualmente os longos. Treine hidratação e ingestão de carboidratos.'),
            ('Semanas 10–12 · Pico gradual', '4–5 corridas por semana', 'Mantenha recuperação entre sessões e faça os longos mais exigentes do ciclo somente se estiver recuperando bem. Não tente compensar treinos perdidos.'),
            ('Semanas 13–14 · Especificidade', '4–5 corridas por semana', 'Pratique estratégia de prova, alimentação, hidratação, roupas e tênis. O longo máximo deve ser individualizado; não é necessário correr 42 km no treino.'),
            ('Semanas 15–16 · Início do polimento', '4 corridas por semana', 'Reduza gradualmente o volume, mantendo pequenos estímulos de ritmo e a rotina de sono e alimentação.'),
            ('Semana 17 · Polimento', '3–4 corridas leves', 'Volume bem menor, sessões curtas e fáceis. Evite exercícios novos ou musculação pesada.'),
            ('Semana 18 · Semana da maratona', '2–3 corridas curtas + prova', 'Descanse, prepare logística e alimentação e comece a prova de forma conservadora. Caminhar em trechos planejados é uma estratégia válida.'),
        ],
        'note': 'A maratona exige experiência e preparação consistente. Pré-requisitos sugeridos: já completar 21 km, manter vários meses de corrida regular e tolerar uma rotina de 4 treinos semanais. Procure avaliação médica antes do ciclo, especialmente se houver histórico de lesão. O plano é educativo, não individualizado: longos, volume e ritmo devem ser ajustados por treinador/profissional. Interrompa diante de dor crescente, inchaço, travamento, tontura ou alteração da passada.'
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


MOBILITY = [
    {'name':'Mobilidade de tornozelo na parede','time':'1 min por lado','purpose':'Melhora a dorsiflexão para agachar, caminhar e correr.','steps':['Fique de frente para uma parede, com um pé à frente.','Leve o joelho em direção à parede sem tirar o calcanhar do chão.','Faça repetições lentas, sem forçar a amplitude.'],'image':'ankle-wall.svg','focus':'Tornozelo'},
    {'name':'Alongamento dinâmico do flexor do quadril','time':'45 s por lado','purpose':'Ajuda a movimentar a parte anterior do quadril após longos períodos sentado.','steps':['Ajoelhe com um pé à frente, em posição de passada.','Contraia levemente o glúteo da perna de trás.','Desloque o quadril suavemente para frente, sem arquear a lombar.'],'image':'hip-flexor.svg','focus':'Quadril'},
    {'name':'Mobilidade 90/90 de quadril','time':'8 a 10 repetições','purpose':'Explora rotação interna e externa do quadril.','steps':['Sente-se com os joelhos dobrados e as pernas em posição 90/90.','Gire os joelhos de um lado para o outro com controle.','Use as mãos no chão como apoio, se necessário.'],'image':'hip-9090.svg','focus':'Quadril'},
    {'name':'Elevação de panturrilha com pausa','time':'12 repetições','purpose':'Prepara tornozelos e panturrilhas para suportar carga.','steps':['Fique em pé, apoiado em uma parede ou cadeira.','Suba na ponta dos pés em 2 segundos.','Pause no alto e desça devagar.'],'image':'calf-raise.svg','focus':'Panturrilha'},
    {'name':'Rotação torácica em quatro apoios','time':'8 repetições por lado','purpose':'Trabalha a mobilidade da coluna torácica.','steps':['Fique em quatro apoios, com coluna neutra.','Leve uma mão atrás da cabeça.','Gire o cotovelo em direção ao teto e depois para baixo.'],'image':'thoracic-rotation.svg','focus':'Coluna'},
]

STRENGTH = [
    {'name':'Agachamento goblet','equipment':'Halter ou kettlebell','dose':'3 séries de 8–10','purpose':'Força geral de quadríceps e glúteos.','steps':['Segure o peso junto ao peito.','Desça entre os quadris mantendo os pés apoiados.','Suba empurrando o chão, sem perder o controle.'],'image':'goblet-squat.svg','group':'A · Base de força'},
    {'name':'Levantamento terra romeno','equipment':'Dois halteres','dose':'3 séries de 8–10','purpose':'Fortalece posteriores da coxa e glúteos.','steps':['Segure os halteres à frente das coxas.','Leve o quadril para trás com joelhos levemente flexionados.','Desça mantendo a coluna neutra e retorne contraindo os glúteos.'],'image':'romanian-deadlift.svg','group':'A · Base de força'},
    {'name':'Caminhada lateral com elástico','equipment':'Mini band','dose':'2–3 séries de 10 passos por lado','purpose':'Trabalha glúteo médio e controle do quadril.','steps':['Coloque o elástico acima dos joelhos ou nos tornozelos.','Flexione levemente quadris e joelhos.','Dê passos laterais curtos mantendo tensão no elástico.'],'image':'band-walk.svg','group':'B · Estabilidade para corrida'},
    {'name':'Ponte de glúteos','equipment':'Peso corporal ou halter','dose':'3 séries de 12','purpose':'Desenvolve força de glúteos e extensão do quadril.','steps':['Deite de barriga para cima, joelhos dobrados.','Eleve o quadril até alinhar tronco e coxas.','Pause brevemente e desça com controle.'],'image':'glute-bridge.svg','group':'B · Estabilidade para corrida'},
    {'name':'Panturrilha unilateral','equipment':'Peso corporal ou halter','dose':'3 séries de 10–12 por lado','purpose':'Fortalece panturrilha e capacidade de impulsão.','steps':['Apoie uma mão na parede para equilíbrio.','Suba na ponta de um pé sem girar o tornozelo.','Desça lentamente; progrida para um degrau apenas se controlar bem.'],'image':'single-calf.svg','group':'C · Específico para corrida'},
    {'name':'Step-up baixo','equipment':'Caixa ou degrau baixo','dose':'2–3 séries de 8 por lado','purpose':'Treina força unilateral e controle de apoio.','steps':['Use um degrau baixo e estável.','Suba empurrando o chão com o pé que está no degrau.','Desça devagar, mantendo joelho alinhado com o pé.'],'image':'step-up.svg','group':'C · Específico para corrida'},
    {'name':'Marcha com elástico','equipment':'Elástico de resistência','dose':'2 séries de 30 segundos','purpose':'Trabalha estabilidade do tronco e controle da perna de apoio.','steps':['Prenda o elástico de forma segura ou use uma miniband nos pés.','Marche elevando um joelho de cada vez.','Mantenha tronco estável e movimento controlado.'],'image':'band-march.svg','group':'C · Específico para corrida'},
    {'name':'Leg press 45°','equipment':'Máquina leg press','dose':'3 séries de 8–12','purpose':'Fortalece quadríceps e glúteos com carga guiada, útil para desenvolver força geral das pernas.','steps':['Ajuste o encosto e posicione os pés aproximadamente na largura dos quadris.','Desça somente até onde consiga manter o quadril apoiado e os joelhos confortáveis.','Empurre a plataforma sem travar os joelhos; use carga que permita controle.'],'image':'machine-leg-press.svg','group':'D · Máquinas da academia'},
    {'name':'Mesa flexora','equipment':'Máquina flexora deitada','dose':'3 séries de 10–12','purpose':'Trabalha os músculos posteriores da coxa, importantes para a fase de recuperação da passada.','steps':['Ajuste o rolo próximo à região inferior das panturrilhas, conforme a máquina.','Flexione os joelhos sem tirar o quadril do apoio.','Retorne devagar, sem deixar a carga despencar.'],'image':'machine-leg-curl.svg','group':'D · Máquinas da academia'},
    {'name':'Cadeira flexora','equipment':'Máquina flexora sentada','dose':'2–3 séries de 10–12','purpose':'Outra opção para fortalecer os posteriores da coxa com movimento guiado.','steps':['Ajuste o encosto e alinhe o eixo da máquina à articulação do joelho.','Flexione os joelhos levando o rolo para baixo e para trás.','Volte lentamente, mantendo o movimento confortável.'],'image':'machine-seated-curl.svg','group':'D · Máquinas da academia'},
    {'name':'Cadeira abdutora','equipment':'Máquina abdutora','dose':'2–3 séries de 12–15','purpose':'Fortalece a musculatura lateral do quadril, contribuindo para controle pélvico.','steps':['Sente-se com as costas apoiadas e ajuste a amplitude inicial.','Afaste os joelhos contra a resistência sem impulsionar o tronco.','Retorne devagar, mantendo a tensão durante todo o movimento.'],'image':'machine-hip-abduction.svg','group':'D · Máquinas da academia'},
    {'name':'Panturrilha no leg press','equipment':'Máquina leg press','dose':'3 séries de 12–15','purpose':'Fortalece panturrilhas e sóleo, músculos que suportam carga repetida durante a corrida.','steps':['Posicione apenas a parte da frente dos pés na borda inferior da plataforma.','Estenda os tornozelos elevando os calcanhares com controle.','Desça até uma amplitude confortável, sem quicar ou forçar o tendão.'],'image':'machine-calf-press.svg','group':'D · Máquinas da academia'},
    {'name':'Cadeira extensora','equipment':'Máquina extensora','dose':'2 séries de 10–12, leve','purpose':'Trabalha quadríceps de forma isolada. Use amplitude confortável e carga moderada.','steps':['Ajuste o eixo da máquina à linha do joelho e o rolo acima do tornozelo.','Estenda os joelhos de maneira suave, sem tranco nem bloqueio brusco.','Retorne devagar. Se provocar dor no joelho, interrompa e peça orientação ao profissional.'],'image':'machine-leg-extension.svg','group':'D · Máquinas da academia'}

]

def mobility(request):
    return render(request, 'mobility.html', {'exercises': MOBILITY})

def strength(request):
    return render(request, 'strength.html', {'exercises': STRENGTH})
