"""Gera itens.json do vídeo 69 "QUAL É MAIOR? DUELO" (estilo DUELO: dois cartões lado a lado + VS).

40 duelos em 4 partes de 10 (Animais, Brasil e mundo, Comida e dia a dia, Espaço e história). Em cada duelo
aparecem dois cartões (emoji + nome) e a pergunta na barra do topo ("QUAL É MAIS PESADO?"); o espectador escolhe
o lado antes do tempo acabar. Na resposta o cartão certo brilha, o outro apaga, e os números de cada um aparecem
numa pílula EMBAIXO do cartão (nada por cima, Patrick 2026-12-20). Dificuldade média (Patrick 2026-12-15): duelos
que parecem fáceis e enganam. Fatos conferidos (valores arredondados, sem inventar).
Uso: py -3 itens.py   (desenha os emojis que faltam com a fonte Noto Color Emoji, licença OFL)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "68-verdade-ou-mentira"))
from itens import desenhar_emoji, nome   # mesmo desenho de emoji do vídeo 68

PARTES = {1: "ANIMAIS", 2: "BRASIL E MUNDO", 3: "COMIDA E CASA", 4: "ESPAÇO E HISTÓRIA"}

# (pergunta na tela, (emoji, nome, valor), (emoji, nome, valor), lado certo 0/1, fala da pergunta, fala da resposta, extras)
P = [
    # ---------- ANIMAIS ----------
    ("QUAL É MAIS RÁPIDO?", ("\U0001F406", "GUEPARDO", "até 110 km/h"), ("\U0001F40E", "CAVALO", "até 88 km/h"), 0,
     "Pra começar: quem corre mais, o guepardo ou o cavalo?", "O guepardo! Ele passa dos cem quilômetros por hora."),
    ("QUAL VIVE MAIS?", ("\U0001F418", "ELEFANTE", "uns 70 anos"), ("\U0001F422", "TARTARUGA-GIGANTE", "mais de 150 anos"), 1,
     "Quem vive mais: o elefante ou a tartaruga-gigante?", "A tartaruga-gigante! Ela passa dos cento e cinquenta anos."),
    ("QUAL É MAIS PESADO?", ("\U0001F981", "LEÃO", "até 250 kg"), ("\U0001F43B\u200D\u2744\uFE0F", "URSO-POLAR", "até 700 kg"), 1,
     "Quem pesa mais: o leão ou o urso-polar?", "O urso-polar! Ele pode pesar quase três leões."),
    ("QUAL TEM MAIS PERNAS?", ("\U0001F577\uFE0F", "ARANHA", "8 pernas"), ("\U0001F41D", "ABELHA", "6 pernas"), 0,
     "Quem tem mais pernas: a aranha ou a abelha?", "A aranha! Oito pernas, e a abelha tem seis."),
    ("QUAL É MAIS PESADO?", ("\U0001F995", "BRAQUIOSSAURO", "uns 50 toneladas"), ("\U0001F40B", "BALEIA-AZUL", "até 150 toneladas"), 1,
     "Agora um duelo gigante: quem é mais pesado, o dinossauro braquiossauro ou a baleia-azul?",
     "A baleia-azul! Ela é o animal mais pesado que já existiu, mais até que os dinossauros."),
    ("QUAL DORME MAIS?", ("\U0001F408", "GATO", "12 a 16 horas"), ("\U0001F428", "COALA", "18 a 22 horas"), 1,
     "Quem dorme mais por dia: o gato ou o coala?", "O coala! Ele dorme quase o dia inteiro."),
    ("QUAL VIVE MAIS?", ("\U0001F99C", "PAPAGAIO", "50 a 80 anos"), ("\U0001F415", "CACHORRO", "10 a 15 anos"), 0,
     "Quem vive mais: o papagaio ou o cachorro?", "O papagaio! Tem papagaio que vive mais que o dono.", {"aviso": "ESSA ENGANA!"}),
    ("QUAL É MAIS RÁPIDO?", ("\U0001F3CE\uFE0F", "CARRO DE FÓRMULA 1", "uns 370 km/h"), ("\U0001F985", "FALCÃO-PEREGRINO", "uns 390 km/h"), 1,
     "Cuidado com essa: quem é mais rápido, um carro de Fórmula 1 ou o falcão-peregrino mergulhando?",
     "O falcão-peregrino! No mergulho ele passa um carro de Fórmula 1.", {"aviso": "TEM PEGADINHA!"}),
    ("QUAL VIVE MAIS?", ("\U0001F439", "HAMSTER", "2 a 3 anos"), ("\U0001F41C", "FORMIGA-RAINHA", "até 28 anos"), 1,
     "Quem vive mais: o hamster ou a formiga-rainha?", "A formiga-rainha! Ela pode viver quase trinta anos."),
    ("QUAL APARECEU PRIMEIRO NA TERRA?", ("\U0001F333", "ÁRVORES", "uns 385 milhões de anos"), ("\U0001F988", "TUBARÕES", "uns 450 milhões de anos"), 1,
     "Última dos animais, e é difícil: o que apareceu primeiro na Terra, as árvores ou os tubarões?",
     "Os tubarões! Eles já nadavam no mar antes de existir árvore.", {"suspense": True}),
    # ---------- BRASIL E MUNDO ----------
    ("QUAL PAÍS É MAIOR?", ("\U0001F1E7\U0001F1F7", "BRASIL", "8,5 milhões de km²"), ("\U0001F1FA\U0001F1F8", "ESTADOS UNIDOS", "9,8 milhões de km²"), 1,
     "Qual país é maior: o Brasil ou os Estados Unidos?", "Os Estados Unidos! Mas o Brasil não fica muito atrás."),
    ("QUAL ESTADO É MAIOR?", ("\U0001F6F6", "AMAZONAS", "1,56 milhão de km²"), ("\U0001FAD0", "PARÁ", "1,25 milhão de km²"), 0,
     "Qual estado é maior: o Amazonas ou o Pará?", "O Amazonas! É o maior estado do Brasil."),
    ("QUAL TEM MAIS GENTE?", ("\U0001F1E8\U0001F1F3", "CHINA", "1,41 bilhão"), ("\U0001F1EE\U0001F1F3", "ÍNDIA", "1,43 bilhão"), 1,
     "Qual país tem mais gente: a China ou a Índia?", "A Índia! Ela passou a China em dois mil e vinte e três.", {"aviso": "ESSA MUDOU!"}),
    ("QUAL TEM MAIS ILHAS?", ("\U0001F1F5\U0001F1ED", "FILIPINAS", "uns 7 mil"), ("\U0001F1F8\U0001F1EA", "SUÉCIA", "mais de 260 mil"), 1,
     "Qual país tem mais ilhas: as Filipinas ou a Suécia?", "A Suécia! São mais de duzentas e sessenta mil ilhas."),
    ("QUAL É MAIOR?", ("\U0001F1EC\U0001F1F1", "GROENLÂNDIA", "2,2 milhões de km²"), ("\U0001F992", "ÁFRICA", "30 milhões de km²"), 1,
     "No mapa parece igual, mas qual é maior: a Groenlândia ou a África?", "A África! O mapa engana: ela é catorze vezes maior."),
    ("QUAL FICA MAIS AO NORTE?", ("\U0001F1F5\U0001F1F9", "LISBOA", "38° norte"), ("\U0001F5FD", "NOVA YORK", "40° norte"), 1,
     "Qual cidade fica mais ao norte: Lisboa ou Nova York?", "Nova York! Fica um pouquinho mais pra cima que Lisboa.", {"aviso": "TEM PEGADINHA!"}),
    ("QUAL É MAIS ALTO?", ("\U0001F6A0", "PÃO DE AÇÚCAR", "396 metros"), ("\U0001F3D9\uFE0F", "BURJ KHALIFA", "828 metros"), 1,
     "Qual é mais alto: o morro do Pão de Açúcar ou o prédio Burj Khalifa?", "O Burj Khalifa! O prédio tem mais que o dobro da altura do morro."),
    ("QUAL TEM MAIS GENTE?", ("\U0001F9C0", "MINAS GERAIS", "20,5 milhões"), ("\U0001F3D6\uFE0F", "RIO DE JANEIRO", "16 milhões"), 0,
     "Qual estado tem mais gente: Minas Gerais ou o Rio de Janeiro?", "Minas Gerais! É o segundo estado com mais gente no Brasil."),
    ("QUAL TEM MAIS PAÍSES?", ("\U0001F30D", "ÁFRICA", "54 países"), ("\U0001F1EA\U0001F1FA", "EUROPA", "uns 44 países"), 0,
     "Qual continente tem mais países: a África ou a Europa?", "A África! São cinquenta e quatro países."),
    ("QUAL É MAIS LARGA?", ("\U0001F315", "LUA", "3.474 km"), ("\U0001F1E6\U0001F1FA", "AUSTRÁLIA", "uns 4.000 km"), 1,
     "Última do mundo: o que é mais largo, a Lua inteira ou a Austrália?", "A Austrália! De um lado ao outro ela é mais larga que a Lua.", {"suspense": True}),
    # ---------- COMIDA E CASA ----------
    ("QUAL TEM MAIS VITAMINA C?", ("\U0001F34A", "LARANJA", "53 mg em 100 g"), ("\U0001F95D", "KIWI", "93 mg em 100 g"), 1,
     "Qual tem mais vitamina C: a laranja ou o kiwi?", "O kiwi! Tem quase o dobro da laranja."),
    ("QUAL TEM MAIS AÇÚCAR?", ("\U0001F34E", "1 MAÇÃ", "uns 19 g"), ("\U0001F964", "1 LATA DE REFRI", "uns 35 g"), 1,
     "Qual tem mais açúcar: uma maçã ou uma lata de refrigerante?", "A lata de refrigerante! Quase o dobro da maçã."),
    ("QUAL TEM MAIS CAFEÍNA?", ("\u2615", "XÍCARA DE CAFÉ", "uns 95 mg"), ("\U0001F375", "XÍCARA DE CHÁ PRETO", "uns 47 mg"), 0,
     "Qual tem mais cafeína: uma xícara de café ou uma de chá preto?", "O café! Tem o dobro do chá preto."),
    ("QUAL TEM MAIS ÁGUA?", ("\U0001F349", "MELANCIA", "92% de água"), ("\U0001F952", "PEPINO", "96% de água"), 1,
     "Qual tem mais água: a melancia ou o pepino?", "O pepino! Ele é quase só água.", {"aviso": "TEM PEGADINHA!"}),
    ("QUAL TEM MAIS CALORIAS?", ("\U0001F951", "ABACATE", "160 kcal em 100 g"), ("\U0001F34C", "BANANA", "89 kcal em 100 g"), 0,
     "Qual tem mais calorias: o abacate ou a banana?", "O abacate! Ele tem muita gordura boa."),
    ("QUAL É MAIS PESADO?", ("\U0001F4A7", "1 LITRO DE ÁGUA", "1 kg"), ("\U0001FAD2", "1 LITRO DE ÓLEO", "uns 920 g"), 0,
     "Qual pesa mais: um litro de água ou um litro de óleo?", "A água! Por isso o óleo fica boiando em cima dela."),
    ("QUAL CONGELA PRIMEIRO?", ("\U0001F30A", "ÁGUA DO MAR", "abaixo de 0 °C"), ("\U0001F6B0", "ÁGUA DA TORNEIRA", "a 0 °C"), 1,
     "No freezer, qual congela primeiro: a água do mar ou a água da torneira?", "A da torneira! O sal faz a água do mar demorar mais pra congelar."),
    ("QUAL GASTA MAIS LUZ?", ("\U0001F9CA", "GELADEIRA", "uns 150 watts"), ("\U0001F6BF", "CHUVEIRO ELÉTRICO", "uns 5.500 watts"), 1,
     "Ligados ao mesmo tempo, qual gasta mais luz: a geladeira ou o chuveiro elétrico?", "O chuveiro! Ligado, ele gasta como umas trinta geladeiras."),
    ("QUAL BOLA É MAIS PESADA?", ("\U0001F3C0", "BASQUETE", "uns 600 g"), ("\u26BD", "FUTEBOL", "uns 430 g"), 0,
     "Qual bola é mais pesada: a de basquete ou a de futebol?", "A de basquete! Pesa quase duzentos gramas a mais."),
    ("QUEM TEM MAIS OSSOS?", ("\U0001F9D1", "ADULTO", "206 ossos"), ("\U0001F476", "BEBÊ", "uns 300 ossos"), 1,
     "Última de casa: quem tem mais ossos, um adulto ou um bebê?", "O bebê! Ele tem uns trezentos, e muitos se juntam quando ele cresce.", {"suspense": True}),
    # ---------- ESPAÇO E HISTÓRIA ----------
    ("QUAL É MAIS QUENTE?", ("\U0001FAA8", "MERCÚRIO", "até 430 °C"), ("\U0001F30B", "VÊNUS", "uns 465 °C"), 1,
     "Qual planeta é mais quente: Mercúrio, que é o mais perto do Sol, ou Vênus?", "Vênus! O ar grosso dele prende o calor como uma estufa.", {"aviso": "TEM PEGADINHA!"}),
    ("QUAL É MAIOR?", ("\U0001F319", "LUA", "3.474 km"), ("\u2744\uFE0F", "PLUTÃO", "2.377 km"), 0,
     "Qual é maior: a nossa Lua ou Plutão?", "A Lua! Plutão é menor que a nossa Lua."),
    ("QUEM FOI AO ESPAÇO PRIMEIRO?", ("\U0001F436", "CACHORRO", "1957"), ("\U0001F412", "MACACO", "1949"), 1,
     "Quem foi ao espaço primeiro: um cachorro ou um macaco?", "O macaco! Em mil novecentos e quarenta e nove, antes da cachorrinha Laika."),
    ("QUAL TEM MAIS LUAS?", ("\U0001F7E0", "JÚPITER", "uns 95"), ("\U0001FA90", "SATURNO", "mais de 270"), 1,
     "Qual planeta tem mais luas: Júpiter ou Saturno?", "Saturno! Já acharam mais de duzentas e setenta."),
    ("QUAL VEIO PRIMEIRO?", ("\u260E\uFE0F", "TELEFONE", "1876"), ("\U0001F4A1", "LÂMPADA", "1879"), 0,
     "O que foi inventado primeiro: o telefone ou a lâmpada?", "O telefone! Três anos antes da lâmpada."),
    ("QUAL ESTRELA ESTÁ MAIS PERTO?", ("\u2B50", "ALFA CENTAURI", "4 anos-luz"), ("\u2600\uFE0F", "SOL", "8 minutos-luz"), 1,
     "Qual estrela está mais perto da Terra: Alfa Centauri ou o Sol?", "O Sol! Ele também é uma estrela, e é a mais perto de nós.", {"aviso": "TEM PEGADINHA!"}),
    ("QUAL É MAIS ANTIGA?", ("\U0001F393", "UNIVERSIDADE DE OXFORD", "aulas desde 1096"), ("\U0001F3FA", "CAPITAL DOS ASTECAS", "fundada em 1325"), 0,
     "Qual é mais antiga: a Universidade de Oxford ou a capital dos astecas?", "Oxford! Já tinha aula lá mais de duzentos anos antes."),
    ("QUAL VEIO PRIMEIRO?", ("\U0001F1E7\U0001F1F7", "INDEPENDÊNCIA DO BRASIL", "1822"), ("\U0001F1FA\U0001F1F8", "INDEPENDÊNCIA DOS EUA", "1776"), 1,
     "Qual independência veio primeiro: a do Brasil ou a dos Estados Unidos?", "A dos Estados Unidos! Em mil setecentos e setenta e seis."),
    ("QUAL É MAIS PESADO?", ("\u2601\uFE0F", "1 NUVEM BRANCA", "uns 500 toneladas"), ("\u2708\uFE0F", "1 AVIÃO JUMBO", "uns 400 toneladas"), 0,
     "Qual pesa mais: uma nuvem branca comum ou um avião jumbo cheio?", "A nuvem! A água dela pesa umas quinhentas toneladas.", {"suspense": True}),
    ("CLEÓPATRA VIVEU MAIS PERTO DE...", ("\U0001F53A", "CONSTRUÇÃO DA PIRÂMIDE", "2.500 anos antes"), ("\U0001F680", "HOMEM NA LUA", "2.000 anos depois"), 1,
     "A última! A rainha Cleópatra viveu mais perto de quê: da construção da Grande Pirâmide ou do homem pisando na Lua?",
     "Do homem na Lua! A pirâmide já era antiga pra Cleópatra.", {"suspense": True}),
]

REACAO = ["Começou bem?", "", "", "", "Essa engana!", "", "", "Caiu?", "", "",
          "", "", "", "Caiu nessa?", "", "", "", "", "", "Se acertou, é fera!",
          "", "", "", "Muita gente erra!", "", "", "", "", "", "",
          "", "", "Caiu?", "", "", "", "", "", "", ""]


TROCA = {3, 6, 15, 17, 21, 34}


def main():
    os.makedirs(os.path.join(HERE, "assets", "emoji"), exist_ok=True)
    assert len(P) == 40 and len(REACAO) == 40
    itens = []
    for i, linha in enumerate(P, 1):
        perg, a, b2, certo, fq, fr = linha[:6]
        ex = linha[6] if len(linha) > 6 else {}
        if i in TROCA:                       # equilibra o lado certo (20 esquerda, 20 direita)
            a, b2, certo = b2, a, 1 - certo
        lados = []
        for em, nm, val in (a, b2):
            f = os.path.join(HERE, "assets", "emoji", nome(em) + ".png")
            if not os.path.exists(f):
                desenhar_emoji(em, f)
            lados.append({"emoji": nome(em), "nome": nm, "valor": val})
        parte = (i - 1) // 10 + 1
        r = {"n": i, "parte": parte, "parte_nome": PARTES[parte], "pergunta": perg, "lados": lados, "certo": certo,
             "fala_q": fq, "fala_r": (fr + " " + REACAO[i - 1]).strip(), "count": 7.0 if i > 3 else 5.0}
        r.update({k: v for k, v in ex.items() if k in ("aviso", "suspense")})
        if i == len(P):
            r["final"] = True
            r["count"] = 9.0
        itens.append(r)
    json.dump(itens, open(os.path.join(HERE, "itens.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(itens), "duelos; certo à direita:", sum(r["certo"] for r in itens))


if __name__ == "__main__":
    main()
