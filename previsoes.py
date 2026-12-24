"""Previsões de cada dia, por área da vida e por momento do dia. Sem IA: cálculo do céu + frases prontas.

Como funciona, para cada dia:
1. vê quais planetas em trânsito tocam o mapa natal e a que horas a Lua faz contato com ele;
2. soma o que favorece e o que pede cuidado em cada área (PESO diz quais pontos pertencem a cada área);
3. escolhe as frases do planeta mais forte. Cada par é (quando flui, quando aperta).
"""
import datetime as dt

AREAS = [('amor','Amor'),('trab','Trabalho'),('din','Dinheiro'),('bem','Bem-estar'),('fam','Família e amigos'),('mente','Mente e estudos')]
PESO = {'amor':{'ven':1,'plu':.8,'sol':.7,'lua':.6,'mar':.5},'trab':{'mc':1,'sat':.9,'mar':.7,'sol':.4,'plu':.3},'din':{'jup':1,'nn':.7,'ven':.5,'plu':.3},
        'bem':{'asc':1,'lua':.7,'mar':.6,'sat':.4},'fam':{'lua':1,'ven':.7,'jup':.5,'nn':.4},'mente':{'mer':1,'ura':.9,'net':.8,'asc':.4}}
CASAS = {'amor':(5,7),'trab':(10,6),'din':(2,8),'bem':(1,12),'fam':(4,11),'mente':(3,9)}

P = {
'amor':{
 'lua':('O coração fica mais aberto, e um gesto simples pode aproximar vocês, ou aproximar você de alguém novo.','A carência pode falar mais alto e transformar uma demora em rejeição. Espere antes de concluir.'),
 'sol':('Você atrai com naturalidade. É um bom dia para aparecer, elogiar e aceitar elogios.','Quem gosta de você pode querer uma coisa, e você outra. Nenhum dos dois precisa vencer.'),
 'mer':('Uma conversa boa pode mudar o clima. Mensagens tendem a chegar na hora certa.','Uma frase solta pode ser lida do jeito errado. Prefira a voz ao texto quando o assunto for sensível.'),
 'ven':('O dia tem doçura. Encontros, carinho e reconciliações ganham um empurrão.','O desejo de agradar pode esconder o que você sente. Um pedido claro evita mágoa.'),
 'mar':('A atração sobe e a iniciativa vem fácil. Pode ser você a dar o primeiro passo.','Há faísca, e ela tanto aquece quanto queima. Ciúme e impaciência pedem uma pausa.'),
 'jup':('O amor se alarga: planos juntos, risadas e gente nova que combina com você.','A expectativa pode crescer mais do que a realidade. Veja a pessoa que está ali, não a promessa.'),
 'sat':('Laços sérios se fortalecem. O que é constante vale mais do que o que é intenso.','Pode bater distância ou frieza. Muitas vezes é cansaço, não falta de amor.'),
 'ura':('Algo inesperado renova o clima: um convite, uma ideia, uma pessoa diferente.','O humor afetivo oscila, e alguém pode mudar de ideia. Dê espaço, sem cortar o fio.'),
 'net':('O romance fica mais sensível e inspirado. Música, silêncio e delicadeza dizem muito.','Cuidado com a idealização. O que está confuso hoje fica mais claro em alguns dias.'),
 'plu':('A intimidade se aprofunda. Uma verdade dita com calma pode unir.','Temas de controle ou insegurança podem vir à tona. Olhe para o medo antes de cobrar o outro.')},
'trab':{
 'lua':('A sua intuição ajuda a ler o ambiente. Você percebe o que a equipe ou o cliente precisa.','O humor interfere no ritmo. Faça primeiro o que é simples e guarde o delicado para depois.'),
 'sol':('O seu trabalho aparece. É um bom momento para apresentar, assinar embaixo e pedir retorno.','Pode haver choque com uma autoridade ou com uma cobrança. Mostre fatos, sem entrar na disputa.'),
 'mer':('Reuniões, e-mails e propostas andam. A palavra certa abre uma porta.','Ruídos e prazos trocados são prováveis. Confirme por escrito e revise antes de enviar.'),
 'ven':('O clima com as pessoas melhora, e a gentileza rende mais do que a insistência.','Pode faltar vontade, ou sobrar a tendência de aceitar demais para não criar conflito.'),
 'mar':('Você tem energia para resolver o que estava travado. Comece pelo mais difícil.','A pressa aumenta o erro, e o tom pode sair duro. Respire antes de responder.'),
 'jup':('Uma oportunidade, um convite ou um apoio pode aparecer. Diga o que você quer.','O entusiasmo pode encher a agenda. Aceite só o que cabe no calendário real.'),
 'sat':('O esforço de semanas começa a mostrar resultado. Organização e constância contam pontos.','O dia pode pesar com responsabilidade ou atraso. Divida a tarefa em partes e avance uma.'),
 'ura':('Uma ideia fora do padrão resolve um problema antigo. Vale testar.','Os planos podem mudar de repente. Deixe uma folga e tenha uma segunda opção.'),
 'net':('A criatividade ajuda mais do que a planilha. Siga a imagem que aparece na sua cabeça.','A direção parece embaçada. Peça clareza e adie compromissos importantes, se puder.'),
 'plu':('Você tem força para mudar algo que já não funciona, com foco e discrição.','Jogos de poder podem aparecer. Proteja o seu trabalho e não entre em provocação.')},
'din':{
 'lua':('Você percebe melhor o que é necessidade e o que é vontade. Bom dia para organizar as contas pequenas.','A emoção pode puxar a carteira. Se quiser comprar para se consolar, espere até amanhã.'),
 'sol':('Fica claro o valor do que você faz. Boa hora para falar de preço com tranquilidade.','Ego e dinheiro se misturam. Não gaste para provar nada a ninguém.'),
 'mer':('Comparar, negociar e pesquisar tende a dar bom resultado.','Leia as letras pequenas e confira os números duas vezes.'),
 'ven':('Pode vir um agrado, um desconto ou uma compra que traz alegria de verdade.','O bonito pode sair caro. Pergunte se você ainda vai querer isso no mês que vem.'),
 'mar':('Há disposição para buscar uma renda, cobrar o que é seu ou resolver uma pendência.','A compra por impulso é o risco do dia. Tire do carrinho e volte depois.'),
 'jup':('A sensação de abundância cresce, e uma porta pode se abrir por causa de um talento seu.','O otimismo pode arredondar as contas para cima. Trabalhe com os números reais.'),
 'sat':('Um plano simples de economia tem boa chance de durar se começar agora.','Pode aparecer um aperto ou uma conta esquecida. Encarar o valor alivia mais do que evitar.'),
 'ura':('Uma forma diferente de ganhar ou economizar pode surgir de onde você não espera.','Há chance de um gasto fora do plano. Uma pequena reserva traz calma.'),
 'net':('Generosidade e intuição andam juntas. Algo feito com arte pode ter mais valor do que você pensa.','Desconfie do que parece bom demais. Hoje os detalhes podem estar escondidos.'),
 'plu':('Dá para cortar um gasto antigo pela raiz e sentir alívio.','Dívidas, partilhas ou dinheiro de outras pessoas pedem conversa franca e limites claros.')},
'bem':{
 'lua':('O corpo pede carinho e responde rápido a ele: água, comida boa, sono.','As emoções podem cansar mais do que o normal. Diminua o ritmo sem culpa.'),
 'sol':('A disposição sobe e você se sente mais inteira. Aproveite a luz do dia.','A energia oscila. Fazer menos coisas com mais presença ajuda.'),
 'mer':('Uma caminhada ou uma conversa leve arejam a cabeça.','A mente acelerada atrapalha o descanso. Anote o que está girando e largue o celular mais cedo.'),
 'ven':('O prazer faz bem: banho demorado, roupa confortável, algo gostoso.','Você pode se comparar ou exagerar no conforto. Trate o corpo como quem trata uma amiga.'),
 'mar':('Há força para treinar, dançar ou arrumar a casa inteira.','A tensão se acumula no corpo. Alongue, vá devagar e tenha atenção com a pressa.'),
 'jup':('O ânimo cresce e contagia. Boa hora para retomar um hábito que faz bem.','A tendência é passar do ponto, na comida, na agenda ou na promessa.'),
 'sat':('A disciplina vem fácil. Um hábito pequeno, começado hoje, tende a ficar.','O corpo pode pedir pausa. Descansar é parte do trabalho.'),
 'ura':('Mudar a rotina dá energia nova. Experimente outro caminho ou outro horário.','A inquietação pode deixar o sono leve. Reduza os estímulos à noite.'),
 'net':('Silêncio, água e música restauram. Os sonhos podem trazer respostas.','A sensibilidade está alta e você absorve o clima dos outros. Proteja o seu tempo a sós.'),
 'plu':('É um bom dia para largar um hábito que pesa.','Emoções guardadas podem subir. Deixe que passem, e procure quem saiba escutar.')},
'fam':{
 'lua':('O aconchego está em alta. Uma refeição ou uma ligação pode alegrar o dia inteiro.','Uma lembrança ou uma reação antiga pode voltar. Você não precisa responder como respondia antes.'),
 'sol':('A sua presença aquece os que estão por perto. Reúna, convide, apareça.','Alguém pode querer decidir por você. Marque o seu lugar com calma.'),
 'mer':('Boas notícias e conversas longas com quem conhece você de verdade.','Um recado mal contado pode criar confusão. Pergunte direto à pessoa.'),
 'ven':('Clima de paz e afeto. Um cuidado seu vai ser lembrado.','Você pode sentir que dá mais do que recebe. Peça ajuda em vez de fazer tudo.'),
 'mar':('Energia para resolver algo da casa ou animar os amigos.','Os ânimos ficam curtos. Escolha qual conversa vale a pena ter hoje.'),
 'jup':('Generosidade em volta: visitas, convites e risadas têm boa chance.','Muita gente e muita opinião podem cansar. Um sim menor já serve.'),
 'sat':('Você é um apoio firme para alguém, e isso fortalece o laço.','Pode pesar a sensação de responsabilidade por todos. Nem tudo é seu para carregar.'),
 'ura':('Um encontro fora de hora ou um amigo diferente traz leveza.','Um plano em grupo pode mudar na última hora. Leve com humor.'),
 'net':('A compaixão aproxima. Você entende o que o outro não consegue dizer.','É fácil se sacrificar sem que ninguém tenha pedido. Combine antes o que dá para fazer.'),
 'plu':('Uma conversa funda pode curar uma história antiga da família.','Um assunto delicado pode reaparecer. Você pode escolher não resolver tudo hoje.')},
'mente':{
 'lua':('Você aprende melhor o que emociona. Boa hora para ler, ouvir histórias e escrever.','A concentração segue o humor. Estude em blocos curtos.'),
 'sol':('As ideias ficam nítidas e você se expressa com segurança.','Pode haver teimosia, sua ou de outra pessoa. Trocar a certeza por uma pergunta ajuda.'),
 'mer':('Mente afiada: estudar, escrever e decidir ficam mais fáceis.','Muita informação ao mesmo tempo. Feche abas, no computador e na cabeça.'),
 'ven':('A beleza abre o pensamento. Arte, idiomas e conversas agradáveis rendem.','A preguiça é charmosa hoje. Comece por dez minutos e veja se engata.'),
 'mar':('Raciocínio rápido e coragem para defender o que você pensa.','A discussão pode virar disputa. Vale mais entender do que ganhar.'),
 'jup':('Um livro, um curso ou uma pessoa pode ampliar a sua visão. Diga sim ao que ensina.','Você pode querer aprender tudo de uma vez. Escolha um assunto.'),
 'sat':('Foco firme. O que você estudar agora tende a ficar na memória.','A autocrítica trava as ideias. Escreva mal primeiro e melhore depois.'),
 'ura':('Um lampejo pode chegar de repente. Tenha onde anotar.','Os pensamentos pulam de um lado para outro. O corpo em movimento ajuda a assentar.'),
 'net':('A intuição completa o que a lógica não alcança. Símbolos e sonhos falam com você.','Há névoa na leitura e na memória. Anote datas e confirme informações.'),
 'plu':('Você enxerga o que está por baixo do assunto. Bom dia para pesquisar a fundo.','Uma ideia fixa pode ocupar a cabeça inteira. Mude de ambiente antes de insistir.')}}

# Segunda versão das mesmas frases: o app alterna as duas para não repetir de um dia para o outro.
Q = {
'amor':{
 'lua':('A ternura está à flor da pele. Quem ama você vai sentir, mesmo em poucas palavras.','Você pode precisar de mais colo do que admite. Dizer isso é melhor do que testar o outro.'),
 'sol':('Seu jeito encanta sem esforço. Aceite o convite, ou faça um.','O encontro de vontades pede jogo de cintura. Ouça até o fim antes de decidir.'),
 'mer':('A curiosidade aproxima. Uma pergunta sincera pode render uma noite inteira de conversa.','Nem toda demora é desinteresse. Evite ler nas entrelinhas.'),
 'ven':('O carinho volta multiplicado. Um detalhe bonito pode marcar o dia de alguém.','Pode surgir comparação ou insegurança. Lembre do que já é bom entre vocês, ou em você.'),
 'mar':('O desejo ganha coragem. Uma surpresa sua tem tudo para ser bem recebida.','Um atrito pequeno pode crescer rápido. Dê uma volta antes de continuar a conversa.'),
 'jup':('Há alegria no ar e vontade de ir mais longe, juntos ou em busca de alguém.','Prometer é fácil hoje. Prefira um gesto pequeno que você consiga cumprir.'),
 'sat':('Uma conversa madura pode dar base para o que vem.','O silêncio de alguém pode doer. Pergunte antes de se afastar.'),
 'ura':('Fugir da rotina reacende a graça. Façam, ou faça, algo pela primeira vez.','A vontade de liberdade fala alto. Dá para pedir espaço sem ir embora.'),
 'net':('A sintonia dispensa explicação. Confie no que você percebe com calma.','Você pode ver mais do que existe, ou menos. Adie as conclusões.'),
 'plu':('Um sentimento guardado pode finalmente encontrar lugar.','O apego aperta. Soltar um pouco o controle pode trazer a pessoa para mais perto.')},
'trab':{
 'lua':('As pessoas confiam no seu cuidado. Um gesto atento abre mais portas do que um argumento.','Uma crítica pode soar mais pessoal do que é. Separe o tom do conteúdo.'),
 'sol':('Alguém importante pode notar o que você faz. Assuma a autoria.','O reconhecimento pode demorar. Não diminua o seu trabalho por causa disso.'),
 'mer':('Boa hora para negociar, escrever e fechar detalhes.','Muitas demandas chegam juntas. Responda uma de cada vez, por ordem de importância.'),
 'ven':('Parcerias se encaixam bem, e a sua estética faz diferença no resultado.','Agradar a todos custa tempo. Escolha a quem o seu sim realmente serve.'),
 'mar':('A sua iniciativa puxa os outros. Lidere pelo exemplo.','Pode haver competição ou interrupção. Guarde energia para o que é seu.'),
 'jup':('Pense maior: um projeto pode ganhar apoio ou alcance.','Cuidado com prazos otimistas demais. Some uma folga ao que você prometer.'),
 'sat':('Quem confia na sua palavra pode lhe dar mais responsabilidade, e isso é bom sinal.','O caminho parece lento, mas está sendo construído. Termine uma parte antes de abrir outra.'),
 'ura':('Uma ferramenta ou um método novo poupa horas.','Um imprevisto pode bagunçar a agenda. Decida cedo o que não pode falhar.'),
 'net':('A sua sensibilidade enxerga um caminho que os outros não viram.','Combinados vagos geram retrabalho. Peça exemplos e datas.'),
 'plu':('Uma mudança que parecia impossível começa a se mover.','Alguém pode tentar pressionar. Responda com calma e registre o combinado.')},
'din':{
 'lua':('Cuidar do que você tem traz segurança. Uma pequena arrumação nas contas alivia.','O humor e o saldo não precisam andar juntos. Procure outro consolo antes da compra.'),
 'sol':('Você pode receber pelo que sabe fazer. Não dê desconto antes que peçam.','Pode aparecer pressão para gastar em grupo. Você pode ir, e gastar menos.'),
 'mer':('Uma boa informação pode poupar dinheiro. Pergunte, pesquise, anote.','Um valor errado ou uma cobrança repetida pode passar batido. Confira o extrato.'),
 'ven':('Investir em algo bonito e útil tende a valer a pena.','A vitrine chama. Guarde a foto e decida em outro dia.'),
 'mar':('Bom dia para resolver o que envolve pagamento ou cobrança, de uma vez.','A pressa encarece. Espere a segunda oferta.'),
 'jup':('Há sinal de crescimento. Pense em como o seu talento pode chegar a mais gente.','Grande demais pode ser caro demais. Comece pela versão menor.'),
 'sat':('Uma meta modesta e clara funciona melhor do que um grande plano.','Hoje o dinheiro pede disciplina. Cortar uma coisa já muda a sensação.'),
 'ura':('Uma ideia fora do comum pode virar renda. Anote os detalhes.','Tecnologia e assinaturas podem trazer uma surpresa. Dê uma olhada nelas.'),
 'net':('Dar também é riqueza, quando cabe no seu bolso.','Promessas vagas não pagam contas. Peça tudo por escrito.'),
 'plu':('Mexer em um assunto financeiro antigo pode destravar o resto.','Medo de faltar pode levar a apertar demais. Olhe os fatos, depois o medo.')},
'bem':{
 'lua':('Você sabe do que precisa. Escute o corpo antes da agenda.','A sensibilidade cansa. Um banho morno e menos telas ajudam.'),
 'sol':('Há brilho e vontade de viver o dia. Use a energia cedo.','Forçar o ritmo cobra a conta à noite. Pare um pouco antes do limite.'),
 'mer':('Respirar, alongar e conversar um pouco soltam a tensão.','Pensar demais tira o sono. Escreva a lista de amanhã e feche o caderno.'),
 'ven':('Cuidar da aparência e do conforto levanta o humor.','A culpa por descansar não ajuda. Um prazer simples, sem exagero, basta.'),
 'mar':('O corpo quer movimento, e você termina o dia com mais energia do que começou.','A irritação pode ser só fome, sede ou sono. Cheque isso primeiro.'),
 'jup':('A sensação é de expansão. Um passeio ou uma aula nova cai bem.','É fácil se espalhar. Escolha um cuidado e faça bem feito.'),
 'sat':('Rotina é aliada. Os mesmos horários de sempre fazem diferença.','Pode vir um cansaço antigo. Aliviar uma obrigação já muda o dia.'),
 'ura':('Um jeito diferente de se mexer desperta o ânimo.','O corpo está elétrico. Chá, luz baixa e silêncio acalmam.'),
 'net':('Meditar, ouvir música ou ficar perto da água faz bem.','A energia pode escapar sem motivo claro. Evite ambientes pesados.'),
 'plu':('Há força para recomeçar um cuidado que você tinha deixado de lado.','O que ficou engolido pesa no corpo. Escrever ou chorar também é cuidado.')},
'fam':{
 'lua':('Estar entre os seus recarrega. Aceite o colo e ofereça o seu.','Alguém pode tocar num ponto sensível sem perceber. Diga com calma o que doeu.'),
 'sol':('Você é o centro acolhedor do grupo. Uma ideia sua junta todo mundo.','Pode haver disputa de atenção. Um minuto de escuta resolve muito.'),
 'mer':('Uma troca de mensagens pode terminar em encontro.','Conversas cruzadas confundem. Combine horário e lugar com clareza.'),
 'ven':('A mesa, o abraço e a boa companhia são o melhor do dia.','Pode haver um incômodo escondido atrás da gentileza. Fale antes que acumule.'),
 'mar':('Bom dia para arrumar, consertar ou jogar algo em grupo.','Um comentário atravessado pode render discussão. Você pode deixar passar.'),
 'jup':('A casa ou o grupo cresce em alegria. Há espaço para mais um.','Todo mundo quer opinar. Fique com o conselho que serve.'),
 'sat':('A tradição tem o seu valor. Um ritual em família traz paz.','Você pode se sentir a única pessoa adulta da sala. Peça que dividam as tarefas.'),
 'ura':('Uma novidade vinda de um amigo muda os planos para melhor.','Alguém pode desmarcar. Tenha um plano que dependa só de você.'),
 'net':('O perdão fica mais fácil. Um silêncio carinhoso já diz bastante.','Você pode absorver o problema de outra pessoa. Ajude sem carregar.'),
 'plu':('Dizer a verdade com amor pode mudar uma relação antiga.','Um segredo ou uma mágoa pode aparecer. Escute primeiro.')},
'mente':{
 'lua':('A memória afetiva ajuda a aprender. Ligue o assunto à sua história.','A cabeça vai para longe. Dê a ela um intervalo antes de insistir.'),
 'sol':('Você consegue explicar bem até o que é complicado.','Defender uma ideia pode cansar. Deixe a dúvida respirar.'),
 'mer':('As conexões aparecem rápido. Aproveite para escrever ou planejar.','O excesso de abas cansa. Uma pergunta por vez resolve mais.'),
 'ven':('Estudar algo bonito, ou com alguém, rende mais.','A atenção foge para o que é agradável. Combine estudo e recompensa.'),
 'mar':('Você vai direto ao ponto. Ótimo para provas, textos e decisões.','A impaciência pula etapas. Releia a parte que parece óbvia.'),
 'jup':('A curiosidade se abre para temas maiores: filosofia, viagem, astrologia.','Muitos começos e poucos fins. Termine um capítulo hoje.'),
 'sat':('Paciência e método levam você longe. Faça anotações.','Pode parecer que você não sabe o bastante. Sabe mais do que pensa.'),
 'ura':('Você junta assuntos que ninguém juntaria. Siga essa pista.','A novidade distrai. Guarde o link para depois.'),
 'net':('Imaginar é uma forma de pensar. Desenhe, sonhe, escreva sem plano.','Pode haver confusão com nomes e horários. Anote tudo.'),
 'plu':('Uma leitura pode mexer com você e mudar uma opinião antiga.','Um pensamento repetido pede pausa. Mexa o corpo e volte.')}}

CALMO = {
 'amor':['Sem grandes movimentos no amor. A constância é o presente do dia.','O coração está em paz. Bom momento para um carinho sem motivo.','O dia não força nada no amor, e isso também é bom. Curta a sua própria companhia.'],
 'trab':['O trabalho segue no ritmo normal. Boa hora para pôr as pendências em dia.','Um dia sem sobressaltos no trabalho. Avance no que depende só de você.','Nada pressiona a carreira hoje. Aproveite para planejar o próximo passo.'],
 'din':['As finanças estão estáveis. Mantenha o que já funciona.','Um dia neutro para o dinheiro. Olhar o saldo com calma já é suficiente.','Sem novidades no bolso. Bom momento para valorizar o que você já tem.'],
 'bem':['O corpo está em equilíbrio. Mantenha a água, o sono e os seus horários.','Energia estável. Um pouco de ar livre completa o dia.','Nada em excesso hoje. Siga o seu ritmo natural.'],
 'fam':['Clima leve com os seus. Uma mensagem curta mantém o laço quente.','Sem tensão em casa ou com os amigos. Aproveite o silêncio bom.','As relações próximas estão tranquilas. Presença vale mais do que programa.'],
 'mente':['A mente está calma, boa para tarefas simples e leituras leves.','Sem pressa para as ideias. Deixe que amadureçam.','Um bom dia para revisar o que você já aprendeu.']}
DICA = {
 'amor':(['Diga em voz alta algo que você costuma só pensar.','Convide alguém para um momento sem tela.','Aceite um carinho sem devolver na hora.'],['Troque a suposição por uma pergunta.','Espere uma hora antes de mandar aquela mensagem.','Cuide de você antes de cobrar cuidado.']),
 'trab':(['Mostre um resultado seu a alguém.','Resolva cedo a tarefa que você vem adiando.','Peça o que falta para avançar.'],['Escolha uma entrega e proteja o seu tempo.','Confirme prazos e combinados por escrito.','Faça uma pausa curta antes de responder.']),
 'din':(['Anote um talento seu que poderia render mais.','Separe uma quantia pequena para algo que importa.','Revise uma assinatura ou um gasto fixo.'],['Adie as compras não essenciais por um dia.','Confira valores e datas antes de pagar.','Escreva quanto pode gastar hoje, e pare aí.']),
 'bem':(['Mexa o corpo do jeito que der prazer.','Tome sol e beba água antes do café.','Durma meia hora mais cedo.'],['Cancele uma coisa da agenda.','Faça três respirações lentas a cada mudança de tarefa.','Coma devagar em uma das refeições.']),
 'fam':(['Ligue para alguém que faz você rir.','Prepare algo gostoso para dividir.','Agradeça por um gesto antigo.'],['Escute sem dar conselho.','Diga um não curto e gentil.','Deixe para outro dia o assunto que não é urgente.']),
 'mente':(['Leia dez páginas de algo que desperte curiosidade.','Escreva três ideias, sem julgar.','Conte a alguém o que você aprendeu.'],['Faça uma coisa por vez, com o celular longe.','Anote a dúvida e volte a ela amanhã.','Revise antes de enviar.'])}

# A Lua ao longo do dia: (quando flui, quando aperta)
LUA_HORA = {
 'sol':('a Lua favorece o seu Sol: você se sente mais à vontade em ser quem é.','a Lua tensiona o seu Sol: o que você quer e o que você sente podem discordar.'),
 'lua':('a Lua do céu ampara a sua Lua natal: bom momento para cuidar de si e dos seus.','a Lua do céu mexe com a sua Lua natal: a sensibilidade sobe, e uma pausa ajuda.'),
 'mer':('a Lua ativa o seu Mercúrio: conversas, recados e estudos fluem.','a Lua agita o seu Mercúrio: a cabeça acelera e um mal-entendido é possível.'),
 'ven':('a Lua acaricia a sua Vênus: afeto, beleza e boas companhias.','a Lua cutuca a sua Vênus: pode bater carência ou vontade de se mimar demais.'),
 'mar':('a Lua dá força ao seu Marte: a hora certa para agir.','a Lua provoca o seu Marte: a paciência encurta, então vá com calma.'),
 'jup':('a Lua abre o seu Júpiter: otimismo, generosidade e boas surpresas.','a Lua exagera o seu Júpiter: cuidado para não prometer ou gastar além da conta.'),
 'sat':('a Lua apoia o seu Saturno: foco e maturidade para resolver o que é sério.','a Lua pesa no seu Saturno: pode vir cobrança ou cansaço. Seja gentil com você.'),
 'ura':('a Lua acende o seu Urano: ideias novas e um convite fora do comum.','a Lua sacode o seu Urano: imprevistos e inquietação. Mantenha o plano flexível.'),
 'net':('a Lua embala o seu Netuno: intuição, arte e descanso.','a Lua confunde o seu Netuno: distração e sensibilidade. Confirme antes de acreditar.'),
 'plu':('a Lua aprofunda o seu Plutão: uma conversa honesta pode transformar.','a Lua remexe o seu Plutão: emoções intensas. Não aja no pico.'),
 'asc':('a Lua ilumina o seu Ascendente: você está mais presente e as pessoas notam.','a Lua pressiona o seu Ascendente: o humor dos outros afeta mais o seu.'),
 'mc':('a Lua favorece o seu Meio do Céu: bom momento para aparecer no trabalho.','a Lua tensiona o seu Meio do Céu: o trabalho e a vida pessoal podem disputar espaço.'),
 'nn':('a Lua toca o seu Nodo Norte: um passo gentil na direção certa.','a Lua desafia o seu Nodo Norte: o velho hábito de se conter pode voltar.')}
PERIODO = [('Manhã',5,12),('Tarde',12,18),('Noite',18,24)]
QUIETO = {
 'Manhã':['A manhã começa sem pressa. Defina uma prioridade e proteja a primeira hora do dia.','Manhã de céu calmo. Bom momento para rotina, café sem tela e tarefas simples.','Nada interrompe a manhã. Use essa clareza no que pede concentração.'],
 'Tarde':['A tarde corre estável. Continue o que já começou.','Tarde neutra, boa para resolver miudezas e organizar a casa ou a mesa.','O meio do dia segue sereno. Uma pausa ao ar livre faz diferença.'],
 'Noite':['A noite convida a desacelerar. Luz baixa e pouco barulho.','Noite tranquila, boa para descansar ou ficar com quem você gosta.','O dia termina em paz. Anote algo bom que aconteceu.']}
RESUMO = {
 'bom':['O dia joga a seu favor. Há mais portas abertas do que fechadas, principalmente {a}.','É um dia leve, com boas chances {a}. Aproveite para dar um passo que vinha esperando.','O céu ajuda, sobretudo {a}. O que você fizer com carinho tende a voltar.'],
 'mau':['O dia pede cuidado, principalmente {a}. Não é um sinal para parar, só para ir mais devagar.','Há alguma tensão {a}. Se você não reagir na hora, metade dela passa sozinha.','É um dia de ajuste {a}. O que incomoda mostra o que precisa mudar.'],
 'misto':['O dia tem dois lados: há impulso {a} e um pedido de paciência {b}.','Nem tudo anda no mesmo ritmo. Aproveite o que flui {a} e vá com calma {b}.','Há movimento por todo lado. Aceite a ajuda que vem {a} e não force nada {b}.'],
 'calmo':['Um dia sereno, sem grandes empurrões do céu. O que acontecer vai depender mais do seu ritmo do que dos planetas.','O céu está quieto. É um bom dia para o simples: rotina, descanso e pequenas alegrias.','Nada pressiona hoje. Aproveite para recuperar o fôlego.']}
NA = {'amor':'no amor','trab':'no trabalho','din':'com o dinheiro','bem':'no bem-estar','fam':'com a família e os amigos','mente':'nos estudos'}
BOM = ('sol','mer','ven','jup','lua')
ASPS = [(0,'conj'),(60,'sext'),(90,'quad'),(120,'trig'),(180,'opos')]

def _dif(x, y): return (x - y + 180) % 360 - 180
def _bom(tp, asp): return asp in ('trig','sext') or (asp == 'conj' and tp in BOM)
def _alvos(nl, ang): return [nl + ang] if ang in (0, 180) else [nl + ang, nl - ang]

def dia(d, natal, elon, tempo, casa, sig):
    """d: data. natal: {ponto: longitude}. elon(corpo, t): longitude. tempo(d, h): instante às h horas (UTC-4)."""
    n = d.toordinal(); var = lambda xs, k=0: xs[(n + k) % len(xs)]
    # a Lua, de meia em meia hora
    L = [elon('Moon', tempo(d, k/2)) for k in range(49)]
    lua = []
    for np, nl in natal.items():
        for ang, asp in ASPS:
            for tg in _alvos(nl, ang):
                for k in range(48):
                    a, b = _dif(L[k], tg), _dif(L[k+1], tg)
                    if a <= 0 < b and b - a < 5: lua.append(dict(h=(k + (-a)/(b - a))/2, np=np, asp=asp, bom=_bom('lua', asp)))
    lua.sort(key=lambda x: x['h'])
    muda = next(((k + (30 - L[k] % 30)/((L[k+1] - L[k]) % 360))/2 for k in range(48) if int(L[k]//30) != int(L[k+1]//30)), None)
    # trânsitos do dia (ao meio-dia)
    CORPOS = {'sol':'Sun','mer':'Mercury','ven':'Venus','mar':'Mars','jup':'Jupiter','sat':'Saturn','ura':'Uranus','net':'Neptune','plu':'Pluto'}
    ceu = {k: elon(b, tempo(d, 12)) for k, b in CORPOS.items()}
    sinais = []
    for tp, l in ceu.items():
        lento = tp in ('jup','sat','ura','net','plu'); orbe = 1.0 if lento else 1.3
        for np, nl in natal.items():
            for ang, asp in ASPS:
                o = min(abs(_dif(l, tg)) for tg in _alvos(nl, ang))
                if o <= orbe: sinais.append((tp, np, _bom(tp, asp), (1.5 if lento else 3) * (1.1 - o/orbe)))
    for x in lua: sinais.append(('lua', x['np'], x['bom'], 2.0 if x['asp'] == 'conj' else 1.6 if x['asp'] in ('quad','opos') else 1.3))
    cl = casa(L[24])
    out, notas = [], {}
    for q, (k, nome) in enumerate(AREAS):
        s = [(w * PESO[k][np], b, tp) for tp, np, b, w in sinais if np in PESO[k]]
        if cl in CASAS[k]: s.append((1.4, True, 'lua'))
        for tp in ('sol','mer','ven','mar','jup','sat'):
            if casa(ceu[tp]) in CASAS[k]: s.append((.45, tp in BOM, tp))
        s = sorted((x for x in s if x[0] >= .4), reverse=True)
        a, c = sum(x[0] for x in s if x[1]), sum(x[0] for x in s if not x[1]); nota = a - c
        if a + c < .8: estado, txt = 'Tranquilo', [var(CALMO[k], q)]
        else:
            estado = 'Favorável' if nota > .9 else 'Pede cuidado' if nota < -.9 else 'Movimentado' if a > .5 and c > .5 else 'Tranquilo'
            # entre os sinais mais fortes, alterna: trânsito lento não repete o mesmo texto a semana toda
            forte = nota >= 0; ps = []
            for x in s:
                if x[1] == forte and x[2] not in [y[2] for y in ps] and (not ps or x[0] >= .45 * ps[0][0]): ps.append(x)
            p1 = ps[(n // 2 + q) % len(ps)] if ps else s[0]
            B = (P, Q)[n % 2][k]; txt = [B[p1[2]][0 if p1[1] else 1]]
            p2 = next((x for x in s if x[1] != p1[1] and x[2] != p1[2]), None) or next((x for x in s if x[2] != p1[2] and x[0] >= .7), None)
            if p2:
                t2 = B[p2[2]][0 if p2[1] else 1]
                txt.append('Por outro lado, ' + t2[0].lower() + t2[1:] if p1[1] != p2[1] else t2)
        notas[k] = nota
        out.append(dict(a=nome, e=estado, n={'Favorável': 5 if nota > 2.8 else 4, 'Pede cuidado': 1 if nota < -2.8 else 2}.get(estado, 3), t=' '.join(txt), d=var(DICA[k][0 if nota >= -.3 else 1], q)))
    # manhã, tarde e noite
    per = []
    hh = lambda h: '1h' if int(h + .5) == 1 else f'{min(23, int(h + .5))}h'
    por = lambda h: 'Por volta ' + ('da ' if int(h + .5) == 1 else 'das ') + hh(h)
    for nome, i, f in PERIODO:
        xs = [x for x in lua if i <= x['h'] < f]; fr = []
        xs.sort(key=lambda x: ({'conj':0,'opos':1,'quad':1,'trig':2,'sext':3}[x['asp']], x['h']))
        xs = sorted(xs[:2], key=lambda x: x['h'])
        for i_, x in enumerate(xs): fr.append((x['h'], f"{'Na mesma hora' if i_ and hh(x['h']) == hh(xs[0]['h']) else por(x['h'])}, {LUA_HORA[x['np']][0 if x['bom'] else 1]}"))
        if muda is not None and i <= muda < f:
            s1 = sig[int(L[48]//30)]; fr.append((muda, f"{por(muda)}, a Lua entra em {s1}, a sua casa {casa(L[48])}, e o clima do dia muda."))
        per.append(dict(p=nome, t=' '.join(t for _, t in sorted(fr)) if fr else var(QUIETO[nome], len(nome))))
    # melhor e pior momento, só em horas acordadas
    ac = [x for x in lua if 7 <= x['h'] < 23]
    pref = {'conj':0,'trig':1,'sext':2,'opos':0,'quad':1}
    m = min((x for x in ac if x['bom']), key=lambda x: pref[x['asp']], default=None); c = min((x for x in ac if not x['bom']), key=lambda x: pref[x['asp']], default=None)
    if m and c and hh(m['h']) == hh(c['h']): c = None
    # resumo
    mx, mn = max(notas, key=notas.get), min(notas, key=notas.get)
    tipo = 'misto' if notas[mx] > .9 and notas[mn] < -.9 else 'bom' if notas[mx] > .9 else 'mau' if notas[mn] < -.9 else 'calmo'
    res = var(RESUMO[tipo]).format(a=NA[mx if tipo != 'mau' else mn], b=NA[mn])
    return dict(data=str(d), res=res, areas=out, per=per, melhor=hh(m['h']) if m else None, calma=hh(c['h']) if c else None)
