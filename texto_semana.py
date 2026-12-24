#!/usr/bin/env python3
"""Escreve a "energia da semana" sem IA, a partir dos dados que transitos.py gravou no index.html.

Uso: python texto_semana.py     (rode depois de transitos.py)

Como funciona: a função montar() lê TR.semana (os 7 dias), TR.longos (planetas lentos) e
TR.fases (Luas nova e cheia), escolhe frases prontas (aqui e em textos.py) e monta quatro parágrafos.
Para mudar o jeito de falar, edite as frases das listas abaixo.
"""
import datetime as dt, json, pathlib, re
import textos as X

ARQ = pathlib.Path(__file__).parent / 'index.html'
MES = ['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro']
PONTO = {'sol':'o seu Sol','lua':'a sua Lua','mer':'o seu Mercúrio','ven':'a sua Vênus','mar':'o seu Marte','jup':'o seu Júpiter','sat':'o seu Saturno',
         'ura':'o seu Urano','net':'o seu Netuno','plu':'o seu Plutão','asc':'o seu Ascendente','mc':'o seu Meio do Céu','nn':'o seu Nodo Norte'}
PLANETA = {'sol':'o Sol','mer':'Mercúrio','ven':'Vênus','mar':'Marte','jup':'Júpiter','sat':'Saturno','ura':'Urano','net':'Netuno','plu':'Plutão'}
CASA = ['você e o seu corpo','dinheiro, talentos e autoestima','conversas e estudos','lar, família e raízes','criatividade, prazer e romance','rotina e saúde',
        'parcerias','intimidade e transformação','estudos, viagens e visão de mundo','carreira e reputação','amizades e grupos','descanso e recolhimento']
CURTO = ['cuidar do corpo e da sua presença','organizar o dinheiro e lembrar do seu valor','conversar, escrever e estudar','ficar em casa e cuidar do ninho',
         'criar, brincar e fazer algo só por prazer','arrumar a rotina e cuidar da saúde','estar com alguém e escutar','olhar para dentro, sem pressa',
         'aprender algo novo e olhar mais longe','cuidar das metas e mostrar o seu trabalho','encontrar os amigos','descansar e recarregar']
NOME = {'conj':'em conjunção com','sext':'em sextil com','quad':'em quadratura com','trig':'em trígono com','opos':'em oposição a'}
ABERTURA = ['Hoje a Lua está em {sig}, na sua casa {ws}: um bom dia para {curto}.',
            'A Lua em {sig}, na sua casa {ws}, abre a semana com um convite: {curto}.',
            'Com a Lua em {sig}, na sua casa {ws}, o dia pede para {curto}.']
FECHO = ['Não precisa dar conta de tudo: escolha uma coisa e faça com carinho.','Leve só o que fizer sentido, e deixe o resto passar.',
         'Siga no seu ritmo. O céu não tem pressa.','Um passo por dia já é bastante.','Se cansar, descanse. Isso também faz parte.']

def data(s, hoje):
    d = dt.date.fromisoformat(s); return f"{d.day} de {MES[d.month-1]}" + (f" de {d.year}" if d.year != hoje.year and (d - hoje).days > 60 else '')
def com(asp, ponto):  # "em oposição a" + "a sua Lua" = "em oposição à sua Lua"
    v = NOME[asp]
    if v.endswith(' a'): return v[:-1] + ('à' if ponto.startswith('a ') else 'ao') + ponto[1:]
    return f'{v} {ponto}'
def lista(xs): return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' e ' + xs[-1]
def no(dia): return ('no ' if dia in ('sábado','domingo') else 'na ') + dia
def maiusc(s): return s[0].upper() + s[1:]

def montar(TR):
    """Devolve os parágrafos da semana, em português, a partir de TR."""
    hoje = dt.date.fromisoformat(TR['gerado']); n = hoje.toordinal(); S = TR['semana']
    # ---- 1º parágrafo: a Lua do dia e os dias mais movimentados ----
    h = S[0]; p1 = [ABERTURA[n % 3].format(sig=h['sig'], ws=h['ws'], curto=CURTO[h['ws']-1]), X.LUA_SIGNO[h['sig']]]
    casas = []
    for d in S:
        if d['sig'] not in [c['sig'] for c in casas]: casas.append(d)
    for i, d in enumerate(casas[1:]):
        p1.append(f"{maiusc(no(d['dia']))}, ela já está em {d['sig']} e o clima muda para {CASA[d['ws']-1]}." if i == 0 else f"{maiusc(no(d['dia']))}, em {d['sig']}, a atenção vai para {CASA[d['ws']-1]}.")
    # ---- os dias mais movimentados ----
    p2 = []
    exatos = lambda d: [e for e in d['ev'] if e['k'] in NOME and e.get('tp')]
    dias = sorted((d for d in S if exatos(d)), key=lambda d: (-len(exatos(d)), d['data']))[:2]
    dias.sort(key=lambda d: d['data'])
    if not dias: p2.append('Nenhum trânsito fica exato nos próximos dias. É uma semana de céu calmo, boa para manter o ritmo e ouvir o que costuma ficar abafado pela pressa.')
    maior = max(len(exatos(x)) for x in S)
    usados = set()
    for d in dias:
        ev = exatos(d); quando = 'Hoje' if d is h else maiusc(no(d['dia'])); q = len(ev)
        # o destaque é o primeiro trânsito que ainda não apareceu com o mesmo tom
        e = next((x for x in ev if (x['tp'], X.tom(x['k'])) not in usados), ev[0]); t = X.tom(e['k'])
        nome = f"{PLANETA[e['tp']]} {com(e['k'], PONTO[e['np']])}"
        pico = q > 1 and q == maior and sum(len(exatos(x)) == q for x in S) == 1
        p2.append(f"{quando} é o dia mais cheio, com {q} trânsitos exatos. O destaque é {nome}." if pico else f"{quando}, o destaque é {nome}.")
        if (e['tp'], t) not in usados: p2.append(X.TRANSITO[e['tp']][t] + ' ' + X.COMO[e['tp']][t])
        usados.add((e['tp'], t))
    # ---- Lua nova ou cheia ----
    p3 = []
    f = next((f for f in TR['fases'] if f['data'] >= TR['gerado']), None)
    if f:
        falta = (dt.date.fromisoformat(f['data']) - hoje).days; sig = f['pos'].split(' ', 1)[1]; nova = f['tipo'] == 'Lua nova'
        quando = 'Hoje tem' if falta == 0 else 'Amanhã tem' if falta == 1 else f"{maiusc(no(S[falta]['dia']))} tem" if falta < 7 else f"A próxima virada é em {data(f['data'], hoje)}, com"
        p3.append(f"{quando} {f['tipo']} em {sig}, na sua casa {f['ws']}. " + (f"É um convite para semear {X.NOVA[f['ws']-1]}." if nova else f"Ela traz à luz {X.CHEIA[f['ws']-1]}."))
        p3.append(('Até lá, a Lua mingua: termine o que está aberto e abra espaço.' if nova else 'Até lá, a Lua cresce: alimente o que você já começou.') if falta > 1 else ('Escreva a sua intenção em uma frase só.' if nova else 'Repare no que transborda, sem precisar resolver tudo na mesma noite.'))
    # ---- os planetas lentos ----
    p4 = []; vistos, lentos = set(), []
    for e in TR['longos']:
        if e['tp'] not in vistos: vistos.add(e['tp']); lentos.append(e)
    for i, e in enumerate(lentos[:2]):
        t = X.tom(e['a']); fr = f"{PLANETA[e['tp']]} está {com(e['a'], PONTO[e['np']])}"
        if e.get('prox_exato') and (dt.date.fromisoformat(e['prox_exato']) - hoje).days <= 60: fr += f", exato em {data(e['prox_exato'], hoje)}"
        txt = X.TRANSITO[e['tp']][t] if (e['tp'], t) not in usados else ''
        p4.append(('Por baixo de tudo, ' if i == 0 else 'Ao mesmo tempo, ') + fr + '. ' + (X.PONTO[e['np']] + ' ' if i == 0 else '') + txt)
    if not lentos: p4.append('Nenhum planeta lento está pressionando o seu mapa agora, então o pano de fundo é leve.')
    p4.append(FECHO[n % len(FECHO)])
    return [' '.join(x.strip() for x in p if x.strip()) for p in (p1, p2, p3, p4) if p]

def main():
    h = ARQ.read_text(encoding='utf-8')
    TR = json.loads(re.search(r'/\*TR-INICIO\*/const TR=(.*?);/\*TR-FIM\*/', h, re.S)[1])
    txt = montar(TR)
    js = '/*TS-INICIO*/const TS=' + json.dumps(dict(data=TR['gerado'], txt=txt), ensure_ascii=False) + ';/*TS-FIM*/'
    i, j = h.index('/*TS-INICIO*/'), h.index('/*TS-FIM*/') + len('/*TS-FIM*/')
    ARQ.write_text(h[:i] + js + h[j:], encoding='utf-8')
    print('ok, texto da semana:\n\n' + '\n\n'.join(txt))

if __name__ == '__main__': main()
