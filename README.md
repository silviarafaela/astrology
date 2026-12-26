# Astrology

Um horóscopo diário pessoal que funciona como app de celular. Tudo é grátis e nada usa IA.

## O que tem aqui

| Arquivo | Para que serve |
| --- | --- |
| `index.html` | O app inteiro: telas, cores e textos |
| `transitos.py` | Calcula o céu do dia, a dica e o mês, e grava no `index.html` |
| `texto_semana.py` | Monta a "energia da semana" com frases prontas |
| `previsoes.py` | As previsões de cada dia: amor, trabalho, dinheiro e mais |
| `textos.py` | As leituras profundas: planetas, Lua, casas e perguntas |
| `notificar.py` | Envia o lembrete diário, se você ligar |
| `manifest.webmanifest`, `icons/` | Nome, cores e ícone do app instalado |
| `sw.js` | Faz o app abrir sem internet |
| `.github/workflows/diario.yml` | O "robô" que atualiza tudo toda manhã (o GitHub pode atrasar) |

## O site

O app está em https://silviarafaela.github.io/astrology/ e se atualiza sozinho.
Para atualizar na hora: **Actions → Atualizar o céu do dia → Run workflow**.

## Instalar no celular

- **iPhone:** abra o site no Safari, toque em Compartilhar e em "Adicionar à Tela de Início".
- **Android:** abra o site no Chrome, toque no menu ⋮ e em "Instalar app".

## Lembrete diário (opcional)

1. No app instalado, na aba Hoje, toque em **Quero receber** e copie o código.
2. Aqui no GitHub: **Settings → Secrets and variables → Actions → New repository secret**.
3. Em Name, escreva `PUSH_CODIGO`. Em Secret, cole o código e salve.

Para testar: **Actions → Atualizar o céu do dia → Run workflow** e marque a opção do lembrete.
Para dois aparelhos, cole um código por linha. Para desligar, apague o secret.
O código é como uma senha: nunca cole em um arquivo do repositório.

## Mudar os textos

- Manchetes, "Faça" e "Evite": listas dentro de `transitos.py` (procure por `M_FLUI` e `LUA_FACA`).
- Leituras completas: `textos.py`.
- Texto da semana: listas no começo de `texto_semana.py`.
- Textos do mapa natal: procure por `FUNDO` no `index.html`.

Fontes: Cormorant Garamond, Nunito Sans e Noto Sans Symbols (licença SIL Open Font License).
