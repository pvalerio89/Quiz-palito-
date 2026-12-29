"""Gera itens.json do vídeo 72 "VOLTA AO MUNDO EM 40 PERGUNTAS" (estilo AEROPORTO / PAINEL DE EMBARQUE).

Análise de 27/12 (Patrick aprovou): longo com NÍVEIS QUE SOBEM (fácil -> médio -> difícil -> impossível), virada no
meio ("AGORA VALE O DOBRO" nos níveis 3 e 4) e tema de geografia/bandeiras/Brasil, que é o que mais segura até o fim.
40 perguntas em 4 níveis de 10, 3 alternativas. Dificuldade média (Patrick 2026-12-15): erradas plausíveis.
Fatos conferidos, sem inventar.
Uso: py -3 itens.py   (desenha os emojis que faltam com a fonte Noto Color Emoji, licença OFL)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "68-verdade-ou-mentira"))
from itens import desenhar_emoji, nome   # mesmo desenho de emoji do vídeo 68

NIVEIS = {1: "FÁCIL", 2: "MÉDIO", 3: "DIFÍCIL", 4: "IMPOSSÍVEL"}
VALE = {1: 1, 2: 1, 3: 2, 4: 2}          # virada no meio: a partir do nível 3 vale o dobro

# (emoji, pergunta na tela, [CERTA, errada, errada], fala da pergunta, fala da resposta, extras)
P = [
    # ---------- NÍVEL 1: FÁCIL ----------
    ("\U0001F1E7\U0001F1F7", "QUAL É A CAPITAL DO BRASIL?", ["BRASÍLIA", "RIO DE JANEIRO", "SÃO PAULO"],
     "Decolando! Qual é a capital do Brasil?", "Brasília! Ela virou capital em mil novecentos e sessenta."),
    ("\U0001F1EF\U0001F1F5", "ESSA BANDEIRA É DE QUAL PAÍS?", ["JAPÃO", "CHINA", "COREIA DO SUL"],
     "Primeira parada na Ásia: essa bandeira é de qual país?", "Japão! A bola vermelha é o sol."),
    ("\U0001F428", "O COALA VIVE SOLTO NA NATUREZA EM QUAL PAÍS?", ["AUSTRÁLIA", "ÁFRICA DO SUL", "NOVA ZELÂNDIA"],
     "O coala vive solto na natureza em qual país?", "Na Austrália! E ele passa quase o dia todo dormindo."),
    ("\U0001F950", "A TORRE EIFFEL FICA EM QUAL CIDADE?", ["PARIS", "LONDRES", "ROMA"],
     "Bora pra Europa: a Torre Eiffel fica em qual cidade?", "Paris, na França!"),
    ("\U0001F30A", "QUAL É O MAIOR OCEANO DO MUNDO?", ["PACÍFICO", "ATLÂNTICO", "ÍNDICO"],
     "Qual é o maior oceano do mundo?", "O Pacífico! Ele é maior que todos os continentes juntos."),
    ("\U0001F1E6\U0001F1F7", "QUAL VIZINHO DO BRASIL TEM ESSA BANDEIRA?", ["ARGENTINA", "URUGUAI", "PARAGUAI"],
     "Aqui do lado: qual vizinho do Brasil tem essa bandeira?",
     "Argentina! O Uruguai também tem um sol, mas com listras azuis e brancas."),
    ("\U0001F3D6\uFE0F", "A CIDADE DE SALVADOR FICA EM QUAL ESTADO?", ["BAHIA", "PERNAMBUCO", "SERGIPE"],
     "Agora no Nordeste: a cidade de Salvador fica em qual estado?", "Bahia! Salvador foi a primeira capital do Brasil."),
    ("\U0001F42A", "O DESERTO DO SAARA FICA EM QUAL CONTINENTE?", ["ÁFRICA", "ÁSIA", "OCEANIA"],
     "O deserto do Saara fica em qual continente?", "Na África! É o maior deserto quente do mundo."),
    ("\U0001F5FD", "A ESTÁTUA DA LIBERDADE FICA EM QUAL CIDADE?", ["NOVA YORK", "WASHINGTON", "LOS ANGELES"],
     "A Estátua da Liberdade fica em qual cidade?", "Nova York! Ela foi um presente da França."),
    ("\U0001F97E", "QUAL PAÍS TEM FORMATO DE BOTA NO MAPA?", ["ITÁLIA", "ESPANHA", "GRÉCIA"],
     "Última do fácil: qual país tem formato de bota no mapa?", "A Itália! Fechou o nível fácil."),
    # ---------- NÍVEL 2: MÉDIO ----------
    ("\U0001F1E9\U0001F1EA", "ESSA BANDEIRA É DE QUAL PAÍS?", ["ALEMANHA", "BÉLGICA", "ESPANHA"],
     "Essa bandeira preta, vermelha e amarela é de qual país?",
     "Alemanha! A da Bélgica tem as mesmas cores, mas em pé.", {"aviso": "OLHA BEM AS LISTRAS!"}),
    ("\U0001F3DE\uFE0F", "QUAL É O MAIOR RIO QUE CORRE TODO DENTRO DO BRASIL?", ["SÃO FRANCISCO", "PARANÁ", "TOCANTINS"],
     "Qual é o maior rio que corre todinho dentro do Brasil?", "O São Francisco, o Velho Chico!"),
    ("\U0001F1F2\U0001F1FD", "QUAL É A CAPITAL DO MÉXICO?", ["CIDADE DO MÉXICO", "CANCÚN", "GUADALAJARA"],
     "Voando pro México: qual é a capital?", "Cidade do México! Cancún é a praia famosa."),
    ("\U0001F5FA\uFE0F", "QUANTOS ESTADOS O BRASIL TEM, SEM CONTAR O DISTRITO FEDERAL?", ["26", "27", "25"],
     "Quantos estados o Brasil tem, sem contar o Distrito Federal?",
     "Vinte e seis! Com o Distrito Federal são vinte e sete.", {"aviso": "TEM PEGADINHA!"}),
    ("\U0001F3D4\uFE0F", "QUAL É A MONTANHA MAIS ALTA DO MUNDO?", ["EVEREST", "K2", "ACONCÁGUA"],
     "Qual é a montanha mais alta do mundo?", "O Everest! Quase nove mil metros, na Ásia."),
    ("\U0001F1F5\U0001F1F9", "QUAL É A CAPITAL DE PORTUGAL?", ["LISBOA", "PORTO", "COIMBRA"],
     "E a capital de Portugal?", "Lisboa! O Porto é a segunda maior cidade."),
    ("\U0001F9ED", "QUAL DESSES PAÍSES NÃO FAZ FRONTEIRA COM O BRASIL?", ["CHILE", "BOLÍVIA", "PERU"],
     "Cuidado com essa: qual desses países não faz fronteira com o Brasil?",
     "O Chile! Ele e o Equador são os únicos da América do Sul sem fronteira com a gente.", {"aviso": "LEIA COM ATENÇÃO!"}),
    ("\U0001F3DC\uFE0F", "AS PIRÂMIDES DE GIZÉ FICAM EM QUAL PAÍS?", ["EGITO", "MARROCOS", "MÉXICO"],
     "As pirâmides de Gizé ficam em qual país?", "No Egito! Elas têm mais de quatro mil anos."),
    ("\U0001F3DD\uFE0F", "QUAL DESSAS CAPITAIS FICA NUMA ILHA?", ["FLORIANÓPOLIS", "RECIFE", "NATAL"],
     "Qual dessas capitais fica numa ilha?", "Florianópolis! Vitória e São Luís também ficam em ilhas."),
    ("\U0001F1E8\U0001F1ED", "ESSA BANDEIRA QUADRADA É DE QUAL PAÍS?", ["SUÍÇA", "DINAMARCA", "ÁUSTRIA"],
     "Fechando o médio: essa bandeira quadrada é de qual país?",
     "Suíça! Ela e a do Vaticano são as únicas quadradas.", {"dica": "CHOCOLATE E RELÓGIOS"}),
    # ---------- NÍVEL 3: DIFÍCIL (vale 2) ----------
    ("\U0001F1E6\U0001F1FA", "QUAL É A CAPITAL DA AUSTRÁLIA?", ["CAMBERRA", "SYDNEY", "MELBOURNE"],
     "Valendo dois pontos: qual é a capital da Austrália?",
     "Camberra! Sydney é a maior, mas não é a capital.", {"aviso": "TEM PEGADINHA!"}),
    ("\U0001F1F3\U0001F1EC", "ESSA BANDEIRA VERDE E BRANCA É DE QUAL PAÍS?", ["NIGÉRIA", "IRLANDA", "ITÁLIA"],
     "Essa bandeira verde e branca é de qual país?", "Nigéria! Na África. A da Irlanda tem laranja."),
    ("\u26EA", "QUAL É O MENOR PAÍS DO MUNDO?", ["VATICANO", "MÔNACO", "SAN MARINO"],
     "Qual é o menor país do mundo?", "O Vaticano! Ele fica dentro da cidade de Roma."),
    ("\U0001F4CF", "QUAL É O MENOR ESTADO DO BRASIL EM TAMANHO?", ["SERGIPE", "ALAGOAS", "RIO DE JANEIRO"],
     "Qual é o menor estado do Brasil em tamanho?", "Sergipe! Alagoas vem logo atrás."),
    ("\U0001F341", "QUAL É A CAPITAL DO CANADÁ?", ["OTTAWA", "TORONTO", "VANCOUVER"],
     "Agora no Canadá: qual é a capital?", "Ottawa! Toronto é a maior cidade."),
    ("\U0001F482", "QUAL RIO PASSA POR LONDRES?", ["TÂMISA", "SENA", "DANÚBIO"],
     "Qual rio passa por Londres?", "O Tâmisa! O Sena é o rio de Paris."),
    ("\u26F0\uFE0F", "QUAL É O PONTO MAIS ALTO DO BRASIL?", ["PICO DA NEBLINA", "PICO DA BANDEIRA", "MONTE RORAIMA"],
     "Qual é o ponto mais alto do Brasil?", "O Pico da Neblina, no Amazonas! Quase três mil metros."),
    ("\u2618\uFE0F", "QUAL PAÍS TEM O TREVO COMO SÍMBOLO?", ["IRLANDA", "ESCÓCIA", "HOLANDA"],
     "Qual país tem o trevo como símbolo?", "A Irlanda! O trevo verde aparece em tudo por lá."),
    ("\U0001F91D", "QUANTOS PAÍSES FAZEM FRONTEIRA COM O BRASIL?", ["10", "8", "12"],
     "Quantos países fazem fronteira com o Brasil?",
     "Dez! Contando a França, por causa da Guiana Francesa.", {"suspense": True}),
    ("\U0001F1F9\U0001F1F7", "QUAL É A CAPITAL DA TURQUIA?", ["ANCARA", "ISTAMBUL", "ESMIRNA"],
     "Última do difícil: qual é a capital da Turquia?", "Ancara! Istambul é a mais famosa, mas não é a capital."),
    # ---------- NÍVEL 4: IMPOSSÍVEL (vale 2) ----------
    ("\U0001F1F3\U0001F1F5", "A ÚNICA BANDEIRA DE PAÍS QUE NÃO É RETANGULAR É DE QUAL?", ["NEPAL", "BUTÃO", "LAOS"],
     "Nível impossível! A única bandeira de país que não é retangular é de qual?",
     "Nepal! Os dois triângulos lembram as montanhas do Himalaia."),
    ("\U0001F95D", "QUAL É A CAPITAL DA NOVA ZELÂNDIA?", ["WELLINGTON", "AUCKLAND", "CHRISTCHURCH"],
     "Qual é a capital da Nova Zelândia?", "Wellington! Auckland é a maior cidade."),
    ("\U0001F6F6", "QUAL LAGO FICA NA FRONTEIRA ENTRE PERU E BOLÍVIA?", ["TITICACA", "VITÓRIA", "BAIKAL"],
     "Qual lago fica na fronteira entre o Peru e a Bolívia?",
     "O Titicaca! Lá no alto da Cordilheira dos Andes.", {"dica": "FICA NOS ANDES, BEM NO ALTO"}),
    ("\U0001F1F2\U0001F1E6", "QUAL É A CAPITAL DO MARROCOS?", ["RABAT", "CASABLANCA", "MARRAKECH"],
     "Qual é a capital do Marrocos?", "Rabat! Casablanca é a maior cidade.", {"aviso": "ESSA ENGANA!"}),
    ("\U0001F333", "QUAL ESTADO BRASILEIRO FAZ FRONTEIRA COM MAIS PAÍSES?", ["AMAZONAS", "ACRE", "RORAIMA"],
     "Qual estado brasileiro faz fronteira com mais países?",
     "O Amazonas! Com Peru, Colômbia e Venezuela.", {"suspense": True}),
    ("\U0001F465", "QUAL É O PAÍS COM MAIS GENTE NO MUNDO HOJE?", ["ÍNDIA", "CHINA", "ESTADOS UNIDOS"],
     "Qual é o país com mais gente no mundo hoje?",
     "A Índia! Ela passou a China em dois mil e vinte e três.", {"aviso": "MUDOU HÁ POUCO!"}),
    ("\U0001F6A2", "QUAL DESSES PAÍSES NÃO TEM MAR?", ["PARAGUAI", "URUGUAI", "EQUADOR"],
     "Qual desses países não tem mar?", "O Paraguai! Na América do Sul, só ele e a Bolívia não têm litoral."),
    ("\u2693", "O ESTREITO DE GIBRALTAR SEPARA A EUROPA DE QUAL CONTINENTE?", ["ÁFRICA", "ÁSIA", "AMÉRICA"],
     "O Estreito de Gibraltar separa a Europa de qual continente?",
     "Da África! São só uns catorze quilômetros de mar.", {"dica": "FICA BEM AO SUL DA ESPANHA"}),
    ("\U0001F1E7\U0001F1F4", "A BOLÍVIA TEM DUAS CAPITAIS: LA PAZ E QUAL OUTRA?", ["SUCRE", "SANTA CRUZ", "COCHABAMBA"],
     "A Bolívia tem duas capitais: La Paz e qual outra?",
     "Sucre! La Paz tem o governo e Sucre é a capital da Constituição.", {"suspense": True}),
    ("\U0001F305", "O PONTO MAIS A LESTE DAS AMÉRICAS, NO CONTINENTE, FICA EM QUAL ESTADO?",
     ["PARAÍBA", "RIO GRANDE DO NORTE", "PERNAMBUCO"],
     "O ponto mais a leste das Américas, no continente, fica em qual estado?",
     "Na Paraíba! A Ponta do Seixas, em João Pessoa, onde o sol nasce primeiro.", {"suspense": True}),
]

REACAO = ["Começou bem?", "", "", "", "", "Caiu?", "", "", "", "",
          "", "", "", "Caiu nessa?", "", "", "", "", "", "",
          "Essa engana muita gente!", "", "", "", "", "", "", "", "Se acertou, é fera!", "",
          "", "", "", "", "", "Muita gente erra!", "", "", "", ""]

# posição da certa (0=A,1=B,2=C), equilibrada e sem padrão
POS = [1, 0, 2, 0, 1, 2, 0, 2, 1, 1, 2, 0, 1, 2, 0, 1, 2, 0, 2, 1,
       1, 2, 0, 1, 0, 2, 1, 0, 2, 1, 0, 2, 1, 2, 0, 1, 0, 2, 1, 2]


def main():
    os.makedirs(os.path.join(HERE, "assets", "emoji"), exist_ok=True)
    assert len(P) == 40 and len(REACAO) == 40 and len(POS) == 40
    for em in ("\U0001F30D", "\u2708\uFE0F", "\U0001F5FA\uFE0F", "\U0001F9F3", "\U0001F6EB", "\U0001F3C1"):
        f = os.path.join(HERE, "assets", "emoji", nome(em) + ".png")       # intro, avião e níveis
        if not os.path.exists(f):
            desenhar_emoji(em, f)
    itens = []
    for i, linha in enumerate(P, 1):
        em, perg, ops, fq, fr = linha[:5]
        ex = linha[5] if len(linha) > 5 else {}
        certa, erradas = ops[0], ops[1:]
        k = POS[i - 1]
        opcoes = erradas[:k] + [certa] + erradas[k:]
        f = os.path.join(HERE, "assets", "emoji", nome(em) + ".png")
        if not os.path.exists(f):
            desenhar_emoji(em, f)
        parte = (i - 1) // 10 + 1
        r = {"n": i, "parte": parte, "parte_nome": NIVEIS[parte], "vale": VALE[parte], "emoji": nome(em),
             "bandeira": all(0x1F1E6 <= ord(c) <= 0x1F1FF for c in em), "pergunta": perg,
             "opcoes": opcoes, "certo": k, "fala_q": fq, "fala_r": (fr + " " + REACAO[i - 1]).strip(),
             "count": 7.0 if i > 3 else 5.0}
        r.update({kk: v for kk, v in ex.items() if kk in ("aviso", "suspense", "dica")})
        if i == len(P):
            r["final"] = True
            r["count"] = 9.0
        itens.append(r)
    json.dump(itens, open(os.path.join(HERE, "itens.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    from collections import Counter
    print(len(itens), "perguntas; posição da certa:", Counter(r["certo"] for r in itens))
    perg = [r["pergunta"] for r in itens if not r["bandeira"]]
    assert len(perg) == len(set(perg)), "pergunta repetida"


if __name__ == "__main__":
    main()
