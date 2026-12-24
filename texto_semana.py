#!/usr/bin/env python3
"""Escreve a "energia da semana" sem IA, a partir dos dados que transitos.py gravou no index.html.

Uso: python texto_semana.py     (rode depois de transitos.py)

Como funciona: a função montar() lê TR.semana (os 7 dias), TR.longos (planetas lentos) e
TR.fases (Luas nova e cheia), escolhe frases prontas e monta dois parágrafos.
Para mudar o jeito de falar, edite as frases das listas abaixo.
"""
import datetime as dt, json, pathlib, re

ARQ = pathlib.Path(__file__).parent / 'index.html'
MES = ['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro']
PONTO = {'sol':'o seu Sol','lua':'a sua Lua','mer':'o seu Mercúrio','ven':'a sua Vênus','mar':'o seu Marte','jup':'o seu Júpiter','sat':'o seu Saturno',
         'ura':'o seu Urano','net':'o seu Netuno','plu':'o seu Plutão','asc':'o seu Ascendente','mc':'o seu Meio do Céu','nn':'o seu Nodo Norte'}
PLANETA = {'sol':'o Sol','mer':'Mercúrio','ven':'Vênus','mar':'Marte','jup':'Júpiter','sat':'Saturno','ura':'Urano','net':'Netuno','plu':'Plutão'}
ASPECTO = {'conj':'se junta a','sext':'abre uma porta para','quad':'aperta um pouco','trig':'flui com','opos':'fica de frente para'}
CONSELHO = {'conj':'É um dia para estar presente.','sext':'Vale dar um passo pequeno.','quad':'Vá com calma e deixe folga na agenda.',
            'trig':'Aproveite, porque as coisas tendem a andar.','opos':'Escute o outro lado antes de decidir.'}
CASA = ['você e o seu corpo','dinheiro, talentos e autoestima','conversas e estudos','lar, família e raízes','criatividade, prazer e romance','rotina e saúde',
        'parcerias','intimidade e transformação','estudos, viagens e visão de mundo','carreira e reputação','amizades e grupos','descanso e recolhimento']
CURTO = ['cuidar do corpo e da sua presença','organizar o dinheiro e lembrar do seu valor','conversar, escrever e estudar','ficar em casa e cuidar do ninho',
         'criar, brincar e fazer algo só por prazer','arrumar a rotina e cuidar da saúde','estar com alguém e escutar','olhar para dentro, sem pressa',
         'aprender algo novo e olhar mais longe','cuidar das metas e mostrar o seu trabalho','encontrar os amigos','descansar e recarregar']
NOME = {'conj':'em conjunção com','sext':'em sextil com','quad':'em quadratura com','trig':'em trígono com','opos':'em oposição a'}
LENTO = {'jup':'segue alargando o caminho','sat':'pede paciência e constância','ura':'continua trazendo ar fresco',
         'net':'deixa tudo um pouco mais sensível e enevoado','plu':'trabalha em silêncio e transforma devagar'}
ABERTURA = ['Hoje a Lua está em {sig}, na sua casa {ws}: um bom dia para {curto}.',
            'A Lua em {sig}, na sua casa {ws}, abre a semana com um convite: {curto}.',
            'Com a Lua em {sig}, na sua casa {ws}, o dia pede para {curto}.']
FECHO = ['Não precisa dar conta de tudo: escolha uma coisa e faça com carinho.','Leve só o que fizer sentido, e deixe o resto passar.',
         'Siga no seu ritmo. O céu não tem pressa.','Um passo por dia já é bastante.','Se cansar, descanse. Isso também faz parte.']

def data(s, hoje):
    d = dt.date.fromisoformat(s); return f"{d.day} de {MES[d.month-1]}" + (f" de {d.year}" if d.year != hoje.year and (d - hoje).days > 60 else '')
def junta(verbo, ponto):  # "se junta a" + "a sua Lua" = "se junta à sua Lua"
    if verbo == 'se junta a': return 'se junta ' + ('à' if ponto.startswith('a ') else 'ao') + ponto[1:]
    return f'{verbo} {ponto}'
def com(asp, ponto):  # "em oposição a" + "a sua Lua" = "em oposição à sua Lua"
    v = NOME[asp]
    if v.endswith(' a'): return v[:-1] + ('à' if ponto.startswith('a ') else 'ao') + ponto[1:]
    return f'{v} {ponto}'
def lista(xs): return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' e ' + xs[-1]
def no(dia): return ('no ' if dia in ('sábado','domingo') else 'na ') + dia
def maiusc(s): return s[0].upper() + s[1:]

def montar(TR):
    """Devolve dois parágrafos em português a partir de TR."""
    hoje = dt.date.fromisoformat(TR['gerado']); n = hoje.toordinal(); S = TR['semana']
    # ---- 1º parágrafo: a Lua do dia e os dias mais movimentados ----
    h = S[0]; p1 = [ABERTURA[n % 3].format(sig=h['sig'], ws=h['ws'], curto=CURTO[h['ws']-1])]
    muda = next((d for d in S[1:] if d['sig'] != h['sig']), None)
    if muda: p1.append(f"{maiusc(no(muda['dia']))}, ela já está em {muda['sig']} e o clima muda para {CASA[muda['ws']-1]}.")
    exatos = lambda d: [e for e in d['ev'] if e['k'] in ASPECTO]
    dias = sorted((d for d in S if exatos(d)), key=lambda d: (-len(exatos(d)), d['data']))[:2]
    dias.sort(key=lambda d: d['data'])
    if not dias: p1.append('Nenhum trânsito fica exato nos próximos dias: é uma semana de céu calmo, boa para manter o ritmo.')
    for i, d in enumerate(dias):
        ev = exatos(d)[:2]; quando = 'Hoje' if d is h else 'Nesse mesmo dia' if d is muda and i == 0 else maiusc(no(d['dia']))
        frases = lista([('' if k and ev[k-1]['tp'] == e['tp'] else PLANETA[e['tp']] + ' ') + junta(ASPECTO[e['k']], PONTO[e['np']]) for k, e in enumerate(ev)])
        q = len(exatos(d))
        intro = f"{quando}, o {'' if quando[:2] == 'Ne' else 'dia '}mais cheio da semana, são {q} trânsitos exatos: " if q > 1 and q == max(len(exatos(x)) for x in S) and sum(len(exatos(x)) == q for x in S) == 1 else f"{quando}, "
        c = CONSELHO[ev[0]['k']]
        p1.append(intro + frases + '.' + ('' if any(c in x for x in p1) else ' ' + c))
    # ---- 2º parágrafo: Lua nova ou cheia e os planetas lentos ----
    p2 = []
    fase = next((f for f in TR['fases'] if f['data'] >= TR['gerado']), None)
    if fase:
        falta = (dt.date.fromisoformat(fase['data']) - hoje).days; sig = fase['pos'].split(' ', 1)[1]; nova = fase['tipo'] == 'Lua nova'
        quando = 'Hoje tem' if falta == 0 else 'Amanhã tem' if falta == 1 else f"{maiusc(no(S[falta]['dia']))} tem" if falta < 7 else f"A próxima virada é em {data(fase['data'], hoje)}, com"
        p2.append(f"{quando} {fase['tipo']} em {sig}, na sua casa {fase['ws']}. " + (f"É hora de plantar uma intenção sobre {CASA[fase['ws']-1]}." if nova else f"Algo sobre {CASA[fase['ws']-1]} chega ao ponto alto."))
    vistos, lentos = set(), []
    for e in TR['longos']:
        if e['tp'] not in vistos: vistos.add(e['tp']); lentos.append(e)
    for i, e in enumerate(lentos[:2]):
        f = f"{PLANETA[e['tp']]}, {com(e['a'], PONTO[e['np']])}, {LENTO[e['tp']]}"
        if e.get('prox_exato') and (dt.date.fromisoformat(e['prox_exato']) - hoje).days <= 60: f += f" (exato em {data(e['prox_exato'], hoje)})"
        p2.append(('Por baixo de tudo, ' if i == 0 else 'Ao mesmo tempo, ') + f + '.')
    if not lentos: p2.append('Nenhum planeta lento está pressionando o seu mapa agora, então o pano de fundo é leve.')
    p2.append(FECHO[n % len(FECHO)])
    return [' '.join(p1), ' '.join(p2)]

def main():
    h = ARQ.read_text(encoding='utf-8')
    TR = json.loads(re.search(r'/\*TR-INICIO\*/const TR=(.*?);/\*TR-FIM\*/', h, re.S)[1])
    txt = montar(TR)
    js = '/*TS-INICIO*/const TS=' + json.dumps(dict(data=TR['gerado'], txt=txt), ensure_ascii=False) + ';/*TS-FIM*/'
    i, j = h.index('/*TS-INICIO*/'), h.index('/*TS-FIM*/') + len('/*TS-FIM*/')
    ARQ.write_text(h[:i] + js + h[j:], encoding='utf-8')
    print('ok, texto da semana:\n\n' + '\n\n'.join(txt))

if __name__ == '__main__': main()
