"""Gera itens.json do vídeo 75 "ACHE O INTRUSO" (estilo LOUSA DE ESCOLA, 4 cartões em fila).

Análise de 27/12 (Patrick aprovou): NÍVEIS que sobem (fácil -> médio -> difícil -> impossível, 10 rodadas cada) e
VIRADA no meio: do nível 3 em diante a lousa NÃO diz mais o tema ("qual é o intruso?"): você tem que descobrir a
regra sozinho. Metade das rodadas de geografia/Brasil (o que mais segura), o resto ciência, animais, corpo e matemática.
Formato diferente do 74 (detetive, sem alternativas) e do 73 (palco, grade 2x2): 4 cartões colados na lousa, lado a
lado, e na resposta o intruso ganha um círculo de giz e a regra aparece escrita. Sempre 1 intruso só (conferido).
Uso: py -3 itens.py   (desenha os emojis que faltam com a fonte Noto Color Emoji, licença OFL)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "68-verdade-ou-mentira"))
from itens import desenhar_emoji, nome   # mesmo desenho de emoji do vídeo 68

NIVEIS = {1: "FÁCIL", 2: "MÉDIO", 3: "DIFÍCIL", 4: "IMPOSSÍVEL"}

# (pergunta na lousa, [INTRUSO, outro, outro, outro], emojis (mesma ordem) ou None, regra escrita, fala da pergunta,
#  fala da resposta, extras)
P = [
    # ---------- NÍVEL 1: FÁCIL (a lousa diz o tema) ----------
    ("QUAL NÃO É FRUTA?", ["CENOURA", "MAÇÃ", "BANANA", "UVA"], "\U0001F955 \U0001F34E \U0001F34C \U0001F347",
     "CENOURA É RAIZ, NÃO FRUTA", "Primeira: qual não é fruta?", "A cenoura! Ela é uma raiz. Começou bem?"),
    ("QUAL NÃO É PAÍS?", ["PARIS", "BRASIL", "CHILE", "JAPÃO"], None,
     "PARIS É CIDADE (CAPITAL DA FRANÇA)", "Qual desses não é um país?", "Paris! É cidade, a capital da França."),
    ("QUAL NÃO É MAMÍFERO?", ["TUBARÃO", "CACHORRO", "BALEIA", "MORCEGO"], "\U0001F988 \U0001F415 \U0001F40B \U0001F987",
     "TUBARÃO É PEIXE", "Qual não é mamífero?", "O tubarão! Ele é peixe. A baleia e o morcego são mamíferos."),
    ("QUAL NÃO É COR DA BANDEIRA DO BRASIL?", ["VERMELHO", "VERDE", "AMARELO", "AZUL"], None,
     "A BANDEIRA É VERDE, AMARELA, AZUL E BRANCA", "Qual não é cor da bandeira do Brasil?", "Vermelho! Não tem vermelho na nossa bandeira."),
    ("QUAL NÃO É PLANETA?", ["LUA", "MARTE", "VÊNUS", "SATURNO"], None,
     "A LUA É SATÉLITE DA TERRA", "Qual desses não é planeta?", "A Lua! Ela é o satélite da Terra."),
    ("QUAL NÃO É ESTADO DO BRASIL?", ["RECIFE", "BAHIA", "PARANÁ", "GOIÁS"], None,
     "RECIFE É A CAPITAL DE PERNAMBUCO", "Qual não é estado do Brasil?", "Recife! É cidade, a capital de Pernambuco."),
    ("QUAL NÃO VIVE NA ÁGUA?", ["CAMELO", "POLVO", "GOLFINHO", "CARANGUEJO"], "\U0001F42A \U0001F419 \U0001F42C \U0001F980",
     "O CAMELO VIVE NO DESERTO", "Qual desses não vive na água?", "O camelo! Ele vive no deserto."),
    ("QUAL NÃO É CONTINENTE?", ["GROENLÂNDIA", "ÁFRICA", "EUROPA", "ÁSIA"], None,
     "A GROENLÂNDIA É UMA ILHA", "Qual desses não é continente?", "A Groenlândia! É a maior ilha do mundo, mas não é continente."),
    ("QUAL NÃO É INSTRUMENTO DE CORDA?", ["BATERIA", "VIOLÃO", "VIOLINO", "HARPA"], None,
     "BATERIA É DE PERCUSSÃO", "Qual não é instrumento de corda?", "A bateria! Ela é de percussão."),
    ("QUAL NÃO É OCEANO?", ["MEDITERRÂNEO", "ATLÂNTICO", "PACÍFICO", "ÍNDICO"], None,
     "O MEDITERRÂNEO É UM MAR", "Última do fácil: qual não é oceano?",
     "O Mediterrâneo! Ele é um mar. Fechou o fácil!", {"aviso": "TEM PEGADINHA!"}),
    # ---------- NÍVEL 2: MÉDIO ----------
    ("QUAL NÃO É CAPITAL DE PAÍS?", ["SYDNEY", "BRASÍLIA", "LIMA", "BUENOS AIRES"], None,
     "A CAPITAL DA AUSTRÁLIA É CAMBERRA", "Começando o médio: qual não é capital de país?",
     "Sydney! A capital da Austrália é Camberra. Caiu?", {"aviso": "TEM PEGADINHA!"}),
    ("QUAL NÃO É AVE?", ["MORCEGO", "PINGUIM", "AVESTRUZ", "GALINHA"], None,
     "MORCEGO É MAMÍFERO", "Qual desses não é ave?", "O morcego! Ele voa, mas é mamífero. E o pinguim é ave!"),
    ("QUAL NÃO FICA NA EUROPA?", ["EGITO", "ESPANHA", "SUÉCIA", "POLÔNIA"], None,
     "O EGITO FICA NA ÁFRICA", "Qual desses países não fica na Europa?", "O Egito! Ele fica na África."),
    ("QUAL NÃO É RIO DO BRASIL?", ["NILO", "AMAZONAS", "SÃO FRANCISCO", "PARANÁ"], None,
     "O NILO FICA NA ÁFRICA", "Qual não é rio do Brasil?", "O Nilo! Ele corre na África."),
    ("QUAL NÃO É RÉPTIL?", ["SAPO", "JACARÉ", "COBRA", "TARTARUGA"], "\U0001F438 \U0001F40A \U0001F40D \U0001F422",
     "O SAPO É ANFÍBIO", "Qual desses não é réptil?", "O sapo! Ele é anfíbio. Essa engana muita gente!"),
    ("QUAL NÃO É REGIÃO DO BRASIL?", ["LESTE", "NORTE", "NORDESTE", "SUL"], None,
     "AS 5 REGIÕES: NORTE, NORDESTE, CENTRO-OESTE, SUDESTE E SUL", "Qual não é região do Brasil?",
     "Leste! As regiões são Norte, Nordeste, Centro-Oeste, Sudeste e Sul.", {"dica": "SÃO 5 REGIÕES"}),
    ("QUAL NÃO FICA NA AMÉRICA DO SUL?", ["PANAMÁ", "URUGUAI", "VENEZUELA", "EQUADOR"], None,
     "O PANAMÁ FICA NA AMÉRICA CENTRAL", "Qual desses não fica na América do Sul?", "O Panamá! Ele fica na América Central."),
    ("QUAL NÃO É OSSO?", ["BÍCEPS", "FÊMUR", "TÍBIA", "CRÂNIO"], None,
     "BÍCEPS É MÚSCULO DO BRAÇO", "Qual desses não é osso?", "O bíceps! É um músculo do braço."),
    ("QUAL NÃO É ESTADO DO NORDESTE?", ["TOCANTINS", "CEARÁ", "PIAUÍ", "SERGIPE"], None,
     "TOCANTINS FICA NA REGIÃO NORTE", "Qual não é estado do Nordeste?", "Tocantins! Ele fica na região Norte."),
    ("QUAL NÃO É GÁS?", ["FERRO", "OXIGÊNIO", "HÉLIO", "NITROGÊNIO"], None,
     "FERRO É METAL", "Última do médio: qual não é gás?", "O ferro! É um metal. Fechou o médio!"),
    # ---------- NÍVEL 3: DIFÍCIL (virada: a lousa não diz o tema) ----------
    ("QUAL É O INTRUSO?", ["CUBA", "CHILE", "PERU", "COLÔMBIA"], None,
     "OS OUTROS FICAM NA AMÉRICA DO SUL", "Agora sem tema! Qual é o intruso?",
     "Cuba! Os outros ficam na América do Sul, e Cuba é uma ilha do Caribe."),
    ("QUAL É O INTRUSO?", ["LOBO", "LEÃO", "TIGRE", "ONÇA"], "\U0001F43A \U0001F981 \U0001F42F \U0001F406",
     "OS OUTROS SÃO FELINOS", "Qual é o intruso?", "O lobo! Os outros são felinos, da família do gato."),
    ("QUAL É O INTRUSO?", ["PLUTÃO", "MERCÚRIO", "VÊNUS", "TERRA"], None,
     "PLUTÃO É PLANETA ANÃO", "Descobre a regra: qual é o intruso?", "Plutão! Desde dois mil e seis ele é planeta anão."),
    ("QUAL É O INTRUSO?", ["BAHIA", "SÃO PAULO", "RIO DE JANEIRO", "MINAS GERAIS"], None,
     "OS OUTROS SÃO DO SUDESTE", "Qual estado é o intruso?", "A Bahia! Os outros são do Sudeste."),
    ("QUAL É O INTRUSO?", ["ARGENTINA", "PORTUGAL", "ANGOLA", "MOÇAMBIQUE"], None,
     "OS OUTROS FALAM PORTUGUÊS", "Qual é o intruso?", "A Argentina! Os outros falam português, igual a gente."),
    ("QUAL É O INTRUSO?", ["CUBO", "TRIÂNGULO", "QUADRADO", "CÍRCULO"], "\U0001F9CA \U0001F53A \U0001F7E6 \u26AA",
     "OS OUTROS SÃO FIGURAS PLANAS", "Qual é o intruso?", "O cubo! Os outros são figuras planas; o cubo tem três dimensões."),
    ("QUAL É O INTRUSO?", ["ALFACE", "MORANGO", "TOMATE", "PEPINO"], "\U0001F96C \U0001F353 \U0001F345 \U0001F952",
     "TOMATE E PEPINO TAMBÉM SÃO FRUTOS! ALFACE É FOLHA", "Pensa bem: qual é o intruso?",
     "A alface! Tomate e pepino têm semente, então são frutos. A alface é folha.", {"aviso": "TEM PEGADINHA!"}),
    ("QUAL É O INTRUSO?", ["SAARA", "EVEREST", "ACONCÁGUA", "KILIMANJARO"], None,
     "OS OUTROS SÃO MONTANHAS; O SAARA É DESERTO", "Qual é o intruso?", "O Saara! É deserto. Os outros são montanhas."),
    ("QUAL É O INTRUSO?", ["9", "3", "5", "7"], None,
     "OS OUTROS SÃO NÚMEROS PRIMOS", "Matemática: qual número é o intruso?",
     "O nove! Os outros são números primos; o nove dá pra dividir por três.", {"suspense": True}),
    ("QUAL É O INTRUSO?", ["SALVADOR", "BRASÍLIA", "GOIÂNIA", "CUIABÁ"], None,
     "AS OUTRAS FICAM NO CENTRO-OESTE", "Última do difícil: qual cidade é a intrusa?",
     "Salvador! As outras ficam no Centro-Oeste. Fechou o difícil!"),
    # ---------- NÍVEL 4: IMPOSSÍVEL (sem tema) ----------
    ("QUAL É O INTRUSO?", ["ALEMANHA", "JAPÃO", "ISLÂNDIA", "NOVA ZELÂNDIA"], None,
     "OS OUTROS SÃO PAÍSES-ILHA", "Nível impossível! Qual é o intruso?", "A Alemanha! Os outros são países feitos de ilhas."),
    ("QUAL É O INTRUSO?", ["PINGUIM", "GOLFINHO", "BALEIA", "FOCA"], "\U0001F427 \U0001F42C \U0001F40B \U0001F9AD",
     "OS OUTROS SÃO MAMÍFEROS", "Todos nadam. Qual é o intruso?", "O pinguim! Ele é ave. Os outros são mamíferos."),
    ("QUAL É O INTRUSO?", ["MATO GROSSO", "AMAZONAS", "PARÁ", "ACRE"], None,
     "OS OUTROS SÃO DA REGIÃO NORTE", "Qual estado é o intruso?", "Mato Grosso! Ele é do Centro-Oeste. Os outros são do Norte."),
    ("QUAL É O INTRUSO?", ["FRANÇA", "ITÁLIA", "MÉXICO", "IRLANDA"], "\U0001F1EB\U0001F1F7 \U0001F1EE\U0001F1F9 \U0001F1F2\U0001F1FD \U0001F1EE\U0001F1EA",
     "AS OUTRAS BANDEIRAS TÊM VERDE", "Olha as bandeiras: qual é a intrusa?", "A França! As outras bandeiras têm verde."),
    ("QUAL É O INTRUSO?", ["BRONZE", "OURO", "PRATA", "COBRE"], None,
     "BRONZE É UMA MISTURA DE METAIS", "Qual é o intruso?",
     "O bronze! Ele é uma mistura de cobre e estanho. Os outros são elementos químicos.", {"dica": "UM DELES É MISTURA"}),
    ("QUAL É O INTRUSO?", ["TITICACA", "NILO", "AMAZONAS", "MISSISSIPPI"], None,
     "TITICACA É LAGO; OS OUTROS SÃO RIOS", "Qual é o intruso?", "O Titicaca! É um lago. Os outros são rios."),
    ("QUAL É O INTRUSO?", ["XANGAI", "TÓQUIO", "PEQUIM", "SEUL"], None,
     "AS OUTRAS SÃO CAPITAIS", "Qual cidade é a intrusa?", "Xangai! É enorme, mas não é capital. As outras são."),
    ("QUAL É O INTRUSO?", ["BOTO", "PIRANHA", "PIRARUCU", "TAMBAQUI"], None,
     "O BOTO É MAMÍFERO; OS OUTROS SÃO PEIXES", "Bichos da Amazônia: qual é o intruso?",
     "O boto! Ele é mamífero. Os outros são peixes."),
    ("QUAL É O INTRUSO?", ["MARTE", "SATURNO", "URANO", "NETUNO"], None,
     "OS OUTROS TÊM ANÉIS", "Penúltima: qual planeta é o intruso?",
     "Marte! Os outros são gigantes e têm anéis. Se acertou, é fera!"),
    ("QUAL É O INTRUSO?", ["TORRE EIFFEL", "CRISTO REDENTOR", "MACHU PICCHU", "COLISEU"], None,
     "OS OUTROS SÃO AS 7 MARAVILHAS DO MUNDO MODERNO", "Última rodada: qual é o intruso?",
     "A Torre Eiffel! Os outros estão entre as sete maravilhas do mundo moderno.", {"suspense": True}),
]

# posição do intruso (0..3) em cada rodada, 10 de cada
POS = [2, 0, 3, 1, 2, 3, 0, 1, 3, 2, 0, 1, 2, 3, 0, 3, 1, 2, 0, 1,
       3, 0, 2, 1, 3, 0, 2, 1, 3, 0, 1, 2, 3, 0, 2, 1, 0, 3, 1, 2]


def main():
    from collections import Counter
    os.makedirs(os.path.join(HERE, "assets", "emoji"), exist_ok=True)
    assert len(P) == 40 and len(POS) == 40 and set(Counter(POS).values()) == {10}
    itens = []
    for i, linha in enumerate(P, 1):
        perg, cartas, ems, regra, fq, fr = linha[:6]
        ex = linha[6] if len(linha) > 6 else {}
        assert len(cartas) == 4 and len(set(cartas)) == 4, perg
        parte = (i - 1) // 10 + 1
        k = POS[i - 1]
        em = ems.split() if ems else [None] * 4
        assert len(em) == 4, perg
        for e in em:
            if e and not os.path.exists(os.path.join(HERE, "assets", "emoji", nome(e) + ".png")):
                desenhar_emoji(e, os.path.join(HERE, "assets", "emoji", nome(e) + ".png"))
        pares = list(zip(cartas, em))
        certo, outros = pares[0], pares[1:]
        ordem = outros[:k] + [certo] + outros[k:]
        ops = [o[0] for o in ordem]
        fala_ops = ", ".join(o.lower() for o in ops[:3]) + " ou " + ops[3].lower() + "?"
        r = {"n": i, "parte": parte, "parte_nome": NIVEIS[parte], "pergunta": perg, "cartas": ops,
             "emojis": [nome(o[1]) if o[1] else None for o in ordem], "certo": k, "regra": regra,
             "fala_q": fq + " " + fala_ops, "fala_r": fr, "count": 5.0 if parte <= 2 else 7.0}
        r.update({kk: v for kk, v in ex.items() if kk in ("aviso", "suspense", "dica")})
        if i == len(P):
            r["final"] = True
            r["count"] = 8.0
        itens.append(r)
    for em in ("\U0001F9FD", "\u270F\uFE0F", "\U0001F50E", "\U0001F914"):
        f = os.path.join(HERE, "assets", "emoji", nome(em) + ".png")
        if not os.path.exists(f):
            desenhar_emoji(em, f)
    json.dump(itens, open(os.path.join(HERE, "itens.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(itens), "rodadas")


if __name__ == "__main__":
    main()
