"""Gera itens.json do vídeo 70 "QUIZ DE ANO NOVO" (estilo CONTAGEM PARA A MEIA-NOITE).

40 perguntas em 4 partes de 10 (Tradições, Calendário e tempo, Fogos e festa, O mundo na virada), 3 alternativas
em cartões dourados lado a lado. Tema do momento (publica antes da virada 2026 -> 2027). Dificuldade média
(Patrick 2026-12-15): alternativas erradas plausíveis. Fatos conferidos, sem inventar.
Uso: py -3 itens.py   (desenha os emojis que faltam com a fonte Noto Color Emoji, licença OFL)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "68-verdade-ou-mentira"))
from itens import desenhar_emoji, nome   # mesmo desenho de emoji do vídeo 68

PARTES = {1: "TRADIÇÕES", 2: "CALENDÁRIO", 3: "FOGOS E FESTA", 4: "MUNDO NA VIRADA"}

# (emoji, pergunta na tela, [CERTA, errada, errada], fala da pergunta, fala da resposta, extras)
P = [
    # ---------- TRADIÇÕES ----------
    ("\U0001F457", "QUAL COR DE ROUPA É A MAIS TRADICIONAL NO RÉVEILLON DO BRASIL?", ["BRANCA", "PRETA", "ROXA"],
     "Pra começar: qual é a cor de roupa mais tradicional no Réveillon do Brasil?", "Branca! A cor da paz pro ano novo."),
    ("\U0001F347", "NA ESPANHA, QUANTAS UVAS SE COME NA VIRADA?", ["12", "7", "20"],
     "Na Espanha, quantas uvas as pessoas comem na virada?", "Doze! Uma uva em cada badalada do relógio."),
    ("\U0001F30A", "QUANTAS ONDAS MUITA GENTE PULA NA PRAIA NA VIRADA?", ["7", "3", "10"],
     "No Brasil, quantas ondas muita gente pula na praia na virada?", "Sete ondas! Uma pra cada pedido."),
    ("\U0001F386", "EM QUAL CIDADE FICA A PRAIA DE COPACABANA, DA FESTA MAIS FAMOSA DO BRASIL?",
     ["RIO DE JANEIRO", "SALVADOR", "FORTALEZA"],
     "A festa de Réveillon mais famosa do Brasil é na praia de Copacabana. Em qual cidade ela fica?",
     "No Rio de Janeiro! Os fogos de Copacabana passam até na TV de fora."),
    ("\U0001F5FD", "EM NOVA YORK, O QUE DESCE NUM MASTRO NA CONTAGEM REGRESSIVA?", ["UMA BOLA BRILHANTE", "UM SINO", "UMA ESTRELA"],
     "Em Nova York, o que desce num mastro durante a contagem regressiva?",
     "Uma bola brilhante! Ela desce na praça Times Square nos últimos segundos."),
    ("\U0001F3C3", "QUAL CORRIDA FAMOSA ACONTECE EM SÃO PAULO NO DIA 31 DE DEZEMBRO?",
     ["SÃO SILVESTRE", "VOLTA DA PAMPULHA", "CORRIDA DO SOL"],
     "Qual corrida famosa acontece em São Paulo todo dia trinta e um de dezembro?",
     "A São Silvestre! Ela corre pelas ruas de São Paulo há mais de cem anos.", {"aviso": "TEM PEGADINHA!"}),
    ("\U0001F45B", "QUAL FRUTA TEM SEMENTES QUE MUITA GENTE GUARDA NA CARTEIRA PRA TER DINHEIRO?",
     ["ROMÃ", "MELANCIA", "UVA"],
     "Qual fruta tem sementes que muita gente guarda na carteira pra ter dinheiro no ano novo?",
     "A romã! Guardar as sementinhas é simpatia pra ter dinheiro."),
    ("\U0001F3F4\U000E0067\U000E0062\U000E0073\U000E0063\U000E0074\U000E007F", "A FESTA DE ANO NOVO DA ESCÓCIA TEM UM NOME PRÓPRIO. QUAL?",
     ["HOGMANAY", "HALLOWEEN", "OKTOBERFEST"],
     "Na Escócia, a festa de Ano Novo tem um nome só dela. Qual é?",
     "Hogmanay! Halloween e Oktoberfest são outras festas."),
    ("\U0001F514", "NO JAPÃO, QUANTAS VEZES OS TEMPLOS TOCAM O SINO NA VIRADA?", ["108", "12", "365"],
     "No Japão, quantas vezes os templos tocam o sino na virada do ano?",
     "Cento e oito vezes! É uma tradição bem antiga dos templos budistas.", {"suspense": True, "aviso": "ESSA É DIFÍCIL!"}),
    ("\U0001F410", "O ANO NOVO CHINÊS DE 2027 VAI SER O ANO DE QUAL ANIMAL?", ["CABRA", "DRAGÃO", "CAVALO"],
     "Última das tradições: o Ano Novo Chinês de dois mil e vinte e sete vai ser o ano de qual animal?",
     "Da cabra! Dois mil e vinte e seis foi o ano do cavalo.", {"suspense": True}),
    # ---------- CALENDÁRIO ----------
    ("\U0001F4C5", "QUANTOS MESES DO ANO TÊM 31 DIAS?", ["7", "6", "5"],
     "Quantos meses do ano têm trinta e um dias?", "Sete! Janeiro, março, maio, julho, agosto, outubro e dezembro."),
    ("\U0001F4C6", "QUANTOS DIAS VAI TER O ANO DE 2027?", ["365", "366", "364"],
     "Quantos dias vai ter o ano de dois mil e vinte e sete?", "Trezentos e sessenta e cinco! Dois mil e vinte e sete não é bissexto."),
    ("\U0001F438", "QUAL É O PRÓXIMO ANO BISSEXTO?", ["2028", "2027", "2030"],
     "E qual é o próximo ano bissexto, aquele com vinte e nove de fevereiro?", "Dois mil e vinte e oito! Vem a cada quatro anos."),
    ("\U0001F5D3\uFE0F", "QUANTAS SEMANAS TEM UM ANO, MAIS OU MENOS?", ["52", "48", "60"],
     "Quantas semanas tem um ano, mais ou menos?", "Cinquenta e duas! E sobra mais um dia."),
    ("\u23F0", "QUANTAS HORAS TEM UM ANO DE 365 DIAS?", ["8.760", "6.500", "10.000"],
     "Faz a conta rápido: quantas horas tem um ano de trezentos e sessenta e cinco dias?",
     "Oito mil, setecentos e sessenta horas!", {"dica": "24 HORAS x 365 DIAS"}),
    ("\U0001F3DB\uFE0F", "DEZEMBRO VEM DA PALAVRA LATINA \"DECEM\". O QUE ELA QUER DIZER?", ["DEZ", "DOZE", "FRIO"],
     "Dezembro vem da palavra latina décem. O que ela quer dizer?",
     "Dez! No calendário romano antigo, dezembro era o décimo mês.", {"aviso": "TEM PEGADINHA!"}),
    ("\U0001F30D", "UM ANO É O TEMPO QUE A TERRA LEVA PARA...", ["DAR UMA VOLTA NO SOL", "GIRAR UMA VEZ", "A LUA DAR UMA VOLTA"],
     "Um ano é o tempo que a Terra leva para fazer o quê?",
     "Dar uma volta inteira no Sol! Girar uma vez em si mesma é um dia."),
    ("\u26EA", "O CALENDÁRIO QUE A GENTE USA TEM NOME DE UM PAPA. QUAL É?", ["GREGORIANO", "JULIANO", "ROMANO"],
     "O calendário que a gente usa tem o nome de um papa. Qual é?",
     "Gregoriano! Do papa Gregório. O juliano era o de Júlio César."),
    ("\U0001F4CC", "1º DE JANEIRO DE 2027 VAI CAIR EM QUE DIA DA SEMANA?", ["SEXTA-FEIRA", "QUINTA-FEIRA", "SÁBADO"],
     "Primeiro de janeiro de dois mil e vinte e sete vai cair em que dia da semana?",
     "Sexta-feira! Em dois mil e vinte e seis caiu numa quinta.", {"dica": "2026 COMEÇOU NUMA QUINTA"}),
    ("\u231B", "QUANTOS MINUTOS TEM UM DIA?", ["1.440", "1.000", "2.400"],
     "Última do calendário: quantos minutos tem um dia?",
     "Mil, quatrocentos e quarenta! Vinte e quatro vezes sessenta.", {"suspense": True}),
    # ---------- FOGOS E FESTA ----------
    ("\u26A1", "NOS FOGOS, O QUE CHEGA PRIMEIRO ATÉ VOCÊ?", ["A LUZ", "O BARULHO", "OS DOIS JUNTOS"],
     "Nos fogos de artifício, o que chega primeiro até você?",
     "A luz! O som anda bem mais devagar que a luz."),
    ("\U0001F9E8", "QUAL PAÍS INVENTOU OS FOGOS DE ARTIFÍCIO?", ["CHINA", "ITÁLIA", "EGITO"],
     "Qual país inventou os fogos de artifício?", "A China! Foi lá que inventaram a pólvora."),
    ("\U0001F535", "QUAL COR DE FOGO DE ARTIFÍCIO É A MAIS DIFÍCIL DE FAZER?", ["AZUL", "VERMELHO", "AMARELO"],
     "Qual cor de fogo de artifício é a mais difícil de fazer?",
     "O azul! A química do azul se apaga se esquentar demais.", {"aviso": "ESSA ENGANA!"}),
    ("\U0001F9C2", "O SAL DE COZINHA TEM SÓDIO. QUE COR ELE DÁ NO FOGO?", ["AMARELO", "VERDE", "ROXO"],
     "O sal de cozinha tem sódio. Que cor o sódio dá no fogo?", "Amarelo! É por isso que tem fogos dourados."),
    ("\U0001F37E", "AS BOLHINHAS DO ESPUMANTE SÃO DE QUAL GÁS?", ["GÁS CARBÔNICO", "OXIGÊNIO", "HÉLIO"],
     "As bolhinhas do espumante da virada são de qual gás?", "Gás carbônico! O mesmo do refrigerante."),
    ("\U0001F942", "A CHAMPANHE TEM O NOME DE UMA REGIÃO DE QUAL PAÍS?", ["FRANÇA", "ITÁLIA", "PORTUGAL"],
     "A champanhe tem o nome de uma região de qual país?", "Da França! Champanhe é uma região francesa."),
    ("\U0001F415", "POR QUE MUITOS CACHORROS TÊM MEDO DOS FOGOS?", ["ESCUTAM MUITO MAIS QUE NÓS", "NÃO GOSTAM DE LUZ", "SENTEM FRIO"],
     "Por que muitos cachorros têm medo dos fogos?",
     "Porque eles escutam muito mais que a gente! Pra eles o estouro é bem mais alto."),
    ("\U0001F50A", "O SOM ANDA MAIS OU MENOS QUANTOS METROS POR SEGUNDO NO AR?", ["340", "34", "3.400"],
     "O som anda mais ou menos quantos metros por segundo no ar?",
     "Trezentos e quarenta! Rápido, mas a luz é muito, muito mais.", {"aviso": "ESSA É DIFÍCIL!"}),
    ("\U0001F963", "NA CEIA, MUITA GENTE COME LENTILHA PRA ATRAIR O QUÊ?", ["DINHEIRO", "AMOR", "CHUVA"],
     "Na ceia da virada, muita gente come lentilha pra atrair o quê?",
     "Dinheiro! Os grãozinhos lembram moedas."),
    ("\U0001F465", "MAIS OU MENOS QUANTAS PESSOAS VÃO À VIRADA EM COPACABANA?", ["2 MILHÕES", "200 MIL", "20 MILHÕES"],
     "Última da festa: mais ou menos quantas pessoas vão à virada na praia de Copacabana?",
     "Uns dois milhões de pessoas! É uma das maiores festas do mundo.", {"suspense": True}),
    # ---------- O MUNDO NA VIRADA ----------
    ("\U0001F3DD\uFE0F", "QUAL PAÍS ESTÁ ENTRE OS PRIMEIROS A CHEGAR NO ANO NOVO?", ["KIRIBATI", "PORTUGAL", "MÉXICO"],
     "Qual país está entre os primeiros do mundo a chegar no ano novo?",
     "Kiribati! Umas ilhas no meio do oceano Pacífico."),
    ("\U0001F1F5\U0001F1F9", "QUANDO DÁ MEIA-NOITE EM BRASÍLIA, QUE HORAS SÃO EM PORTUGAL?", ["3 DA MANHÃ", "9 DA NOITE", "MEIA-NOITE"],
     "Quando dá meia-noite em Brasília, que horas são em Portugal?",
     "Três da manhã! Lá o ano novo chega três horas antes."),
    ("\U0001F998", "EM QUAL PAÍS FICA SYDNEY, UMA DAS PRIMEIRAS CIDADES GRANDES A SOLTAR OS FOGOS?",
     ["AUSTRÁLIA", "CANADÁ", "INGLATERRA"],
     "Em qual país fica Sydney, uma das primeiras cidades grandes a soltar os fogos?",
     "Na Austrália! Os fogos na ponte de Sydney são famosos."),
    ("\U0001F37D\uFE0F", "NA DINAMARCA, O QUE AS PESSOAS JOGAM NA PORTA DOS AMIGOS?", ["PRATOS VELHOS", "OVOS", "FLORES"],
     "Na Dinamarca, o que as pessoas jogam na porta dos amigos no ano novo?",
     "Pratos velhos! Quanto mais caco na porta, mais amigos.", {"aviso": "ESSA É ESTRANHA!"}),
    ("\U0001F9F3", "EM VÁRIOS PAÍSES, GENTE DÁ UMA VOLTA NA RUA COM UMA... PRA VIAJAR NO ANO NOVO", ["MALA", "PANELA", "VASSOURA"],
     "Em vários países, tem gente que dá uma volta na rua com um objeto pra viajar mais no ano novo. Qual?",
     "Uma mala! Simpatia pra viajar bastante."),
    ("\U0001F570\uFE0F", "O BIG BEN, RELÓGIO QUE TOCA NA VIRADA, FICA EM QUAL CIDADE?", ["LONDRES", "PARIS", "ROMA"],
     "O Big Ben, o relógio que toca na virada, fica em qual cidade?", "Londres! Na Inglaterra."),
    ("\U0001F1E7\U0001F1F7", "QUANTOS FUSOS HORÁRIOS O BRASIL TEM?", ["4", "1", "2"],
     "Quantos fusos horários o Brasil tem?",
     "Quatro! De Fernando de Noronha até o Acre.", {"aviso": "TEM PEGADINHA!"}),
    ("\u2744\uFE0F", "NO RÉVEILLON É VERÃO NO BRASIL. E NO CANADÁ, QUE ESTAÇÃO É?", ["INVERNO", "PRIMAVERA", "VERÃO"],
     "No Réveillon é verão aqui no Brasil. E no Canadá, que estação é?", "Inverno! Lá a virada é com neve."),
    ("\U0001F5FA\uFE0F", "QUAL PAÍS TEM MAIS FUSOS HORÁRIOS, CONTANDO SUAS ILHAS?", ["FRANÇA", "RÚSSIA", "ESTADOS UNIDOS"],
     "Qual país tem mais fusos horários, contando as ilhas que ele tem pelo mundo?",
     "A França! Com as ilhas pelo mundo, são doze fusos.", {"suspense": True, "aviso": "ESSA É DIFÍCIL!"}),
    ("\U0001F30F", "DO PRIMEIRO AO ÚLTIMO LUGAR, A VIRADA DO ANO DURA QUANTAS HORAS NO MUNDO?", ["26 HORAS", "12 HORAS", "24 HORAS"],
     "Do primeiro ao último lugar do mundo, a virada do ano leva quantas horas pra acontecer?",
     "Vinte e seis horas! Por causa dos fusos das ilhas do Pacífico, passa de um dia inteiro.", {"suspense": True}),
]

REACAO = ["Começou bem?", "", "", "", "", "Caiu?", "", "", "Se acertou, é fera!", "",
          "", "", "", "", "", "Caiu nessa?", "", "", "", "",
          "", "", "Essa engana muita gente!", "", "", "", "", "", "", "",
          "", "", "", "", "", "", "Muita gente erra!", "", "", ""]

# posição da certa (0=A,1=B,2=C), equilibrada e sem padrão
POS = [0, 1, 2, 1, 0, 2, 2, 0, 1, 0, 2, 1, 0, 2, 1, 0, 2, 1, 1, 2,
       0, 2, 1, 0, 2, 1, 2, 0, 1, 0, 1, 2, 0, 1, 2, 0, 2, 1, 0, 2]


def main():
    os.makedirs(os.path.join(HERE, "assets", "emoji"), exist_ok=True)
    assert len(P) == 40 and len(REACAO) == 40 and len(POS) == 40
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
        r = {"n": i, "parte": parte, "parte_nome": PARTES[parte], "emoji": nome(em), "pergunta": perg,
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


if __name__ == "__main__":
    main()
