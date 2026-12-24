#!/usr/bin/env python3
"""Envia a dica do dia como notificação para o celular. É opcional.

Lê o código que o app gera (secret PUSH_CODIGO no GitHub). Sem o secret, não faz nada.
Para mais aparelhos, cole um código por linha no mesmo secret.
"""
import base64, json, os, pathlib, re, time
from urllib.parse import urlsplit

def ler_dica():
    h = (pathlib.Path(__file__).parent / 'index.html').read_text(encoding='utf-8')
    d = json.loads(re.search(r'/\*TR-INICIO\*/const TR=(.*?);/\*TR-FIM\*/', h, re.S)[1])['dica']
    return dict(titulo=d['manchete'], texto=f"Faça: {d['faca'][0]} Evite: {d['evite'][0]}")

def main():
    codigos = os.environ.get('PUSH_CODIGO', '').split()
    if not codigos: print('Lembrete desligado (não há PUSH_CODIGO).'); return
    from pywebpush import webpush, WebPushException
    u = urlsplit(os.environ.get('SITE') or 'https://github.com')
    site = f'{u.scheme}://{u.netloc}'
    msg = json.dumps(ler_dica(), ensure_ascii=False)
    for n, c in enumerate(codigos, 1):
        try:
            d = json.loads(base64.urlsafe_b64decode(c + '=' * (-len(c) % 4)))
            p = urlsplit(d['s']['endpoint'])
            webpush(d['s'], msg.encode(), vapid_private_key=d['k'], ttl=6*3600, timeout=20,
                    vapid_claims={'sub': site, 'aud': f'{p.scheme}://{p.netloc}', 'exp': int(time.time()) + 12*3600})
            print(f'Aparelho {n}: enviado.')
        except WebPushException as e:
            st = getattr(e.response, 'status_code', None)
            print(f'::warning::Aparelho {n}: não enviado (erro {st}).' + (' O código venceu: desative e ative o lembrete no app e troque o secret.' if st in (403, 404, 410) else ''))
        except Exception as e:
            print(f'::warning::Aparelho {n}: código inválido ou sem conexão ({type(e).__name__}).')

if __name__ == '__main__': main()
