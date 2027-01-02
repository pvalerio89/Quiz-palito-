"""Gera itens.json do vídeo 74 "ADIVINHE O PAÍS PELAS PISTAS" (estilo MESA DE DETETIVE, sem alternativas).

Análise de 27/12 (Patrick aprovou): geografia no longo, NÍVEIS que sobem (fácil -> médio -> difícil -> impossível,
10 casos cada) e VIRADA no meio: do nível 3 em diante só 2 PISTAS por caso (antes 3). Formato diferente do 73
(palco com 4 alternativas): aqui NÃO tem alternativas ("só tempo", Patrick 2026-12-05): as pistas aparecem uma a uma
num quadro de cortiça, conta o tempo e o caso é resolvido com a bandeira e o nome do país.
Dificuldade média (Patrick 2026-12-15). Fatos conferidos, sem inventar; países diferentes dos usados no 72/73 quando deu.
Uso: py -3 itens.py   (desenha os emojis que faltam com a fonte Noto Color Emoji, licença OFL)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "68-verdade-ou-mentira"))
from itens import desenhar_emoji, nome   # mesmo desenho de emoji do vídeo 68

NIVEIS = {1: "FÁCIL", 2: "MÉDIO", 3: "DIFÍCIL", 4: "IMPOSSÍVEL"}

# (bandeira, PAÍS, [pistas da mais difícil para a mais fácil], fala da resposta, extras)
P = [
    # ---------- NÍVEL 1: FÁCIL (3 pistas) ----------
    ("\U0001F1EF\U0001F1F5", "JAPÃO", ["FICA NA ÁSIA E É FEITO DE ILHAS", "É A TERRA DO SUSHI E DOS SAMURAIS", "A CAPITAL É TÓQUIO"],
     "É o Japão! Começou bem?"),
    ("\U0001F1EA\U0001F1EC", "EGITO", ["FICA NO NORTE DA ÁFRICA", "O RIO NILO PASSA POR LÁ", "TEM AS PIRÂMIDES DE GIZÉ"],
     "O Egito! As pirâmides têm mais de quatro mil anos."),
    ("\U0001F1EE\U0001F1F9", "ITÁLIA", ["A PIZZA NASCEU LÁ", "TEM O COLISEU", "O MAPA PARECE UMA BOTA"],
     "Itália! A pizza nasceu em Nápoles."),
    ("\U0001F1E6\U0001F1FA", "AUSTRÁLIA", ["É UM PAÍS DO TAMANHO DE UM CONTINENTE", "TEM A CASA DE ÓPERA DE SYDNEY",
                                          "É A TERRA DO CANGURU E DO COALA"],
     "A Austrália! E o canguru só vive solto lá."),
    ("\U0001F1EB\U0001F1F7", "FRANÇA", ["É FAMOSA PELOS QUEIJOS E PELO CROISSANT", "O MUSEU DO LOUVRE FICA LÁ",
                                       "TEM A TORRE EIFFEL"],
     "A França! A Torre Eiffel fica em Paris."),
    ("\U0001F1F2\U0001F1FD", "MÉXICO", ["FICA NA AMÉRICA DO NORTE", "TEM PIRÂMIDES DOS MAIAS E DOS ASTECAS",
                                       "É A TERRA DO TACO E DO SOMBRERO"],
     "O México! Muita gente acha que pirâmide só tem no Egito."),
    ("\U0001F1FA\U0001F1F8", "ESTADOS UNIDOS", ["TEM CINQUENTA ESTADOS", "HOLLYWOOD FICA LÁ", "TEM A ESTÁTUA DA LIBERDADE"],
     "Os Estados Unidos! A estátua fica em Nova York."),
    ("\U0001F1E8\U0001F1F3", "CHINA", ["O PANDA-GIGANTE VIVE SOLTO LÁ", "TEM MAIS DE UM BILHÃO DE PESSOAS",
                                      "TEM A GRANDE MURALHA"],
     "A China! A muralha tem milhares de quilômetros."),
    ("\U0001F1E6\U0001F1F7", "ARGENTINA", ["É VIZINHA DO BRASIL", "O TANGO NASCEU LÁ", "O MESSI NASCEU LÁ"],
     "A Argentina! Caiu no primeiro?"),
    ("\U0001F1F5\U0001F1F9", "PORTUGAL", ["FICA NA EUROPA, AO LADO DA ESPANHA", "AS CARAVELAS DE CABRAL SAÍRAM DE LÁ",
                                         "O CRISTIANO RONALDO NASCEU LÁ"],
     "Portugal! Fechou o nível fácil."),
    # ---------- NÍVEL 2: MÉDIO (3 pistas) ----------
    ("\U0001F1EE\U0001F1F3", "ÍNDIA", ["TEM MAIS DE UM BILHÃO DE PESSOAS", "LÁ A VACA É SAGRADA E ANDA SOLTA NA RUA",
                                      "TEM O TAJ MAHAL"],
     "A Índia! Hoje ela tem até mais gente que a China."),
    ("\U0001F1EC\U0001F1F7", "GRÉCIA", ["TEM MAIS DE SEIS MIL ILHAS", "AS OLIMPÍADAS NASCERAM LÁ", "A CAPITAL É ATENAS"],
     "A Grécia! Os primeiros jogos olímpicos foram lá."),
    ("\U0001F1F7\U0001F1FA", "RÚSSIA", ["FICA EM DOIS CONTINENTES", "TEM A SIBÉRIA, UMA DAS REGIÕES MAIS FRIAS DO MUNDO",
                                       "É O MAIOR PAÍS DO MUNDO"],
     "A Rússia! Ela é quase o dobro do Brasil."),
    ("\U0001F1E8\U0001F1E6", "CANADÁ", ["É O SEGUNDO MAIOR PAÍS DO MUNDO", "LÁ SE FALA INGLÊS E FRANCÊS",
                                       "TEM UMA FOLHA VERMELHA NA BANDEIRA"],
     "O Canadá! A folha é de uma árvore chamada bordo."),
    ("\U0001F1F5\U0001F1EA", "PERU", ["TEM LHAMAS E A CORDILHEIRA DOS ANDES", "O CEVICHE É O PRATO MAIS FAMOSO DE LÁ",
                                     "TEM AS RUÍNAS DE MACHU PICCHU"],
     "O Peru! Machu Picchu fica lá no alto das montanhas."),
    ("\U0001F1F3\U0001F1F1", "HOLANDA", ["BOA PARTE FICA ABAIXO DO NÍVEL DO MAR", "TEM MAIS BICICLETAS DO QUE PESSOAS",
                                        "É FAMOSA PELAS TULIPAS E PELOS MOINHOS"],
     "A Holanda, que também se chama Países Baixos!", {"aviso": "PENSE BEM!"}),
    ("\U0001F1F0\U0001F1EA", "QUÊNIA", ["A LINHA DO EQUADOR PASSA POR LÁ", "É FAMOSO PELOS SAFÁRIS E PELOS MARATONISTAS",
                                       "A CAPITAL É NAIRÓBI"],
     "O Quênia! Os quenianos vivem ganhando maratona."),
    ("\U0001F1F9\U0001F1F7", "TURQUIA", ["FICA UM PEDAÇO NA EUROPA E OUTRO NA ÁSIA", "TEM OS BALÕES DA CAPADÓCIA",
                                        "A MAIOR CIDADE É ISTAMBUL"],
     "A Turquia! Istambul fica nos dois continentes."),
    ("\U0001F1E9\U0001F1EA", "ALEMANHA", ["GANHOU QUATRO COPAS DO MUNDO", "TEM A FESTA DA CERVEJA, A OKTOBERFEST",
                                         "A CAPITAL É BERLIM"],
     "A Alemanha! Caiu na primeira pista? A Itália também tem quatro.", {"aviso": "TEM PEGADINHA!"}),
    ("\U0001F1E8\U0001F1F1", "CHILE", ["É COMPRIDO E BEM FININHO", "TEM O DESERTO DO ATACAMA", "A CAPITAL É SANTIAGO"],
     "O Chile! Fechou o nível médio."),
    # ---------- NÍVEL 3: DIFÍCIL (virada: só 2 pistas) ----------
    ("\U0001F1EE\U0001F1F8", "ISLÂNDIA", ["TEM VULCÕES E GÊISERES NO MEIO DO GELO", "A CAPITAL É REYKJAVIK"],
     "A Islândia! Terra do fogo e do gelo."),
    ("\U0001F1F3\U0001F1FF", "NOVA ZELÂNDIA", ["TEM MAIS OVELHAS DO QUE PESSOAS", "É TERRA DOS MAORIS E DO PÁSSARO KIWI"],
     "A Nova Zelândia! O kiwi é um pássaro que não voa."),
    ("\U0001F1F2\U0001F1E6", "MARROCOS", ["FICA NA ÁFRICA, BEM PERTINHO DA ESPANHA", "TEM A CIDADE DE MARRAKECH"],
     "O Marrocos! Foi a primeira seleção africana na semifinal de uma Copa."),
    ("\U0001F1F3\U0001F1F4", "NORUEGA", ["TEM FIORDES, O MAR ENTRE MONTANHAS", "A CAPITAL É OSLO"],
     "A Noruega! E dá pra ver a aurora boreal."),
    ("\U0001F1E8\U0001F1FA", "CUBA", ["É UMA ILHA NO CARIBE", "A CAPITAL É HAVANA, CHEIA DE CARROS ANTIGOS"],
     "Cuba! Os carros de lá parecem de filme antigo.", {"dica": "FICA PERTO DA FLÓRIDA"}),
    ("\U0001F1FB\U0001F1F3", "VIETNÃ", ["TEM A BAÍA DE HA LONG", "A CAPITAL É HANÓI"],
     "O Vietnã! Essa derruba muita gente."),
    ("\U0001F1E8\U0001F1ED", "SUÍÇA", ["NÃO TEM MAR E É FAMOSA PELOS RELÓGIOS", "A BANDEIRA É QUADRADA, COM UMA CRUZ BRANCA"],
     "A Suíça! A bandeira dela é quadrada mesmo."),
    ("\U0001F1F0\U0001F1F7", "COREIA DO SUL", ["O K-POP NASCEU LÁ", "A CAPITAL É SEUL"],
     "A Coreia do Sul! Terra do K-pop."),
    ("\U0001F1E8\U0001F1F4", "COLÔMBIA", ["TEM PRAIA NO OCEANO PACÍFICO E NO MAR DO CARIBE", "É FAMOSA PELO CAFÉ E A CAPITAL É BOGOTÁ"],
     "A Colômbia! Vizinha do Brasil."),
    ("\U0001F1F2\U0001F1EC", "MADAGASCAR", ["É UMA ILHA ENORME PERTO DA ÁFRICA", "É A CASA DOS LÊMURES"],
     "Madagascar! Os lêmures só vivem soltos lá. Fechou o difícil!"),
    # ---------- NÍVEL 4: IMPOSSÍVEL (2 pistas) ----------
    ("\U0001F1F2\U0001F1F3", "MONGÓLIA", ["NÃO TEM MAR E FICA ENTRE A RÚSSIA E A CHINA", "MUITA GENTE MORA EM TENDAS REDONDAS"],
     "A Mongólia! As tendas se chamam iurtas."),
    ("\U0001F1E7\U0001F1F4", "BOLÍVIA", ["NÃO TEM MAR, MAS TEM MARINHA", "TEM O MAIOR DESERTO DE SAL DO MUNDO"],
     "A Bolívia! A marinha dela navega no lago Titicaca.", {"aviso": "TEM PEGADINHA!"}),
    ("\U0001F1F3\U0001F1F5", "NEPAL", ["A BANDEIRA NÃO É UM RETÂNGULO", "TEM O MONTE EVEREST"],
     "O Nepal! A bandeira dele são dois triângulos."),
    ("\U0001F1EB\U0001F1EE", "FINLÂNDIA", ["TEM MAIS DE CEM MIL LAGOS", "É A TERRA OFICIAL DO PAPAI NOEL"],
     "A Finlândia! A vila do Papai Noel fica na Lapônia."),
    ("\U0001F1F5\U0001F1FE", "PARAGUAI", ["É VIZINHO DO BRASIL E NÃO TEM MAR", "DIVIDE A USINA DE ITAIPU COM O BRASIL"],
     "O Paraguai! Itaipu é dos dois países."),
    ("\U0001F1EA\U0001F1F9", "ETIÓPIA", ["DIZEM QUE O CAFÉ FOI DESCOBERTO LÁ", "FICA NO CHIFRE DA ÁFRICA"],
     "A Etiópia! Se acertou, você é detetive de verdade."),
    ("\U0001F1EE\U0001F1E9", "INDONÉSIA", ["TEM MAIS DE DEZESSETE MIL ILHAS", "É A CASA DO DRAGÃO-DE-KOMODO"],
     "A Indonésia! A ilha de Bali também fica lá."),
    ("\U0001F1FA\U0001F1FE", "URUGUAI", ["GANHOU A PRIMEIRA COPA DO MUNDO, EM 1930", "A CAPITAL É MONTEVIDÉU"],
     "O Uruguai! E ganhou de novo em cinquenta, no Maracanã."),
    ("\U0001F1FB\U0001F1E6", "VATICANO", ["É O MENOR PAÍS DO MUNDO", "FICA DENTRO DE ROMA"],
     "O Vaticano! É onde mora o Papa.", {"suspense": True}),
    ("\U0001F1F0\U0001F1FF", "CAZAQUISTÃO", ["É O MAIOR PAÍS DO MUNDO SEM MAR", "FICA NA ÁSIA CENTRAL, AO SUL DA RÚSSIA"],
     "O Cazaquistão! Se acertou esse, você é o maior detetive do canal!", {"suspense": True}),
]

ENTRADA = ["Primeiro caso!", "Caso dois!", "Caso três!", "Próximo caso!", "Caso cinco!", "Agora, esse aqui:",
           "Caso sete!", "Esse é famoso:", "Caso nove!", "Último caso do fácil!",
           "Começando o médio!", "Caso doze!", "Esse é grandão:", "Caso quatorze!", "Bora pra América do Sul?",
           "Esse aqui é na Europa:", "Agora na África:", "Caso dezoito!", "Cuidado com esse!", "Último do médio!",
           "Só duas pistas!", "Agora lá do outro lado do mundo:", "Caso vinte e três!", "Bem lá no norte:",
           "Caso vinte e cinco!", "Esse derruba muita gente:", "Caso vinte e sete!", "Caso vinte e oito!",
           "Caso vinte e nove!", "Último do difícil!",
           "Nível impossível!", "Cuidado, tem pegadinha:", "Caso trinta e três!", "Caso trinta e quatro!",
           "Esse é vizinho:", "Caso trinta e seis!", "Caso trinta e sete!", "Caso trinta e oito!", "Penúltimo caso!",
           "Último caso!"]
ROT = ["Primeira pista:", "Segunda pista:", "Última pista:"]


def main():
    os.makedirs(os.path.join(HERE, "assets", "emoji"), exist_ok=True)
    assert len(P) == 40 and len(ENTRADA) == 40
    for em in ("\U0001F50D", "\U0001F575\uFE0F", "\U0001F4C1", "\U0001F30D", "\U0001F4CC", "\u2753"):
        f = os.path.join(HERE, "assets", "emoji", nome(em) + ".png")
        if not os.path.exists(f):
            desenhar_emoji(em, f)
    itens = []
    for i, linha in enumerate(P, 1):
        em, pais, pistas, fr = linha[:4]
        ex = linha[4] if len(linha) > 4 else {}
        parte = (i - 1) // 10 + 1
        assert len(pistas) == (3 if parte <= 2 else 2), pais
        f = os.path.join(HERE, "assets", "emoji", nome(em) + ".png")
        if not os.path.exists(f):
            desenhar_emoji(em, f)
        rot = ROT if len(pistas) == 3 else ["Primeira pista:", "Última pista:"]
        falas = [(ENTRADA[i - 1] + " " if k == 0 else "") + rot[k] + " " + p.lower() + "."
                 for k, p in enumerate(pistas)]
        r = {"n": i, "parte": parte, "parte_nome": NIVEIS[parte], "emoji": nome(em), "pais": pais, "pistas": pistas,
             "falas_q": falas, "fala_r": fr, "count": 5.0}
        r.update({kk: v for kk, v in ex.items() if kk in ("aviso", "suspense", "dica")})
        if i == len(P):
            r["final"] = True
            r["count"] = 7.0
        itens.append(r)
    paises = [r["pais"] for r in itens]
    assert len(paises) == len(set(paises)), "país repetido"
    json.dump(itens, open(os.path.join(HERE, "itens.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(itens), "casos")


if __name__ == "__main__":
    main()
