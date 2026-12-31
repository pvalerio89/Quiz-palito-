"""Gera itens.json do vídeo 73 "A ESCADA DO GÊNIO" (estilo SHOW NO PALCO com ESCADA de 40 degraus).

Análise de 27/12 (Patrick aprovou): NÍVEIS que sobem (fácil -> médio -> difícil -> impossível, 10 degraus cada) e
VIRADA no meio: do nível 3 em diante o tempo cai para 5 SEGUNDOS ("a escada balança"). Formato diferente do 72
(aeroporto, 3 alternativas, vale o dobro): aqui são 4 alternativas A/B/C/D em grade 2x2, palco com holofotes e a
escada subindo ao lado. Mistura de geografia/Brasil/bandeiras (o que mais segura) com ciência, corpo e animais.
Dificuldade média (Patrick 2026-12-15): erradas plausíveis. Fatos conferidos, sem inventar; nada repetido do 72.
Uso: py -3 itens.py   (desenha os emojis que faltam com a fonte Noto Color Emoji, licença OFL)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "68-verdade-ou-mentira"))
from itens import desenhar_emoji, nome   # mesmo desenho de emoji do vídeo 68

NIVEIS = {1: "FÁCIL", 2: "MÉDIO", 3: "DIFÍCIL", 4: "IMPOSSÍVEL"}

# (emoji, pergunta na tela, [CERTA, errada, errada, errada], fala da pergunta, fala da resposta, extras)
P = [
    # ---------- NÍVEL 1: FÁCIL ----------
    ("\U0001F41D", "QUAL ANIMAL FAZ O MEL?", ["ABELHA", "VESPA", "FORMIGA", "BORBOLETA"],
     "Primeiro degrau: qual animal faz o mel?", "A abelha! Subiu o primeiro degrau."),
    ("\U0001F308", "QUANTAS CORES TEM O ARCO-ÍRIS?", ["7", "5", "6", "8"],
     "Quantas cores tem o arco-íris?", "Sete! Do vermelho até o violeta."),
    ("\U0001F1E7\U0001F1F7", "QUAL É A COR DO LOSANGO DA BANDEIRA DO BRASIL?", ["AMARELO", "VERDE", "AZUL", "BRANCO"],
     "Qual é a cor do losango da bandeira do Brasil?", "Amarelo! O fundo é verde e o círculo é azul."),
    ("\U0001F992", "QUAL É O ANIMAL MAIS ALTO DO MUNDO?", ["GIRAFA", "ELEFANTE", "AVESTRUZ", "CAMELO"],
     "Qual é o animal mais alto do mundo?", "A girafa! Ela pode passar de cinco metros."),
    ("\U0001FA90", "QUAL É O MAIOR PLANETA DO SISTEMA SOLAR?", ["JÚPITER", "SATURNO", "TERRA", "NETUNO"],
     "Subindo pro espaço: qual é o maior planeta do Sistema Solar?", "Júpiter! Cabem mais de mil Terras dentro dele."),
    ("\u26F0\uFE0F", "EM QUAL CIDADE FICA O CRISTO REDENTOR?", ["RIO DE JANEIRO", "SÃO PAULO", "SALVADOR", "BELO HORIZONTE"],
     "Em qual cidade fica o Cristo Redentor?", "No Rio de Janeiro, lá no alto do Corcovado!"),
    ("\U0001F577\uFE0F", "QUANTAS PERNAS TEM UMA ARANHA?", ["8", "6", "10", "4"],
     "Quantas pernas tem uma aranha?", "Oito! Quem tem seis é inseto, e aranha não é inseto."),
    ("\U0001F30E", "QUAL É O MAIOR PAÍS DA AMÉRICA DO SUL?", ["BRASIL", "ARGENTINA", "PERU", "COLÔMBIA"],
     "Qual é o maior país da América do Sul?", "O Brasil! Ele ocupa quase metade do continente."),
    ("\U0001F1EE\U0001F1F9", "ESSA BANDEIRA É DE QUAL PAÍS?", ["ITÁLIA", "IRLANDA", "MÉXICO", "FRANÇA"],
     "Olha bem as cores: essa bandeira é de qual país?",
     "Itália! A do México tem as mesmas cores, mas com uma águia no meio."),
    ("\u2600\uFE0F", "QUAL É A ESTRELA MAIS PERTO DA TERRA?", ["SOL", "LUA", "MARTE", "ESTRELA POLAR"],
     "Último degrau do fácil: qual é a estrela mais perto da Terra?",
     "O Sol! Ele é uma estrela, sim. Fechou o nível fácil.", {"aviso": "TEM PEGADINHA!"}),
    # ---------- NÍVEL 2: MÉDIO ----------
    ("\U0001F1EA\U0001F1F8", "QUAL É A CAPITAL DA ESPANHA?", ["MADRI", "BARCELONA", "SEVILHA", "VALÊNCIA"],
     "Começando o médio: qual é a capital da Espanha?", "Madri! Barcelona é a mais famosa no futebol."),
    ("\U0001F9B4", "QUANTOS OSSOS TEM O CORPO DE UM ADULTO?", ["206", "186", "226", "300"],
     "Quantos ossos tem o corpo de um adulto?", "Duzentos e seis! O bebê nasce com mais, e alguns se juntam."),
    ("\U0001F40B", "QUAL É O MAIOR ANIMAL DO MUNDO?", ["BALEIA-AZUL", "ELEFANTE", "TUBARÃO-BALEIA", "LULA-GIGANTE"],
     "Qual é o maior animal do mundo?", "A baleia-azul! Ela pode chegar a uns trinta metros."),
    ("\U0001F451", "EM QUE ANO O BRASIL FICOU INDEPENDENTE?", ["1822", "1500", "1889", "1808"],
     "Em que ano o Brasil ficou independente?", "Mil oitocentos e vinte e dois, com Dom Pedro primeiro!"),
    ("\U0001F375", "A ÁGUA FERVE A QUANTOS GRAUS, NO NÍVEL DO MAR?", ["100 °C", "90 °C", "120 °C", "80 °C"],
     "A água ferve a quantos graus, no nível do mar?", "Cem graus Celsius! E congela no zero."),
    ("\U0001F3D9\uFE0F", "QUAL É O ESTADO COM MAIS GENTE NO BRASIL?", ["SÃO PAULO", "MINAS GERAIS", "RIO DE JANEIRO", "BAHIA"],
     "Qual é o estado com mais gente no Brasil?", "São Paulo! São mais de quarenta e quatro milhões de pessoas."),
    ("\U0001F43C", "O PANDA-GIGANTE VIVE SOLTO EM QUAL PAÍS?", ["CHINA", "JAPÃO", "ÍNDIA", "TAILÂNDIA"],
     "O panda-gigante vive solto na natureza em qual país?", "Na China! E come bambu quase o dia inteiro."),
    ("\U0001F3A8", "QUEM PINTOU A MONA LISA?", ["LEONARDO DA VINCI", "MICHELANGELO", "PICASSO", "VAN GOGH"],
     "Quem pintou a Mona Lisa?", "Leonardo da Vinci! Ela fica no Museu do Louvre, em Paris."),
    ("\U0001F3DD\uFE0F", "FERNANDO DE NORONHA FAZ PARTE DE QUAL ESTADO?", ["PERNAMBUCO", "RIO GRANDE DO NORTE", "PARAÍBA", "BAHIA"],
     "Fernando de Noronha faz parte de qual estado?",
     "Pernambuco! Mesmo ficando mais perto do Rio Grande do Norte.", {"aviso": "TEM PEGADINHA!"}),
    ("\U0001F1EC\U0001F1F7", "ESSA BANDEIRA É DE QUAL PAÍS?", ["GRÉCIA", "FINLÂNDIA", "ISRAEL", "URUGUAI"],
     "Último degrau do médio: essa bandeira azul e branca é de qual país?",
     "Grécia! São nove listras azuis e brancas.", {"dica": "O BERÇO DAS OLIMPÍADAS"}),
    # ---------- NÍVEL 3: DIFÍCIL (virada: só 5 segundos) ----------
    ("\U0001F1F0\U0001F1F7", "QUAL É A CAPITAL DA COREIA DO SUL?", ["SEUL", "TÓQUIO", "PEQUIM", "BUSAN"],
     "Agora é rápido: qual é a capital da Coreia do Sul?", "Seul! Busan é a segunda maior cidade."),
    ("\U0001FAC1", "QUAL É O MAIOR ÓRGÃO DO CORPO HUMANO?", ["PELE", "FÍGADO", "PULMÃO", "INTESTINO"],
     "Qual é o maior órgão do corpo humano?", "A pele! Ela é um órgão, e é o maior de todos.", {"aviso": "TEM PEGADINHA!"}),
    ("\U0001F419", "QUANTOS CORAÇÕES TEM UM POLVO?", ["3", "1", "2", "8"],
     "Quantos corações tem um polvo?", "Três! E o sangue dele é azul."),
    ("\U0001F3DB\uFE0F", "QUAL É A CAPITAL DO TOCANTINS?", ["PALMAS", "ARAGUAÍNA", "GOIÂNIA", "IMPERATRIZ"],
     "Qual é a capital do Tocantins?", "Palmas! É a capital mais nova do Brasil, de mil novecentos e oitenta e nove."),
    ("\U0001F9B5", "QUAL É O OSSO MAIS COMPRIDO DO CORPO HUMANO?", ["FÊMUR", "TÍBIA", "ÚMERO", "RÁDIO"],
     "Qual é o osso mais comprido do corpo humano?", "O fêmur, o osso da coxa!"),
    ("\U0001F1F3\U0001F1F4", "QUAL É A CAPITAL DA NORUEGA?", ["OSLO", "ESTOCOLMO", "COPENHAGUE", "HELSINQUE"],
     "Qual é a capital da Noruega?", "Oslo! Estocolmo é a capital da Suécia."),
    ("\U0001F985", "QUAL É O ANIMAL MAIS RÁPIDO DO MUNDO?", ["FALCÃO-PEREGRINO", "GUEPARDO", "ÁGUIA", "LEÃO"],
     "Qual é o animal mais rápido do mundo?",
     "O falcão-peregrino! No mergulho, passa de trezentos quilômetros por hora. O guepardo é o mais rápido em terra.",
     {"aviso": "ESSA ENGANA!"}),
    ("\U0001F5FA\uFE0F", "QUAL É O MAIOR ESTADO DO BRASIL EM TAMANHO?", ["AMAZONAS", "PARÁ", "MATO GROSSO", "MINAS GERAIS"],
     "Qual é o maior estado do Brasil em tamanho?", "O Amazonas! O Pará vem em segundo lugar."),
    ("\U0001F30D", "QUAL CONTINENTE TEM MAIS PAÍSES?", ["ÁFRICA", "EUROPA", "ÁSIA", "AMÉRICA"],
     "Qual continente tem mais países?", "A África! São cinquenta e quatro países.", {"suspense": True}),
    ("\U0001F54C", "EM QUAL PAÍS FICA O TAJ MAHAL?", ["ÍNDIA", "PAQUISTÃO", "IRÃ", "TURQUIA"],
     "Último degrau do difícil: em qual país fica o Taj Mahal?", "Na Índia! Ele é todo de mármore branco."),
    # ---------- NÍVEL 4: IMPOSSÍVEL (continua com 5 segundos) ----------
    ("\U0001F947", "QUAL É O SÍMBOLO QUÍMICO DO OURO?", ["AU", "OU", "AG", "GO"],
     "Nível impossível! Qual é o símbolo químico do ouro?", "Au, do latim aurum! Ag é o da prata."),
    ("\U0001F1E8\U0001F1ED", "QUAL É A CAPITAL DA SUÍÇA?", ["BERNA", "ZURIQUE", "GENEBRA", "BASILEIA"],
     "Qual é a capital da Suíça?", "Berna! Zurique e Genebra são mais famosas, mas não são a capital.", {"aviso": "ESSA ENGANA!"}),
    ("\U0001F427", "QUAL DESSES ANIMAIS NÃO É MAMÍFERO?", ["PINGUIM", "MORCEGO", "GOLFINHO", "ORNITORRINCO"],
     "Qual desses animais não é mamífero?",
     "O pinguim! Ele é uma ave. Até o ornitorrinco, que bota ovo, é mamífero.", {"aviso": "LEIA COM ATENÇÃO!"}),
    ("\U0001F31F", "EM QUAL PLANETA O DIA DURA MAIS QUE O ANO?", ["VÊNUS", "MERCÚRIO", "MARTE", "URANO"],
     "Em qual planeta o dia dura mais que o ano?", "Vênus! Ele gira tão devagar que o dia demora mais que a volta no Sol."),
    ("\U0001F309", "QUAL DESSES PAÍSES FICA NA EUROPA E NA ÁSIA?", ["TURQUIA", "EGITO", "IRÃ", "GRÉCIA"],
     "Qual desses países fica na Europa e na Ásia ao mesmo tempo?",
     "A Turquia! A cidade de Istambul tem um lado na Europa e outro na Ásia.", {"dica": "UMA CIDADE DE LÁ TEM DOIS LADOS"}),
    ("\U0001F9B7", "QUANTOS DENTES TEM UM ADULTO, CONTANDO OS SISOS?", ["32", "28", "30", "36"],
     "Quantos dentes tem um adulto, contando os sisos?", "Trinta e dois! Sem os sisos, são vinte e oito.", {"suspense": True}),
    ("\U0001F3D4\uFE0F", "QUAL É A MONTANHA MAIS ALTA DAS AMÉRICAS?", ["ACONCÁGUA", "DENALI", "PICO DA NEBLINA", "CHIMBORAZO"],
     "Qual é a montanha mais alta das Américas?", "O Aconcágua, na Argentina! Quase sete mil metros."),
    ("\U0001F321\uFE0F", "QUAL METAL É LÍQUIDO NA TEMPERATURA AMBIENTE?", ["MERCÚRIO", "CHUMBO", "ALUMÍNIO", "ESTANHO"],
     "Qual metal é líquido na temperatura ambiente?", "O mercúrio! Ele era usado nos termômetros antigos."),
    ("\U0001F570\uFE0F", "QUAL PAÍS TEM MAIS FUSOS HORÁRIOS?", ["FRANÇA", "RÚSSIA", "ESTADOS UNIDOS", "CHINA"],
     "Qual país tem mais fusos horários?",
     "A França! Contando as ilhas e territórios dela pelo mundo, são doze. A Rússia tem onze.",
     {"aviso": "ESSA É CASCA-GROSSA!", "suspense": True}),
    ("\U0001F9ED", "A LINHA DO EQUADOR PASSA POR QUANTOS ESTADOS DO BRASIL?", ["4", "2", "3", "5"],
     "Degrau quarenta, o último: a linha do Equador passa por quantos estados do Brasil?",
     "Quatro: Amazonas, Roraima, Pará e Amapá! Chegou no topo da escada?", {"suspense": True}),
]

REACAO = ["", "Começou bem?", "", "", "", "", "Caiu?", "", "", "",
          "", "", "", "", "", "", "", "", "Caiu nessa?", "",
          "", "Essa engana muita gente!", "", "", "", "", "", "", "", "",
          "", "", "Muita gente erra!", "", "", "", "", "", "Se acertou, é gênio!", ""]

# posição da certa (0=A..3=D), 10 de cada, sem padrão
POS = [1, 3, 0, 2, 0, 3, 1, 2, 3, 0, 2, 0, 1, 3, 2, 1, 0, 3, 1, 2,
       3, 1, 2, 0, 1, 3, 0, 2, 0, 3, 2, 1, 3, 0, 1, 2, 3, 0, 2, 1]


def main():
    os.makedirs(os.path.join(HERE, "assets", "emoji"), exist_ok=True)
    assert len(P) == 40 and len(REACAO) == 40 and len(POS) == 40
    from collections import Counter
    assert set(Counter(POS).values()) == {10}
    for em in ("\U0001FA9C", "\U0001F9E0", "\U0001F3C6", "\U0001F3A4", "\u2B50", "\u23F1\uFE0F"):
        f = os.path.join(HERE, "assets", "emoji", nome(em) + ".png")       # intro, escada e níveis
        if not os.path.exists(f):
            desenhar_emoji(em, f)
    itens = []
    for i, linha in enumerate(P, 1):
        em, perg, ops, fq, fr = linha[:5]
        ex = linha[5] if len(linha) > 5 else {}
        assert len(ops) == 4 and len(set(ops)) == 4, perg
        certa, erradas = ops[0], ops[1:]
        k = POS[i - 1]
        opcoes = erradas[:k] + [certa] + erradas[k:]
        f = os.path.join(HERE, "assets", "emoji", nome(em) + ".png")
        if not os.path.exists(f):
            desenhar_emoji(em, f)
        parte = (i - 1) // 10 + 1
        r = {"n": i, "parte": parte, "parte_nome": NIVEIS[parte], "emoji": nome(em),
             "bandeira": all(0x1F1E6 <= ord(c) <= 0x1F1FF for c in em), "pergunta": perg,
             "opcoes": opcoes, "certo": k, "fala_q": fq, "fala_r": (fr + " " + REACAO[i - 1]).strip(),
             "count": 5.0 if i <= 3 or parte >= 3 else 7.0}
        r.update({kk: v for kk, v in ex.items() if kk in ("aviso", "suspense", "dica")})
        if i == len(P):
            r["final"] = True
            r["count"] = 8.0
        itens.append(r)
    json.dump(itens, open(os.path.join(HERE, "itens.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(itens), "perguntas; posição da certa:", Counter(r["certo"] for r in itens))
    perg = [r["pergunta"] for r in itens if not r["bandeira"]]
    assert len(perg) == len(set(perg)), "pergunta repetida"


if __name__ == "__main__":
    main()
