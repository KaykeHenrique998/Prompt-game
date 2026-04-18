#dados
#dado de 6 faces
import random
num = random.randint(1,6)


#personagem 
habilidade = num + 6
energia = num + num + 12
sorte = num + 6
ouro = 0
nv= 0
exp=0
nome = input('Qual o seu nome ?')
#equipamentos
espada = 1
#inimigos
"""javali"""
je= int(num) 
jh= num + 1
"""esqueletos"""
ee1= int(num + 4)
e1h=num+3

ee2 = int(num +3)
e2h=num+4

pergunta = input('gostaria de ver suas estatisticas?(s)SIM (n)NÃO')
if pergunta == 's':
    print('    ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⣶⣿⣿⣿⣶⣦⣄⡀⠀⠀⠀⠀⠀⠀')
    print(' ⠀⠀⠀⠀⠀⠀⠀⠀⣠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿ ⣶⡄⠀⠀⠀⠀⠀')
    print(' ⠀⠀⠀⠀⠀⠀⠀⣰⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡆⠀⠀⠀⠀')
    print(' ⠀⠀⠀⠀⠀⠀⣠⣿⣿⣿⢟⣭⣴⣶⡦⠍⠛⣿⣿⣿ ⣿⣿⠇⠀⠀⠀⠀')
    print(' ⠈⠳⣶⣤⣤⣶⣿⠿⢫⣾⣿⣿⠋⠀⠀⠀⠀⢸⣿⡟⠛⠁⠀⠀⠀⠀⠀')
    print(' ⠀⠀⠈⠉⠉⠉⠁⣰⣿⣿⣿⠇⠀⢀⣀⣤⣴⣾⣧⣤ ⣄⡀⠀⠀⠀⠀⠀')
    print(' ⠀⠀⠀⠀⠀⠀⢠⣿⣿⣿⡟⢠⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣄⠀⠀⠀⠀⠀')
    print(' ⠀⠀⠀⠀⠀⣠⣿⣿⣿⡟⢠⣿⣿⣿⣿⣿⣿⣿⣿⣿ ⣿⣿⣿⣿⣷⡀⠀⠀⠀')
    print(' ⠀⠀⢀⣠⣶⣿⣿⡿⠋⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡷⠀⠀⠀⠀ ')
    print(' ⠉⠛⠛⠛⠛⠛⠉⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿ ⣿⣿ ⣿⣿⠿⣛⣥⣶⣆⠀⠀⠀')
    print(' ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⠏⣥⣤⡙⢟⣫⡴⠿⠿⠿⠷⠿⣷⡀⠀ ')
    print(' ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⡜⢿⡿⢃⣌ ⢻⣟⠛⠻⠶⠶⢶⣾⣿⡄ ')
    print(' ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⡄⣾⣿⣿⣷⡝⢿⣷⣶⣶⣦⡾⠟⠁ ')
    print(' ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣟⣛⣻⠿⠿⢧⢹⣿⣿ ⣿⣿⣦⡙⢷⡶⠋⠀⠀')
    print(' ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣴⣝⠻⣿⣿⣛⠷⠌⢿⣿⣿⣿⣿⣿⡆⠀⠀⠀⠀⠀')
    print(' ⠀⠀⠀⠀⠀⠀⠀⠀⣠⣾⣿⣿⣿⣮⣝⠻⣿⣶⣦⣤ ⣉⠛⠿⢿⠁⠀⠀⠀')
    print(' ⠀⠀⠀⠀⠀⠀⠰⣾⣿⣿⣿⣿⣿⣿⣿⣿⣶⣭⣛⠿⢿⣧⢷⣤⡀⠀⠀⠀⠀')
    print(' ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠛⠛⠿⣿⣿⣿⣿ ⣷⡦⠉⢿⣿⡷⠦')
    print(' ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠻⡿⠋⠀⠀⠈ ')
    print('-'*12)
    print('Nome:',nome)
    print('Nivel(nv):{} pontos de experiencia(exp):{}'.format(nv,exp))
    print('Energia(pv):',energia)
    print('Habilidade',habilidade)
    print('Ouro',ouro)
    print('-'*12)


print('Você anda por um vale e derepende aparece um javali, você deve ataca-lo.')

pergunta2 = input('Com oque vai atacar?\n Javali pv {} \n (e)Espada (f)fugir'.format(je))
if  pergunta2=='e':
    combate = espada - je
    print('você feriu o javali {}'.format(combate))
else: 
    combatein = jh-energia
    print('você recebeu {}'.format(combatein))
#criar uma conexão
if combate <=0:
   # print('você matou o javali!!!')
    javaliexp = 100
    combate1 = javaliexp+exp
    print('você matou o javali!!!'),combate1
    if combate1>= 100:
        nv+= 1
    print('parabens!!! voce subiu de nivel', nv)
    ##########################################

print('ele cai pra trás com seu golpe\n javali pv {}'.format(combate))
#eu te perdôo
print('Você caminha sem rumo durante horas por aquele vale, até que você desmaia de exaustão\n em seus sonhos você se vê em um local umido e sujo, algo qeu lembra uma prisão ou algo do tipo\n em completo êxtase, você escuta uma respirasão pesada vinda da sua frente, e ao olhar você vê\num ser coberto de peles de animais, Quando acorda você apenas se lembra de uma frase. "Venha me encontrar"   ')
pergunta3 = input('Quando você se levanta do chão, você não sente mais fome e os cortes no\n peito e nuca sumirão também, ao longe não muito longe de onde você está é possivel ver oque\n parece ser uma cripita com um pequeno castelo no meio\n você caminha em direção do local, no caminho você vê um cavalo e um homen ambos mortos,\n o cavalo está ao chão e o homen está atirado aos pedaços nos galhos de uma arvore, oque parece ser recente, gostaria de investigar o cavalo? (s)SIM (n)NÃO')
if pergunta3 == 's':
    pergunta3a1 = input('Quando chega perto do cavalo, a milhares de insetos devorando o mesmo e o cheiro é insuportavel\n você vê uma bolsa de ouro no meio dos orgãos do cavalo, quer pegar?(s)SIM (n)NÃO ')
    if pergunta3a1 == 's': 
        print('você coloca as mãos em meio aos orgãos do cavalo e retira a bolsa de ouro, você recebeu 10 peças de ouro\n mas sem perceber, uma larva mordeu sua mão, perca 2 pv.')
        ouro= 10
        energia - 2    
        print('você sente um calafrio derepente')
        pergunta3a2 = input('Você gostaria de tentar investigar o que restou do homen preso na arvore? (s)SIM (n)NÃO')
        if pergunta3a2 == 's':
            #colocar um som de rosnado com a biblioteca do pygames
            print('⠀⠀⠀⠀⠀⡀⠄⠠⣀⢤⣂⣖⡲⡴⣤⢤⣀⡀⠀⠀⠀⠀')
    print('⢀⠀⢂⠡⡐⣌⡵⣞⣳⣿⣿⣿⣿⣷⣿⣷⣿⣴⣠⠀⠀⠀⠀⠀⠀')
    print('⠀⠂⠌⡂⠴⣱⢞⡽⣿⢿⡿⣿⣿⣿⣿⣟⣿⣉⠋⢿⣧⣄⠀⠀⠀⠀⠀⠀')
    print('⠀⡱⢈⠖⣣⡝⢮⡝⡮⢷⣽⣿⣿⣿⣿⣿⡿⣷⣬⡘⢿⣿⣿⣦⣄⠀⠀⠀⠀')
    print('⠀⢢⠩⡜⠳⣸⣿⠜⣡⣿⢟⠿⠿⠿⣛⣿⣿⣎⠳⣎⣦⣿⣿⣿⡿⡄⠀⠀')
    print('⠀⢂⢳⣿⣅⠢⢉⣾⣿⡵⠁⠀⠀⠀⠀⡙⠿⠯⠔⠖⠨⠉⠁⠀⠈⠐⠀⠀⠀')
    print('⠀⠌⣳⣿⠧⠐⠀⡾⢿⣓⠀⠀⠀⢀⣠⠃⠘⠀⠀⠰⢨⣄⠀⠀⠀⠈⠀⠀⠀')
    print('⠀⠰⣡⢟⡒⠀⠀⣙⡳⣬⣿⣷⣿⣿⣿⠀⠀⠀⠀⠀⠘⣿⣷⡤⠀⠀⠀⠀')
    print('⠀⢠⢛⡼⣁⠂⠀⠉⣧⢿⣿⣿⣿⠿⠟⠀⠀⠀⠀⠀⠀⠿⡟⢃⠀⠀⠀')
    print('⠀⠠⢏⠶⣁⠂⠀⠀⠀⠈⠉⠁⠀⠈⠊⠁⠀⠀⠀⠀⠀⠈⠓⠈⠀⠀⠀⠀')
    print('⠀⠌⢪⠕⡢⠐⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀')
    print('⠀⠈⡐⢊⠅⠐⠀⣐⢆⠠⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀')
    print('⠀⠀⠀⠀⠂⠀⠸⡜⢪⢳⣌⣁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠀⠀⠀⠀')
    print('⠀⠀⠀⠀⠀⠀⠁⠈⢃⠟⠸⣬⠃⠀⠀⠁⣀⠀⡀⡀⠀⠀⠀⠀⠀')
    print('⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠅⡈⠛⡤⣄⠀⠈⠈⠀⠀⠀⢀⡄⠀⠀⠀⠀')
    print('⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⠀⠣⢕⡦⣀⠀⣀⢰⡞⠀⠀⠀')
    print('⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠓⠖⠋⠀⠀⠀')
    print('Quando você se aproxima da arvore, algo surge do meio das folagens, é um troll, uma criatura grotesca\n e monstruosa, a criatura flacida e palida quando te ve anda de forma descordenada em sua direção,\n você não consegue fugir e é desmenbrado vivo e devorado lentamente pela criatura,Quando você se debrusa pra escapar,\n você é espancado até a morte pela criatura.\n venha me encontrar.')
    #O codigo tem que finalizar aqui 
else:
    print('Você continua caminhando em direção a cripita')

print('Após caminhar por um tempo você se depara com um grande murro de pedra, que reveste toda a cripita\n ao passar pela entrada em ruinas, você se depara com varias lapides sobrepostas umas das outras mas oque mais lhe chama atenção\n é oque há no centro de tudo isso, um mausoléu com duas entradas sem nenhuma porta loga após uma escada bem a sua frente.')
pergunta4 = input('ao subir as escadas para a entrada do local, você vê um cranio escupido ao lado esquerdo, com letras ilegíveis, e do outro lado você vê uma pedra com algo que parece alguns Hieróglifos. quer dar uma olhada? (s)SIM (n)NÃO')
if pergunta4 == 's':
    print('"base militar da guarda real\n da costa oeste.\nos corpos dos soldados caidos\n tem seu descanso."')

print('Antes de entrar, você exita por alguns segundos, mas logo cria coragem e entra para dentro do malsoléu\n você se depara com uma camara Câmara escura com tochas apagadas onde era pra se iluminar e uma escada logo a sua frente,\nao chão você vê dois corpos esqueleticos do que parece ser ladrões de tumbas. Depois de um dia cheio você se encosta na parede\n ao se posicionar em uma posição confortável você escuta do lado de fora o som reconfortante da chuva, que te ajuda a cochilar.\nQuando você dorme você acorda em um campo de flores com o ceu escuro, ao longe você ve uma figura usando um grande lençol\n que o cobre da cabeça aos pés, você sente o ser observando para você, e derrepente você escuta\n "Quanto tempo que não vejo uma alma viva nesse lugar *rissos, sinto que deveria te presentear com algo, mesmo sabendo que\n logo logo você vai virar um deles!!!, você acorde de forma brusca, e ao olhar pro lado, você ve aqueles dois corpos se levantando\n você tem que lutar"')
print('⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣤⣤⣤⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣤⣤⣤⣄⡀⠀⠀')
print('⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣴⣾⣿⣿⣿⣿⣿⣿⣷⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⣴⣾⣿⣿⣿⣿⣿⣿⣷⡄⠀⠀⠀⠀⠀⠀')
print('⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡻⣿⣿⣿⣿⣿⣿⣿⣿⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀          ⠀⠀⢸⡻⣿⣿⣿⣿⣿⣿⣿⣿⠂⠀⠀⠀⠀⠀')
print('⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠇⣻⣿⣿⣿⣿⣿⣿⡻⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠘⠇⣻⣿⣿⣿⣿⣿⣿⡻⠁⠀⠀')
print('⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣶⠀⠀⠈⣙⠉⠀⠀⠈⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀   ⠀⣶⠀⠀⠈⣙⠉⠀⠀⠈⡇⠀⠀⠀⠀')
print('⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠿⣷⣀⣶⠏⠀⣶⣶⡾⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀  ⠀⠿⣷⣀⣶⠏⠀⣶⣶⡾⠁⠀⠀⠀')
print('⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢙⢿⣄⣠⡟⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀   ⠀⢙⢿⣄⣠⡟⠋⠀⠀⠀')
print('⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⡀⠈⠉⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                 ⠐⡀⠈⠉⠉⠀⠀⠀⠀⠀⠀')
print('⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⢰⠠⠀⣀⣤⡗⢠⢀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀               ⠀⣀⢰⠠⠀⣀⣤⡗⢠⢀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀')
print('⠀⠀⠀⠀⣀⠰⢖⠚⠚⠲⢌⡐⠀⠛⠃⠛⠚⠀⠐⠒⠀⠄⠙⠓⠲⣆⣠⠀⠀⠀      ⣀⠰⢖⠚⠚⠲⢌⡐⠀⠛⠃⠛⠚⠀⠐⠒⠀⠄⠙⠓⠲⣆⣠⠀⠀⠀     ')             
print('⠀⠀⠐⠛⣉⣭⡭⢡⡋⠀⠀⠉⠛⣓⣈⣷⣽⠛⠉⠠⠄⠀⠈⠄⡨⢭⡉⠛⠀⠀    ⠐⠛⣉⣭⡭⢡⡋⠀⠀⠉⠛⣓⣈⣷⣽⠛⠉⠠⠄⠀⠈⠄⡨⢭⡉⠛')
print('⠀⠀⡀⣴⡶⠃⣴⢂⠱⣄⡀⠀⠀⢻⣿⣿⢠⠂⠀⠀⢀⡴⠇⠌⡉⢲⣾⣦⢀⠀    ⡀⣴⡶⠃⣴⢂⠱⣄⡀⠀⠀⢻⣿⣿⢠⠂⠀⠀⢀⡴⠇⠌⡉⢲⣾⣦⢀⠀')
print('⠀⠀⢃⡻⠃⠀⢹⣦⡀⠈⠙⠒⠒⠂⣭⡇⢀⠈⠛⠊⠉⠀⣂⡶⠃⠀⠛⢏⠘⠀    ⢃⡻⠃⠀⢹⣦⡀⠈⠙⠒⠒⠂⣭⡇⢀⠈⠛⠊⠉⠀⣂⡶⠃⠀⠛⢏⠘⠀')
print('⠀⠀⢸⢃⠆⠀⣌⠉⠙⠳⠶⠴⠒⠀⣿⣷⠈⠙⠒⠲⠒⠛⠉⢀⡁⠀⢸⡸⠁⠀    ⢸⢃⠆⠀⣌⠉⠙⠳⠶⠴⠒⠀⣿⣷⠈⠙⠒⠲⠒⠛⠉⢀⡁⠀⢸⡸⠁')
print('⠀⠀⢰⣮⠀⠀⠈⠓⠦⣤⣤⠤⠔⠂⣾⣿⠎⠓⠤⢤⣤⡤⠖⠋⠀⠀⠀⣷⠀⠀     ⢰⣮⠀⠀⠈⠓⠦⣤⣤⠤⠔⠂⣾⣿⠎⠓⠤⢤⣤⡤⠖⠋⠀⠀⠀⣷')
print('⠀⠀⢸⣿⠀⠀⠶⣤⣄⣠⠤⠔⡊⠄⢹⠟⢠⣍⡓⠦⠤⢠⣤⠴⠂⠀⠀⣿⡇⠀     ⢸⣿⠀⠀⠶⣤⣄⣠⠤⠔⡊⠄⢹⠟⢠⣍⡓⠦⠤⢠⣤⠴⠂⠀⠀⣿⡇⠀')
print('⠀⠀⢼⡇⠀⠀⣄⠀⣀⣠⠴⢛⡰⢃⠀⠧⠈⢳⡉⠓⠦⣄⣀⣀⡤⠀⠀⢹⡷⠀      ⢼⡇⠀⠀⣄⠀⣀⣠⠴⢛⡰⢃⠀⠧⠈⢳⡉⠓⠦⣄⣀⣀⡤⠀⠀⢹⡷⠀')
print('⠀⠀⣼⠁⠀⠀⣈⠛⢉⣡⡶⢋⣴⠃⠀⢛⠈⢆⠉⠲⢤⣀⡉⢉⡴⠀⠀⠘⣷⠀      ⣼⠁⠀⠀⣈⠛⢉⣡⡶⢋⣴⠃⠀⢛⠈⢆⠉⠲⢤⣀⡉⢉⡴⠀⠀⠘⣷⠀')
print('⠀⠀⡇⡆⠀⠀⠈⠹⠉⠁⢀⣾⠇⠀⠀⣉⡀⠈⢷⡀⠀⠉⠏⠉⠁⠀⠀⢀⢸⡀      ⡇⡆⠀⠀⠈⠹⠉⠁⢀⣾⠇⠀⠀⣉⡀⠈⢷⡀⠀⠉⠏⠉⠁⠀⠀⢀⢸⡀')
print('⠀⠸⡇⣿⡄⠀⠐⢦⡤⠶⠛⠁⠀⠈⢉⣻⣋⠁⠈⠻⢶⣦⡤⠔⠀⠀⠀⣾⠸⠇      ⡇⣿⡄⠀⠐⢦⡤⠶⠛⠁⠀⠈⢉⣻⣋⠁⠈⠻⢶⣦⡤⠔⠀⠀⠀⣾⠸⠇')
print('⠀⢶⣤⡙⠇⠀⠀⠀⠀⠀⠀⠀⠀⠁⢚⣟⢂⠈⠉⠀⠀⠀⠀⠀⠀⠀⠀⠋⣠⣶      ⠀⢶⣤⡙⠇⠀⠀⠀⠀⠀⠀⠀⠀⠁⢚⣟⢂⠈⠉⠀⠀⠀⠀⠀⠀⠀⠀⠋⣠⣶')
print('⠀⢸⣿⠓⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⡻⠟⣊⡉⠈⠀⠀⠀⠀⠀⠀⠀⠀⢀⠙⣿        ⢸⣿⠓⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⡻⠟⣊⡉⠈⠀⠀⠀⠀⠀⠀⠀⠀⢀⠙⣿')
print('⠀⢸⡇⣼⠀⠀⢀⣤⣶⣦⡀⠄⢉⡁⢙⣛⣁⠀⣉⠀⠔⣠⠲⣖⣤⠀⠀⠸⡆⢿      ⡇⣼⠀⠀⢀⣤⣶⣦⡀⠄⢉⡁⢙⣛⣁⠀⣉⠀⠔⣠⠲⣖⣤⠀⠀⠸⡆⢿')
print('⠀⢸⡇⡟⠀⠀⣾⣿⣿⡿⠿⠀⠤⠁⢘⣉⢁⠠⠡⠆⠘⡤⢛⣿⣾⡇⠀⠀⣧⢹      ⢸⡇⡟⠀⠀⣾⣿⣿⡿⠿⠀⠤⠁⢘⣉⢁⠠⠡⠆⠘⡤⢛⣿⣾⡇⠀⠀⣧⢹')
print('⠀⢸⣿⡇⠀⠀⣿⣿⡿⢸⠁⠀⠐⠀⠤⡤⠀⠄⠀⠀⠆⠰⢩⣾⣿⡇⠀⠀⢿⢸       ⣿⡇⠀⠀⣿⣿⡿⢸⠁⠀⠐⠀⠤⡤⠀⠄⠀⠀⠆⠰⢩⣾⣿⡇⠀⠀⢿⢸')

pergunta5 = input('Com oque vai atacar?\n esqueleto1 pv {} \n (e)Espada '.format(ee1))
if  pergunta2=='e':
    combatee = espada - ee1
    print('você feriu o esqueleto {}'.format(combate))


if combatee <=0:
    print('você matou o esqueleto!!!')
else:
    print('o esqueleto recebeu {} de dano'.format(combatee))
'''    
combatein2 = ee1 - energia
print('O esqueleto vai em sua direçao e disfere um ataque com sua rapieira, voce sofre {} de dano'.format(combatein2))'''
combatein2= e2h - energia
#print('O outro esqueleto vai em sua direçao e disfere um ataque com sua rapieira, voce sofre {} de dano'.format(combatein2)') 







