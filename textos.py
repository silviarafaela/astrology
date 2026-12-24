"""Os textos do app. Tudo aqui foi escrito antes; os scripts só escolhem e combinam, sem IA.

Para mudar o jeito de falar, edite as frases. Siglas dos pontos:
sol, lua, mer (Mercúrio), ven (Vênus), mar (Marte), jup (Júpiter), sat (Saturno), ura (Urano),
net (Netuno), plu (Plutão), asc (Ascendente), mc (Meio do Céu), nn (Nodo Norte).
Tons: conj = conjunção; flui = trígono e sextil; tenso = quadratura e oposição.
"""
def tom(asp): return 'conj' if asp == 'conj' else 'flui' if asp in ('trig', 'sext') else 'tenso'

# O que cada planeta em trânsito traz, por tom
TRANSITO = {
 'sol': {'conj':'O Sol acende uma luz bem em cima deste ponto. Por alguns dias, este assunto deixa de ser pano de fundo e pede que você olhe para ele de frente.',
         'flui':'O Sol ilumina este ponto por um ângulo gentil. O que você já é encontra espaço para aparecer, sem que seja preciso forçar.',
         'tenso':'O Sol joga luz justamente onde há uma diferença entre o que você quer e o que está vivendo. Incomoda um pouco, mas é o tipo de incômodo que mostra o que precisa de ajuste.'},
 'mer': {'conj':'Mercúrio encosta neste ponto e a mente não larga o assunto. Conversas, mensagens e ideias giram em torno dele, e nomear o que você sente já é metade do caminho.',
         'flui':'Mercúrio abre uma via de conversa com esta parte do mapa. Fica mais fácil encontrar a palavra certa, entender o que estava confuso e fazer perguntas boas.',
         'tenso':'Mercúrio cutuca este ponto e a cabeça acelera. Mal-entendidos nascem mais da pressa do que da intenção, e a mente pode tentar resolver pela lógica algo que é do coração.'},
 'ven': {'conj':'Vênus pousa aqui e suaviza tudo o que toca. Há mais vontade de beleza, de prazer e de aproximação, e fica mais fácil perceber o que tem valor para você.',
         'flui':'Vênus passa por aqui de mãos abertas. O afeto circula, as gentilezas voltam, e o que é bom pode ser recebido sem culpa.',
         'tenso':'Vênus mostra a distância entre o que você deseja e o que aceita para manter a paz. Pode aparecer carência, comparação ou um sim que por dentro era não.'},
 'mar': {'conj':'Marte chega com fogo. A energia sobe, a paciência encurta, e aquilo que você vinha adiando ganha urgência.',
         'flui':'Marte empurra a favor. A vontade encontra caminho no corpo e a ação sai mais limpa, com menos discussão interna.',
         'tenso':'Marte pressiona e procura uma saída. Se a força não tiver destino, vira irritação; se tiver, vira coragem para colocar um limite ou começar algo difícil.'},
 'jup': {'conj':'Júpiter abre uma porta grande neste ponto, e isso não acontece todo ano. O que é tocado agora quer crescer, aprender e acreditar mais.',
         'flui':'Júpiter alarga o caminho com naturalidade. Aparecem convites, professores, boas conversas e uma confiança que ajuda a dar o passo.',
         'tenso':'Júpiter aumenta o volume de tudo, inclusive dos excessos. A vontade de abraçar o mundo é bonita, mas pede medida para não virar promessa que pesa depois.'},
 'sat': {'conj':'Saturno para em cima deste ponto e pergunta: isto é sólido? É um tempo de responsabilidade e de verdade, em que o essencial fica e o resto perde a força.',
         'flui':'Saturno oferece apoio firme. O esforço rende, a disciplina pesa menos, e o que você organiza agora tende a durar.',
         'tenso':'Saturno aperta este ponto para testar a estrutura. Pode vir cansaço, demora ou a sensação de estar fazendo sozinha. Não é castigo: é o mapa mostrando onde falta base, descanso ou limite.'},
 'ura': {'conj':'Urano sacode este ponto e acorda o que estava no automático. Partes antigas da sua história podem deixar de caber, às vezes de um dia para o outro.',
         'flui':'Urano traz ar fresco sem derrubar a casa. Há espaço para experimentar, mudar de ideia e descobrir um jeito mais livre de ser você.',
         'tenso':'Urano balança o que parecia certo. A inquietação que surge costuma ser um pedido de liberdade que ainda não encontrou forma.'},
 'net': {'conj':'Netuno dissolve os contornos deste ponto. A sensibilidade e a imaginação crescem, e as certezas ficam mais porosas.',
         'flui':'Netuno afina a intuição. Sonhos, arte, silêncio e compaixão falam mais alto, e você percebe o que não foi dito.',
         'tenso':'Netuno espalha névoa por aqui. É fácil idealizar, se confundir ou carregar o que é do outro. A clareza volta, só que devagar.'},
 'plu': {'conj':'Plutão desce até a raiz deste ponto. É uma transformação lenta e profunda, em que algo termina para que uma versão mais verdadeira possa nascer.',
         'flui':'Plutão dá acesso a uma força que estava guardada. Dá para mexer em assuntos profundos sem se perder neles.',
         'tenso':'Plutão pressiona o que você tenta controlar. Podem surgir temas de poder, medo ou apego, e a saída quase nunca é apertar mais.'}}

COMO = {
 'sol': {'conj':'Escolha uma coisa que represente você e faça com presença.','flui':'Mostre algo que você fez, mesmo que ainda não esteja perfeito.','tenso':'Antes de se explicar, pergunte o que você quer de verdade. Uma prioridade só já basta.'},
 'mer': {'conj':'Escreva o que está girando na cabeça. No papel, o pensamento diminui de tamanho.','flui':'É uma boa hora para estudar, propor, perguntar e retomar uma conversa.','tenso':'Leia duas vezes, responda depois e confirme o que o outro quis dizer.'},
 'ven': {'conj':'Dê espaço para o que é bonito: uma mesa arrumada, uma música, um encontro sem pressa.','flui':'Aceite o carinho que vier e ofereça o seu de um jeito concreto.','tenso':'Diga o que você precisa com delicadeza, antes que vire mágoa.'},
 'mar': {'conj':'Mexa o corpo antes de decidir. Depois, use essa força em uma tarefa com começo e fim.','flui':'Comece. O primeiro passo está mais leve do que parece.','tenso':'Gaste a energia em movimento e deixe a conversa difícil para quando o corpo acalmar.'},
 'jup': {'conj':'Diga sim ao que faz você crescer, e escolha um caminho em vez de cinco.','flui':'Peça, inscreva-se, viaje, estude. A resposta tende a ser mais generosa.','tenso':'Corte um excesso e mantenha uma promessa. Crescer também é saber parar.'},
 'sat': {'conj':'Faça menos e faça bem. O que for simples e constante vai sustentar você.','flui':'Monte uma rotina pequena e repita. É assim que este trânsito dá frutos.','tenso':'Divida o peso em partes, peça ajuda com clareza e respeite o seu cansaço.'},
 'ura': {'conj':'Deixe folga nos planos e observe o que você já não consegue fingir que serve.','flui':'Teste um jeito novo em algo pequeno e veja como o corpo responde.','tenso':'Mude uma peça de cada vez. Liberdade não precisa ser ruptura.'},
 'net': {'conj':'Crie, descanse, medite, e deixe as decisões grandes para um dia de mais nitidez.','flui':'Anote os sonhos, ouça música, siga a primeira intuição.','tenso':'Confira os fatos, durma bem e não assine nada no meio da névoa.'},
 'plu': {'conj':'Solte aos poucos. O que é seu de verdade não vai embora.','flui':'Vá mais fundo num assunto que você costuma contornar: terapia, escrita ou uma conversa honesta.','tenso':'Pergunte o que você teme perder. Muitas vezes o medo diminui quando tem nome.'}}
DURA = {'sol':'Dura cerca de três dias.','mer':'Dura de dois a três dias, ou mais se Mercúrio estiver retrógrado.','ven':'Dura cerca de três dias.','mar':'Dura mais ou menos uma semana.',
        'jup':'Dura algumas semanas e pode voltar ao longo do ano.','sat':'Dura algumas semanas e costuma voltar em até três passagens.','ura':'Vai e volta ao longo de um ano, ou um pouco mais.',
        'net':'Vai e volta ao longo de um a dois anos.','plu':'Vai e volta ao longo de um a dois anos.'}

# O que está em jogo em cada ponto do mapa natal
PONTO = {
 'sol':'O seu Sol em Libra, na casa 5, aprende quem é na relação com o outro e ao criar algo com beleza. O desafio de sempre é não se perder tentando agradar: a harmonia que vale é aquela em que você também cabe.',
 'lua':'A sua Lua em Capricórnio, na casa 8, sente fundo e mostra pouco. Ela busca segurança em estrutura e em confiança construída com o tempo, e às vezes esquece que pedir colo não é fraqueza.',
 'mer':'Mercúrio rege o seu mapa inteiro, porque rege o seu Ascendente. Em Libra, na casa 5, ele pensa em diálogo, pesa os dois lados e aprende brincando. Quando ele se mexe, você sente em tudo.',
 'ven':'A sua Vênus em Virgem, na casa 4, ama com as mãos: cuida, repara, conserta, prepara. O cuidado é o seu idioma, e a tarefa é não transformar amor em autocrítica nem em serviço sem fim.',
 'mar':'O seu Marte em Capricórnio, na casa 8, está exaltado: tem fôlego, estratégia e paciência para o que é difícil. Colado na Lua, ele age quando sente, por isso a sua força e a sua emoção andam juntas.',
 'jup':'O seu Júpiter em Câncer, na casa 2, cresce quando há acolhimento. Ele liga abundância a valor próprio: quanto mais você reconhece o que tem e o que sabe, mais as coisas se abrem.',
 'sat':'O seu Saturno em Gêmeos está colado no Ascendente. É ele que dá seriedade à sua presença e peso às suas palavras, e que às vezes cobra de você uma maturidade que ninguém pediu.',
 'ura':'O seu Urano em Aquário, na casa 9, é a parte que pensa por conta própria. Ele questiona crenças prontas e precisa de ar, de estudo e de horizonte.',
 'net':'O seu Netuno em Aquário, na casa 9, sonha com um mundo mais justo e procura sentido além do visível. É a sua fé, na forma que ela tiver.',
 'plu':'O seu Plutão em Sagitário, na casa 7, faz dos encontros um lugar de transformação. As pessoas importantes mudam você, e você muda as pessoas.',
 'asc':'O seu Ascendente em Gêmeos é a porta de entrada: a curiosidade, a conversa, o jeito leve de chegar, com Saturno logo ao lado pedindo profundidade.',
 'mc':'O seu Meio do Céu em Peixes aponta para uma vocação feita de imaginação e cuidado. O trabalho precisa ter alma para fazer sentido, e o reconhecimento cresce quando você confia nessa sensibilidade.',
 'nn':'O seu Nodo Norte em Câncer, na casa 2, aponta para onde você cresce: menos controle, mais ternura, e um valor próprio que não depende de desempenho.'}
PERGUNTA = {
 'sol':('Onde você pode brilhar hoje sem pedir licença?','Que parte sua some quando você tenta agradar todo mundo?'),
 'lua':('O que faz você se sentir em casa dentro de si?','De que você está dando conta sem ninguém saber?'),
 'mer':('Que conversa abriria um caminho novo?','O que é fato, e o que é história que a sua mente contou?'),
 'ven':('Que cuidado pequeno faria diferença hoje?','Onde o cuidado virou cobrança?'),
 'mar':('O que você faria agora se confiasse na sua força?','Essa raiva está protegendo o quê?'),
 'jup':('O que você já tem, e ainda não reconheceu como riqueza?','O que você está aumentando para não sentir falta?'),
 'sat':('Que compromisso com você merece ser cumprido?','Que peso você carrega que já pode ser dividido?'),
 'ura':('Que ideia sua ainda parece ousada demais?','De que você precisa se libertar com calma, em vez de fugir?'),
 'net':('O que a sua intuição está dizendo baixinho?','O que você está idealizando para não ver?'),
 'plu':('O que em você está pronto para virar outra coisa?','O que aconteceria se você soltasse um pouco o controle?'),
 'asc':('Como você quer chegar nos lugares daqui para a frente?','Que versão sua você ainda apresenta por hábito?'),
 'mc':('Que trabalho faria sentido mesmo sem aplauso?','De quem é a expectativa que você está tentando cumprir?'),
 'nn':('Qual seria o próximo passo mais gentil?','O que é confortável, mas já não faz você crescer?')}
CASA_TR = ['Ele passa pela sua casa 1, então o efeito aparece no corpo, no humor e no jeito como você se apresenta.',
 'Ele passa pela sua casa 2, então o assunto encosta em dinheiro, talentos e no valor que você se dá.',
 'Ele passa pela sua casa 3, então tudo chega por conversas, mensagens, estudos e pequenos trajetos.',
 'Ele passa pela sua casa 4, então o cenário é o lar, a família e as memórias que formaram você.',
 'Ele passa pela sua casa 5, então a vida acontece no que você cria, no prazer e nos afetos do coração.',
 'Ele passa pela sua casa 6, então o caminho é a rotina, o trabalho de cada dia e o cuidado com o corpo.',
 'Ele passa pela sua casa 7, então os outros funcionam como espelho: parcerias, acordos e encontros.',
 'Ele passa pela sua casa 8, então o terreno é íntimo: confiança, trocas profundas e o que precisa ser transformado.',
 'Ele passa pela sua casa 9, então a resposta pode vir de um livro, de uma viagem ou de uma ideia maior.',
 'Ele passa pela sua casa 10, então o tema fica visível: trabalho, reputação e o que você quer construir.',
 'Ele passa pela sua casa 11, então amigos, grupos e projetos para o futuro entram na história.',
 'Ele passa pela sua casa 12, então muito acontece por dentro, em sonhos, pausas e silêncios.']

# A Lua do dia
LUA_SIGNO = {
 'Áries':'A Lua em Áries sente rápido e quer agir na hora. A emoção vem quente e passa logo, desde que tenha por onde sair.',
 'Touro':'A Lua em Touro pede calma, comida boa e corpo presente. Está à vontade aqui, e o que é simples conforta mais.',
 'Gêmeos':'A Lua em Gêmeos sente conversando. O humor muda com as notícias, e a leveza ajuda a digerir o que está pesado.',
 'Câncer':'A Lua em Câncer está em casa. As emoções sobem como maré, a memória fica sensível e o coração procura colo, ou alguém para acolher.',
 'Leão':'A Lua em Leão quer calor e reconhecimento. O coração fica generoso, dramático e pronto para brincar.',
 'Virgem':'A Lua em Virgem acalma quando arruma. Cuidar dos detalhes traz alívio, desde que a autocrítica não tome a frente.',
 'Libra':'A Lua em Libra procura harmonia. O clima dos outros afeta mais, e um pouco de beleza reequilibra o dia.',
 'Escorpião':'A Lua em Escorpião não aceita superfície. As emoções ficam intensas e pedem verdade, mesmo em silêncio.',
 'Sagitário':'A Lua em Sagitário precisa de horizonte. O ânimo melhora com movimento, riso e uma boa ideia.',
 'Capricórnio':'A Lua em Capricórnio segura a emoção e resolve o que precisa ser resolvido. É o signo da sua Lua natal, então este clima é bem conhecido: competente por fora, sensível por dentro.',
 'Aquário':'A Lua em Aquário toma distância para entender o que sente. Amigos, ideias e um pouco de espaço fazem bem.',
 'Peixes':'A Lua em Peixes absorve tudo ao redor. A sensibilidade cresce, os limites afinam, e arte ou silêncio funcionam como remédio.'}
LUA_CASA = ['Na sua casa 1, tudo passa primeiro pelo corpo. Repare em como você acordou, no que veste, no tom da sua voz: a emoção está na pele e os outros percebem.',
 'Na sua casa 2, o sentimento se mistura com segurança. Pode bater vontade de comprar, guardar ou conferir as contas, quando a pergunta de fundo é quanto você acredita que vale.',
 'Na sua casa 3, a emoção quer virar palavra. Uma mensagem, uma caminhada no bairro ou algumas linhas no caderno ajudam a organizar o que está solto.',
 'Na sua casa 4, o coração se recolhe. Lembranças, família e o seu próprio canto pedem atenção, e ficar em casa pode ser exatamente o necessário.',
 'Na sua casa 5, a alma quer brincar. É onde mora o seu Sol, por isso criar algo, mesmo pequeno, devolve o brilho.',
 'Na sua casa 6, o bem-estar está nas coisas miúdas: a comida, o sono, a mesa em ordem. Cuidar da rotina é uma forma de cuidar do que você sente.',
 'Na sua casa 7, o outro mexe mais com você. Uma conversa olho no olho pode mostrar algo que, em silêncio, não apareceria.',
 'Na sua casa 8, a emoção desce ao porão. É onde mora a sua Lua natal, então os sentimentos ficam mais densos, e a confiança vira o tema.',
 'Na sua casa 9, o coração quer sentido. Estudar, conversar sobre a vida ou planejar uma viagem amplia o que estava apertado.',
 'Na sua casa 10, o que você sente fica mais visível. O trabalho ganha carga emocional, e vale lembrar que o seu valor não é o seu desempenho.',
 'Na sua casa 11, os amigos fazem bem. Estar com gente que pensa no futuro com você muda o humor do dia.',
 'Na sua casa 12, o mundo de fora cansa mais rápido. Descanso, sonho e solidão escolhida recarregam o que ninguém vê.']
FASES = [('Lua nova','É Lua nova: começo de ciclo, pouca luz e muita semente. Vale plantar uma intenção, sem cobrar resultado.'),
 ('Lua crescente','A Lua está crescente: a intenção pede o primeiro gesto concreto, mesmo tímido.'),
 ('Quarto crescente','É quarto crescente: aparece um obstáculo e, com ele, a decisão de continuar. Foi nesta fase que você nasceu, então ela tem um jeito familiar.'),
 ('Crescente gibosa','A Lua está quase cheia: é hora de ajustar os detalhes e confiar no processo.'),
 ('Lua cheia','É Lua cheia: o que estava escondido aparece, e as emoções chegam ao ponto alto. Veja, sinta, e não decida tudo hoje.'),
 ('Minguante gibosa','A Lua começou a minguar: é tempo de entender o que aconteceu e de compartilhar o que você aprendeu.'),
 ('Quarto minguante','É quarto minguante: solte um hábito, um peso ou uma expectativa que já cumpriu o seu papel.'),
 ('Lua minguante','A Lua está no fim do ciclo: descanse, encerre e deixe espaço vazio para o que vem.')]
def fase(e):
    lim = [12, 78, 102, 168, 192, 258, 282, 348]
    for i, l in enumerate(lim):
        if e < l: return FASES[i]
    return FASES[0]
LUA_TOCA = {
 'sol':'Por algumas horas, o que você sente conversa com quem você é.','lua':'A Lua do céu conversa com a sua Lua de nascimento, e sentimentos antigos podem voltar à superfície.',
 'mer':'A emoção chega até a sua mente e pede palavras.','ven':'A Lua encosta na sua forma de amar e de receber cuidado.',
 'mar':'A emoção acende a sua vontade de agir.','jup':'A Lua toca a sua parte mais generosa.','sat':'A Lua encontra a sua parte mais exigente.',
 'asc':'A Lua passa pelo eixo da sua presença.','mc':'A Lua toca o eixo da sua vocação.','nn':'A Lua lembra você do caminho de crescimento.'}
LUA_TOM = {'conj':'Como a Lua do céu está bem em cima deste ponto, o sentimento vem direto, sem filtro. Dê a ele um lugar antes de dar a ele uma explicação.',
           'opos':'Como a Lua do céu está do lado oposto, o sentimento pode aparecer através dos outros: uma reação, uma cobrança, um pedido. Antes de responder, veja o que disso é seu.'}

# Luas nova e cheia por casa
NOVA = ['um novo jeito de se apresentar e de cuidar do seu corpo','uma relação mais segura com o dinheiro e com o próprio valor','um estudo, uma escrita ou uma conversa que você quer começar',
 'mais aconchego no lar e paz com a sua história','um projeto criativo, um romance ou mais alegria sem motivo','um hábito simples que sustente a sua saúde e a sua semana',
 'uma forma mais equilibrada de estar em parceria','mais confiança para dividir o que é íntimo e soltar o que pesa','um aprendizado, uma viagem ou uma visão de vida maior',
 'um passo na carreira que tenha a ver com quem você é','novas amizades e um sonho construído em grupo','descanso de verdade e um encontro silencioso com você']
CHEIA = ['a sua imagem e o que você precisa colocar em primeiro lugar','dinheiro, talentos e o preço que você põe no que faz','uma conversa, uma notícia ou uma ideia que amadureceu',
 'a casa, a família e sentimentos antigos que pedem lugar','um amor, uma criação ou um desejo que quer ser visto','a rotina, o cansaço e o que o corpo vem avisando',
 'uma parceria, com o que ela dá e o que ela pede','um laço profundo, um segredo ou um fim necessário','uma crença, um estudo ou um horizonte que ficou claro',
 'o trabalho, o reconhecimento e a direção que você tomou','um grupo, uma amizade ou um plano para o futuro','um cansaço escondido, um sonho ou algo pronto para ser liberado']

INGRESSO = {'sol':'O Sol muda o foco do mês e leva a sua vitalidade para {lugar}.','mer':'Mercúrio leva os pensamentos, as conversas e os planos para {lugar}.','ven':'Vênus leva o afeto, o prazer e a vontade de harmonia para {lugar}.',
 'mar':'Marte leva a energia, a pressa e a coragem para {lugar}.','jup':'Júpiter abre um tempo de crescimento, de cerca de um ano, em {lugar}.','sat':'Saturno abre um tempo de construção, de mais de dois anos, em {lugar}.',
 'ura':'Urano abre um ciclo de mudanças, de vários anos, em {lugar}.','net':'Netuno abre um ciclo de sonho e sensibilidade, de muitos anos, em {lugar}.','plu':'Plutão abre uma transformação longa, que atravessa uma fase inteira da vida, em {lugar}.'}
CASA_AREA = ['corpo, presença e começos','dinheiro, talentos e valor próprio','conversas, estudos e irmãos','lar, família e raízes','criação, prazer e romance','rotina, trabalho e saúde',
 'parcerias e acordos','intimidade, partilha e transformação','estudos, viagens e sentido','carreira e reputação','amigos, grupos e futuro','descanso, sonho e recolhimento']

def ingresso(tp, casa):
    return INGRESSO[tp].replace('para {lugar}', '{lugar}').replace('em {lugar}', '{lugar}').replace('{lugar}', ('para a' if tp in ('sol','mer','ven','mar') else 'na') + f' sua casa {casa}, de {CASA_AREA[casa-1]}')

def leitura(tp, asp, np, casa):
    """Leitura completa de um trânsito: o que acontece, o que está em jogo, como usar e uma pergunta."""
    t = tom(asp); quem = {'sol':'O Sol','mer':'Mercúrio','ven':'Vênus','mar':'Marte','jup':'Júpiter','sat':'Saturno','ura':'Urano','net':'Netuno','plu':'Plutão'}[tp]
    return dict(p=[TRANSITO[tp][t], PONTO[np], CASA_TR[casa-1].replace('Ele passa', quem + ' em trânsito passa', 1)], como=COMO[tp][t], dura=DURA[tp], perg=PERGUNTA[np][1 if t == 'tenso' else 0])
