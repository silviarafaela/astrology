#!/usr/bin/env python3
"""Calcula os trânsitos sobre o mapa natal e grava os dados no app.

Uso: python3 transitos.py [AAAA-MM-DD]   (padrão: hoje, no fuso UTC-4)
Requer: pip install astronomy-engine
Escreve o bloco entre /*TR-INICIO*/ e /*TR-FIM*/ em index.html (mesma pasta).
"""
import sys, json, math, re, datetime as dt, pathlib
import astronomy as a
import textos as X
import previsoes as V

HERE = pathlib.Path(__file__).parent
TZ = dt.timezone(dt.timedelta(hours=-4))
SIG = ['Áries','Touro','Gêmeos','Câncer','Leão','Virgem','Libra','Escorpião','Sagitário','Capricórnio','Aquário','Peixes']
MESES = ['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro']
ASC_SIGN = 2  # Gêmeos
PCUSP = [76+53/60, 104+8/60, 132+23/60, 163+15/60, 195+55/60, 227+36/60, 256+53/60, 284+8/60, 312+23/60, 343+15/60, 15+55/60, 47+36/60]

def lon(s, d, m): return s*30 + d + m/60
NATAL = {
 'sol': ('Sol', lon(6,2,6), 'a sua identidade libriana, na casa 5 da criatividade e do prazer'),
 'lua': ('Lua', lon(9,10,15), 'a sua Lua em Capricórnio, na casa 8: suas emoções e a sua necessidade de segurança'),
 'mer': ('Mercúrio', lon(6,27,26), 'Mercúrio, o regente do seu mapa: a sua mente, a sua fala e o seu jeito de aprender'),
 'ven': ('Vênus', lon(5,4,54), 'a sua Vênus em Virgem, na casa 4: afeto, lar e cuidado prático'),
 'mar': ('Marte', lon(9,9,2), 'o seu Marte em Capricórnio: a sua energia, a disciplina e a vontade de agir'),
 'jup': ('Júpiter', lon(3,13,21), 'o seu Júpiter em Câncer, na casa 2: generosidade, recursos e autoestima'),
 'sat': ('Saturno', lon(2,14,57), 'o seu Saturno no Ascendente: responsabilidade e o jeito sério de se apresentar'),
 'ura': ('Urano', lon(10,21,25), 'o seu Urano na casa 9: a sua liberdade de pensar e a sua originalidade'),
 'net': ('Netuno', lon(10,6,8), 'o seu Netuno na casa 9: sonhos, fé e ideais'),
 'plu': ('Plutão', lon(8,12,49), 'o seu Plutão na casa 7: transformações através das relações'),
 'asc': ('Ascendente', lon(2,16,53), 'o seu Ascendente em Gêmeos: corpo, presença e o caminho da vida'),
 'mc':  ('Meio do Céu', lon(11,13,15), 'o seu Meio do Céu em Peixes: carreira, vocação e reputação'),
 'nn':  ('Nodo Norte', lon(3,1,32), 'o seu Nodo Norte em Câncer: o caminho de crescimento rumo ao cuidado'),
}
BODIES = [('sol','Sol','Sun'),('lua','Lua','Moon'),('mer','Mercúrio','Mercury'),('ven','Vênus','Venus'),('mar','Marte','Mars'),
          ('jup','Júpiter','Jupiter'),('sat','Saturno','Saturn'),('ura','Urano','Uranus'),('net','Netuno','Neptune'),('plu','Plutão','Pluto')]
TP = {
 'sol': 'O Sol em trânsito ilumina o tema por alguns dias: bom para perceber e dar atenção.',
 'mer': 'Mercúrio em trânsito traz conversas, ideias, mensagens e decisões do dia a dia.',
 'ven': 'Vênus em trânsito traz afeto, prazer, beleza e vontade de harmonia.',
 'mar': 'Marte em trânsito traz energia, pressa e coragem, e às vezes um pouco de irritação.',
 'jup': 'Júpiter em trânsito expande e abre portas: é uma fase de crescimento, que dura semanas.',
 'sat': 'Saturno em trânsito pede maturidade, foco e paciência: o que for construído agora tende a durar.',
 'ura': 'Urano em trânsito traz mudanças, surpresas e vontade de liberdade, ao longo de meses.',
 'net': 'Netuno em trânsito traz sonho, inspiração e sensibilidade, e às vezes um pouco de névoa.',
 'plu': 'Plutão em trânsito transforma devagar e em profundidade, ao longo de muitos meses.',
}
ASP = [(0,'conj','conjunção','se junta a','O tema fica intenso e em primeiro plano.'),
       (60,'sext','sextil','abre uma porta para','Uma oportunidade leve, que pede um pequeno passo seu.'),
       (90,'quad','quadratura','pressiona','Pode haver atrito, mas é um atrito que faz você se mexer.'),
       (120,'trig','trígono','flui com','As coisas fluem: um bom momento para aproveitar.'),
       (180,'opos','oposição','fica de frente para','Busque equilíbrio, muitas vezes através de outras pessoas.')]
ORB = {'sol':1.5,'mer':1.5,'ven':1.5,'mar':1.5,'jup':2,'sat':2,'ura':1.5,'net':1.5,'plu':1.5}
HOUSE = ['você mesma e o seu corpo','dinheiro, talentos e autoestima','conversas, estudos e o dia a dia','lar, família e raízes',
         'criatividade, prazer e romance','rotina, trabalho e saúde','parcerias e relações','intimidade, recursos compartilhados e transformação',
         'estudos, viagens e visão de mundo','carreira e reputação','amizades e grupos','descanso, bastidores e o inconsciente']

def junta(verb, t):
    if verb == 'se junta a':
        if t.startswith('a sua'): return 'se junta à' + t[1:]
        if t.startswith('o seu'): return 'se junta ao' + t[1:]
    return verb + ' ' + t
def ws_house(l): return (int(l//30) - ASC_SIGN) % 12 + 1
def pl_house(l):
    for i in range(12):
        a0, a1 = PCUSP[i], PCUSP[(i+1) % 12]
        if (l - a0) % 360 < (a1 - a0) % 360: return i+1
    return 12
def elon(body, t): return a.Ecliptic(a.GeoVector(getattr(a.Body, body), t, True)).elon % 360
def fmt(l):
    s = int(l//30); d = l % 30; return f"{int(d)}°{int(round((d-int(d))*60))%60:02d}' {SIG[s]}"
def diff(x, y): return (x - y + 180) % 360 - 180
def at(day, h=12): return a.Time.Make(day.year, day.month, day.day, h+4, 0, 0)  # h horas no fuso UTC-4

def main():
    today = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.datetime.now(TZ).date()
    start, days = today - dt.timedelta(days=7), 49
    steps = [(start + dt.timedelta(hours=6*k)) for k in range(days*4)]
    times = [a.Time.Make(s.year, s.month, s.day, 4 + (k % 4)*6, 0, 0) for k, s in enumerate(steps)]
    tlabel = [(start + dt.timedelta(hours=6*k)) for k in range(days*4)]
    pos = {k: [elon(b, t) for t in times] for k, _, b in BODIES if k != 'lua'}
    events = []
    for k, name, b in BODIES:
        if k == 'lua': continue
        L = pos[k]
        for nk, (nn, nl, ntxt) in NATAL.items():
            for ang, ak, an, verb, tone in ASP:
                targets = [nl + ang] if ang in (0, 180) else [nl + ang, nl - ang]
                for tg in targets:
                    f = [diff(x, tg) for x in L]
                    inorb = [abs(x) <= ORB[k] for x in f]
                    # períodos dentro do orbe
                    i = 0
                    while i < len(f):
                        if inorb[i]:
                            j = i
                            while j + 1 < len(f) and inorb[j+1]: j += 1
                            exact = min(range(i, j+1), key=lambda q: abs(f[q]))
                            ex = [q for q in range(i, j) if f[q] == 0 or f[q]*f[q+1] < 0]
                            events.append(dict(tp=k, tn=name, np=nk, nn=nn, a=ak, an=an,
                                ini=str(tlabel[i]), fim=str(tlabel[j]), exato=[str(tlabel[q]) for q in ex] or None,
                                pico=str(tlabel[exact]), orbe_min=round(abs(f[exact]), 2),
                                txt=f"{name} em trânsito {junta(verb, ntxt)}. {TP[k]} {tone}"))
                            events[-1]['casa_txt'] = f"{name} está passando pela sua casa {ws_house(L[exact])} ({HOUSE[ws_house(L[exact])-1]})." 
                            i = j + 1
                        else: i += 1
    # trânsitos de hoje (orbe atual)
    tnow = at(today)
    now = {}
    for k, name, b in BODIES:
        l = elon(b, tnow)
        tm = today + dt.timedelta(days=1); l2 = elon(b, a.Time.Make(tm.year, tm.month, tm.day, 16, 0, 0))
        now[k] = dict(n=name, lon=round(l, 3), pos=fmt(l), ws=ws_house(l), pl=pl_house(l), r=(diff(l2, l) < 0 and k not in ('sol','lua')))
    active = []
    for e in events:
        if e['ini'] <= str(today) <= e['fim']:
            lt = now[e['tp']]['lon']; nl = NATAL[e['np']][1]; ang = {x[1]: x[0] for x in ASP}[e['a']]
            orb = min(abs(diff(lt, nl + ang)), abs(diff(lt, nl - ang)))
            if orb > ORB[e['tp']]: continue
            tl = [x for x in BODIES if x[0] == e['tp']][0][2]
            t1 = a.Time.Make(today.year, today.month, today.day, 16+0, 0, 0)
            tgts = [nl + ang] if ang in (0, 180) else [nl + ang, nl - ang]
            tg = min(tgts, key=lambda g: abs(diff(lt, g)))
            nxt = None
            if e['tp'] in ('jup','sat','ura','net','plu'):
                prev = diff(lt, tg)
                for dd in range(1, 400):
                    d2 = today + dt.timedelta(days=dd); v = diff(elon(tl, a.Time.Make(d2.year, d2.month, d2.day, 16, 0, 0)), tg)
                    if prev * v <= 0 and abs(v) < 5: nxt = str(d2); break
                    prev = v
            tom = diff(elon(tl, a.Time.Make((today+dt.timedelta(days=1)).year, (today+dt.timedelta(days=1)).month, (today+dt.timedelta(days=1)).day, 16, 0, 0)), tg)
            active.append(dict(e, orbe=round(orb, 2), aplic=abs(tom) < orb, prox_exato=nxt))
    active.sort(key=lambda e: e['orbe'])
    upcoming = sorted([e for e in events if e['exato'] and min(e['exato']) > str(today)], key=lambda e: min(e['exato']))[:14]
    # entradas em signos (= casas por signo inteiro)
    ingress = []
    for k, name, b in BODIES:
        if k == 'lua': continue
        L = pos[k]
        for q in range(len(L)-1):
            if int(L[q]//30) != int(L[q+1]//30) and str(tlabel[q+1]) >= str(today):
                s = int(L[q+1]//30)
                ingress.append(dict(tn=name, tp=k, data=str(tlabel[q+1]), sig=SIG[s], ws=ws_house(L[q+1]),
                    txt=f"{name} entra em {SIG[s]}, a sua casa {ws_house(L[q+1])} ({HOUSE[ws_house(L[q+1])-1]})."))
    # fases da lua
    phases = []
    mq = a.SearchMoonQuarter(at(today, 0))
    for _ in range(6):
        d = mq.time.Utc() - dt.timedelta(hours=4)
        if mq.quarter in (0, 2):
            ml = elon('Moon', mq.time)
            phases.append(dict(tipo='Lua nova' if mq.quarter == 0 else 'Lua cheia', data=str(d.date()), hora=d.strftime('%H:%M'),
                pos=fmt(ml), ws=ws_house(ml), pl=pl_house(ml),
                txt=(f"Lua nova em {SIG[int(ml//30)]} na sua casa {ws_house(ml)}: um bom momento para começar algo ligado a {HOUSE[ws_house(ml)-1]}."
                     if mq.quarter == 0 else
                     f"Lua cheia em {SIG[int(ml//30)]} na sua casa {ws_house(ml)}: algo ligado a {HOUSE[ws_house(ml)-1]} chega a um ponto alto ou se revela.")))
        mq = a.NextMoonQuarter(mq)
    # lua do dia
    lm = now['lua']; moon_ws = lm['ws']

    # semana: hoje + 6 dias
    DIAS = ['segunda','terça','quarta','quinta','sexta','sábado','domingo']
    MOONTIP = {1:'um dia bom para cuidar do corpo e da sua presença',2:'um dia bom para organizar dinheiro e lembrar do seu valor',3:'um dia bom para conversar, escrever e estudar',
               4:'um dia bom para ficar em casa e cuidar do ninho',5:'um dia bom para criar, brincar e fazer algo só por prazer',6:'um dia bom para arrumar a rotina e cuidar da saúde',
               7:'um dia bom para as parcerias e para ouvir o outro',8:'um dia mais intenso e profundo, bom para olhar para dentro',9:'um dia bom para aprender algo novo e ampliar a visão',
               10:'um dia bom para trabalho, metas e o que você mostra ao mundo',11:'um dia bom para amigos e grupos',12:'um dia bom para descansar e recarregar'}
    week = []
    for dd in range(7):
        d = today + dt.timedelta(days=dd); sd = str(d)
        t0 = a.Time.Make(d.year, d.month, d.day, 4, 0, 0); t1 = a.Time.Make(d.year, d.month, d.day, 4+24, 0, 0) if False else a.Time.Make((d+dt.timedelta(days=1)).year, (d+dt.timedelta(days=1)).month, (d+dt.timedelta(days=1)).day, 4, 0, 0)
        m0, m1, mn = elon('Moon', t0), elon('Moon', t1), elon('Moon', at(d))
        ev = []
        if int(m0//30) != int(m1//30):
            s1 = int(m1//30); ev.append(dict(k='lua', ti=f"Lua muda para {SIG[s1]}", t=f"A Lua entra em {SIG[s1]}, a sua casa {ws_house(m1)}: o clima muda para {HOUSE[ws_house(m1)-1]}."))
        for nk in ('sol','lua','mer','ven','mar','jup','sat','asc','mc','nn'):
            nn_, nl, ntxt = NATAL[nk]
            for ang, word in ((0,'passa sobre'),(180,'fica de frente para')):
                tg = (nl + ang) % 360
                if (tg - m0) % 360 < (m1 - m0) % 360:
                    ev.append(dict(k='lua', np=nk, a='conj' if ang == 0 else 'opos', ti=(f"Lua sobre {'a sua' if nk in ('lua','ven') else 'o seu'} {nn_}" if ang == 0 else f"Lua oposta {'à sua' if nk in ('lua','ven') else 'ao seu'} {nn_}"), t=f"Por algumas horas, as emoções tocam {ntxt}."))
        for e in events:
            if e['exato'] and sd in e['exato']:
                ev.append(dict(k=e['a'], tp=e['tp'], np=e['np'], ti=f"{e['tn']} {e['an']} {e['nn']} (exato)", t=e['txt'] + ' ' + e['casa_txt'], big=e['tp'] in ('jup','sat','ura','net','plu')))
        for e in ingress:
            if e['data'] == sd: ev.append(dict(k='sig', ti=f"{e['tn']} entra em {e['sig']}", t=X.ingresso(e['tp'], e['ws'])))
        for e in phases:
            if e['data'] == sd: ev.append(dict(k='fase', ti=e['tipo'], t=e['txt'] + f" (às {e['hora']})"))
        ws = ws_house(mn)
        week.append(dict(data=sd, fase=round((mn - elon('Sun', at(d))) % 360), dia=DIAS[d.weekday()], lua=fmt(mn), sig=SIG[int(mn//30)], ws=ws,
                         txt=f"Lua em {SIG[int(mn//30)]}, casa {ws}: {MOONTIP[ws]}.", ev=ev))
    longos = [e for e in active if e['tp'] in ('jup','sat','ura','net','plu')]

    # ---- dicas do dia (frases curtas, geradas sem IA) ----
    LUA_FACA = {1:'Cuide do corpo: água, alongamento, uma roupa de que você gosta.',2:'Revise gastos ou valorize um talento seu.',3:'Mande aquela mensagem que você está adiando.',
                4:'Arrume um cantinho da casa.',5:'Faça algo só por prazer: desenhar, dançar, brincar.',6:'Organize a rotina de amanhã.',
                7:'Escute alguém próximo com atenção total.',8:'Escreva o que você está sentindo, sem filtro.',9:'Estude 20 minutos do curso.',
                10:'Dê um passo concreto numa meta de trabalho.',11:'Fale com um amigo ou com um grupo.',12:'Durma cedo e desligue as telas.'}
    LUA_EVITE = {1:'Se cobrar pela aparência.',2:'Compras por impulso.',3:'Fofoca e conversas pela metade.',4:'Trazer o trabalho para casa.',
                 5:'Levar tudo a sério demais.',6:'Encher a agenda.',7:'Decidir algo a dois no calor do momento.',8:'Controlar o que não depende de você.',
                 9:'Discutir crenças para ganhar.',10:'Comparar a sua carreira com a dos outros.',11:'Dizer sim a todos os convites.',12:'Se isolar demais.'}
    TENSO = {'sol':('Escolha uma prioridade só.','Teimosia.'),'mer':('Releia antes de enviar.','Responder no impulso.'),'ven':('Peça o que você precisa com carinho.','Agradar para evitar conflito.'),
             'mar':('Gaste energia num treino ou caminhada.','Brigas por pouco.'),'jup':('Corte um excesso.','Prometer demais.'),'sat':('Faça a tarefa difícil primeiro.','Desistir no primeiro obstáculo.'),
             'ura':('Deixe espaço para o imprevisto.','Mudanças bruscas sem pensar.'),'net':('Confirme os detalhes.','Decisões grandes no nevoeiro.'),'plu':('Solte algo que já não serve.','Disputas de poder.')}
    FLUI = {'sol':('Mostre o que você faz bem.',None),'mer':('Converse, estude, escreva.',None),'ven':('Faça um carinho em alguém, ou em você.',None),
            'mar':('Comece aquilo que está parado.',None),'jup':('Diga sim a uma oportunidade.',None),'sat':('Planeje a longo prazo.',None),
            'ura':('Teste um jeito novo.',None),'net':('Medite, ouça música, crie.',None),'plu':('Mergulhe num assunto a fundo.',None)}
    faca, evite = [LUA_FACA[moon_ws]], [LUA_EVITE[moon_ws]]
    for e in active:
        if e['tp'] in ('sol',) and e['np'] == 'sol': continue
        bank = TENSO if e['a'] in ('quad', 'opos') else FLUI if e['a'] in ('trig', 'sext') else (TENSO if e['tp'] in ('sat','plu','mar','net') else FLUI)
        f_, v_ = bank[e['tp']]
        if f_ not in faca and len(faca) < 3: faca.append(f_)
        if v_ and v_ not in evite and len(evite) < 3: evite.append(v_)
    if len(evite) < 2: evite.append('Correr contra o seu próprio ritmo.')
    fast = [e for e in active if e['tp'] in ('sol','mer','ven','mar')]
    ev = (fast or active)[0] if (fast or active) else None
    # Manchetes: uma frase curta para cada ponto do mapa tocado e para cada tom do trânsito.
    M_FLUI = {'sol':'Hoje você brilha sem esforço.','lua':'O seu coração está em casa.','mer':'As palavras chegam fáceis.','ven':'O afeto encontra caminho.',
              'mar':'A sua energia quer rua.','jup':'Cabe mais vida no seu dia.','sat':'Devagar também é avançar.','ura':'Um jeito novo funciona.',
              'net':'Confie no que você sente.','plu':'Algo antigo sai sem doer.','asc':'Você chega e o dia abre.','mc':'O seu trabalho fala por você.','nn':'Um passo pequeno, na direção certa.'}
    M_TENSO = {'sol':'Nem tudo precisa do seu sim.','lua':'Sinta primeiro. Responda depois.','mer':'Nem todo pensamento é um fato.','ven':'Carinho não é concordar com tudo.',
               'mar':'Força não é pressa.','jup':'Menos promessas, mais presença.','sat':'O peso diminui quando você divide.','ura':'O plano mudou. Respire.',
               'net':'Espere a névoa baixar.','plu':'Solte antes de puxar.','asc':'Você não precisa explicar tudo.','mc':'A pressa dos outros não é sua.','nn':'Crescer às vezes aperta.'}
    M_CONJ = {'sol':'Hoje o assunto é você.','lua':'As emoções falam mais alto.','mer':'A sua mente acordou cedo.','ven':'Repare no que é bonito.',
              'mar':'Há fogo nas suas mãos.','jup':'Receba o que é bom.','sat':'Leve a sério o que importa.','ura':'Espere o inesperado.',
              'net':'Sonhe com os pés no chão.','plu':'Vá até o fundo.','asc':'Olhe para você com gentileza.','mc':'Alguém está reparando em você.','nn':'Um encontro com o seu caminho.'}
    M_LUA = {1:'Volte para o seu corpo.',2:'Você vale mais do que produz.',3:'Diga o que ficou guardado.',4:'Faça ninho.',5:'Brinque um pouco.',6:'Uma coisa de cada vez.',
             7:'Escute até o fim.',8:'Nem tudo precisa de resposta hoje.',9:'Olhe mais longe.',10:'Mostre o que você faz.',11:'Chame os seus.',12:'Descansar também conta.'}
    LUA_CONTATO = [x for x in week[0]['ev'] if x['k'] == 'lua' and x.get('np') in ('sol','lua','mer','ven','mar')]
    fast = [e for e in active if e['tp'] in ('sol','mer','ven','mar')]
    banco = lambda asp: M_CONJ if asp == 'conj' else M_FLUI if asp in ('trig','sext') else M_TENSO
    # 1º: trânsito rápido exato hoje; 2º: a Lua tocando um planeta pessoal; 3º: trânsito rápido bem próximo; 4º: a casa da Lua.
    exatos = [e for e in fast if str(today) in (e['exato'] or [])]
    perto = [e for e in fast if e['orbe'] <= 0.6]
    if exatos or (perto and not LUA_CONTATO):
        ev = (exatos or perto)[0]; manchete = banco(ev['a'])[ev['np']]; base = f"{ev['tn']} {ev['an']} {ev['nn']}"; dia_p = X.TRANSITO[ev['tp']][X.tom(ev['a'])] + ' ' + X.PONTO[ev['np']]
    elif LUA_CONTATO:
        ev = LUA_CONTATO[0]; manchete = banco(ev['a'])[ev['np']]; base = ev['ti']; dia_p = X.LUA_TOCA[ev['np']] + ' ' + X.PONTO[ev['np']] + ' ' + X.LUA_TOM[ev['a']]
    else:
        manchete = M_LUA[moon_ws]; base = f"Lua na sua casa {moon_ws}"; dia_p = X.LUA_CASA[moon_ws-1]; ev = None
    lento = next((e for e in longos if not (ev and e['np'] == ev['np'])), None)
    AQUI = {'conj':'em conjunção com','sext':'em sextil com','quad':'em quadratura com','trig':'em trígono com','opos':'em oposição a'}
    SEU = lambda k: ('a sua ' if k in ('lua','ven') else 'o seu ') + NATAL[k][0]
    com = lambda asp, k: (AQUI[asp] + ' ' + SEU(k)).replace(' a a sua',' à sua').replace(' a o seu',' ao seu')
    fundo = (f"Por trás do dia, há um movimento mais lento: {lento['tn']} {com(lento['a'], lento['np'])}. " + X.TRANSITO[lento['tp']][X.tom(lento['a'])]) if lento else 'Por trás do dia, nenhum planeta lento está pressionando o seu mapa. O que você sente hoje tende a passar com a Lua.'
    perg = X.PERGUNTA[ev['np']][1 if X.tom(ev['a']) == 'tenso' else 0] if ev else X.PERGUNTA['lua'][0]
    dica = dict(manchete=manchete, faca=faca[:3], evite=evite[:3], base=base, leitura=[dia_p, fundo], perg=perg)

    # ---- o mês (hoje + 30 dias) ----
    lim = str(today + dt.timedelta(days=30))
    mes = []
    for e in events:
        for x in (e['exato'] or []):
            if str(today) <= x <= lim and e['tp'] != 'lua':
                mes.append(dict(data=x, tipo='asp', a=e['a'], tp=e['tp'], np=e['np'], ti=f"{e['tn']} {e['an']} {e['nn']}", t=e['txt'], lento=e['tp'] in ('jup','sat','ura','net','plu')))
    for e in ingress:
        if e['data'] <= lim: mes.append(dict(data=e['data'], tipo='sig', tp=e['tp'], ws=e['ws'], ti=f"{e['tn']} entra em {e['sig']}", t=e['txt']))
    for e in phases:
        if str(today) <= e['data'] <= lim: mes.append(dict(data=e['data'], tipo='fase', ws=e['ws'], ti=f"{e['tipo']} em {e['pos'].split(' ',1)[1]}", t=e['txt']))
    mes.sort(key=lambda e: e['data'])
    areas = {}
    for e in mes:
        if e['tipo'] == 'asp':
            np_ = [x for x in events if f"{x['tn']} {x['an']} {x['nn']}" == e['ti']][0]['np']
            areas[np_] = areas.get(np_, 0) + 1
    foco = [NATAL[k][0] for k, _ in sorted(areas.items(), key=lambda kv: -kv[1])[:3]]
    sig_l = SIG[int(lm['lon']//30)]
    elong = (lm['lon'] - now['sol']['lon']) % 360
    moon = dict(pos=lm['pos'], ws=lm['ws'], pl=lm['pl'], sig=sig_l, txt=[X.LUA_SIGNO[sig_l], X.LUA_CASA[lm['ws']-1], X.fase(elong)[1]])
    # leituras completas: uma por combinação planeta-aspecto-ponto, usada em todas as telas
    leituras = {}
    casa_de = {}
    for e in events: casa_de[(e['tp'], e['a'], e['np'])] = int(re.search(r'casa (\d+)', e['casa_txt'])[1])
    def ler(tp, asp, np):
        k = f'{tp}-{asp}-{np}'
        if k not in leituras: leituras[k] = X.leitura(tp, asp, np, casa_de[(tp, asp, np)])
    for e in active[:10] + longos: ler(e['tp'], e['a'], e['np'])
    for e in mes:
        if e['tipo'] == 'asp': ler(e['tp'], e['a'], e['np'])
    for d in week:
        d['lua_txt'] = X.LUA_SIGNO[d['sig']] + ' ' + X.LUA_CASA[d['ws']-1]
        for e in d['ev']:
            if e.get('tp'): ler(e['tp'], e['k'], e['np']); e['t'] = ''
            elif e['k'] == 'lua' and e.get('np'): e['t'] = X.LUA_TOCA[e['np']]
    # texto do mês
    e_lista = lambda xs: xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' e ' + xs[-1]
    dia_mes = lambda x: f"{int(x[8:])} de {MESES[int(x[5:7])-1]}"
    mt = []
    top = [k for k, _ in sorted(areas.items(), key=lambda kv: -kv[1])[:2]]
    if top: mt.append(f"O ponto mais tocado do mês é {SEU(top[0])}. {X.PONTO[top[0]]}" + (f" Logo depois vem {SEU(top[1])}. {X.PONTO[top[1]]}" if len(top) > 1 else ''))
    lun = [f"No dia {dia_mes(f['data'])}, a {f['tipo']} em {f['pos'].split(' ', 1)[1]} " + (f"abre espaço para {X.NOVA[f['ws']-1]}. Plante uma intenção simples e deixe que ela cresça no próprio tempo." if f['tipo'] == 'Lua nova' else f"traz à luz {X.CHEIA[f['ws']-1]}. Algo chega ao ponto alto, e fica mais fácil ver o que continua e o que se encerra.") for f in phases if str(today) <= f['data'] <= lim]
    if lun: mt.append(' '.join(lun))
    vistos, ls = set(), []
    for e in longos:
        if e['tp'] not in vistos and len(ls) < 2: vistos.add(e['tp']); ls.append(f"{e['tn']} está {com(e['a'], e['np'])}. {X.TRANSITO[e['tp']][X.tom(e['a'])]} {X.COMO[e['tp']][X.tom(e['a'])]}")
    if ls: mt.append('O tom de fundo vem dos planetas lentos. ' + ' '.join(ls))
    for e in mes:
        if e['tipo'] == 'sig': e['t'] = X.ingresso(e['tp'], e['ws'])
        elif e['tipo'] == 'fase': e['t'] = (f"Bom momento para cultivar {X.NOVA[e['ws']-1]}." if 'nova' in e['ti'] else f"Vem à luz {X.CHEIA[e['ws']-1]}.")
        else: e.pop('t', None)
    upcoming = [dict(e) for e in upcoming]
    for e in active + upcoming:
        for k in ('txt', 'casa_txt'): e.pop(k, None)
    # previsões por área e por momento do dia: hoje + 6 dias
    def tempo(d, h):
        u = dt.datetime(d.year, d.month, d.day) + dt.timedelta(hours=4 + h)
        return a.Time.Make(u.year, u.month, u.day, u.hour, u.minute, 0)
    prev = [V.dia(today + dt.timedelta(days=k), {k_: v[1] for k_, v in NATAL.items()}, elon, tempo, ws_house, SIG) for k in range(7)]
    out = dict(gerado=str(today), agora=now, ativos=active[:10], proximos=upcoming, entradas=sorted(ingress, key=lambda e: e['data'])[:10], fases=phases, lua=moon, semana=week, longos=longos, dica=dica, mes=mes, mes_txt=mt, leituras=leituras, prev=prev, mes_foco=foco)
    js = '/*TR-INICIO*/const TR=' + json.dumps(out, ensure_ascii=False) + ';/*TR-FIM*/'
    p = HERE / 'index.html'; h = p.read_text(encoding='utf-8')
    i, j = h.index('/*TR-INICIO*/'), h.index('/*TR-FIM*/') + len('/*TR-FIM*/')
    p.write_text(h[:i] + js + h[j:], encoding='utf-8')
    print(f"ok {today}: {len(active)} ativos, {len(upcoming)} próximos")

if __name__ == '__main__': main()
