"""Gera itens.json do vídeo 71 "NÃO FALE O MESMO QUE O PALITO" (estilo GIBI / BALÃO DE FALA).

Jogo (pedido do Patrick, 2026-12-25): aparece um tema ("FALE UMA FRUTA"), você fala UMA palavra em voz alta antes
do tempo acabar; depois o balão do Palito abre e mostra o que ELE falou. Se você falou igual, não ganha ponto;
se falou diferente, +1. O Palito sempre fala as respostas MAIS COMUNS (é aí que a pessoa cai).
44 rodadas em 4 partes de 11, cada parte mais difícil:
  1 AQUECIMENTO      o Palito fala 1 palavra, 5 s
  2 DUAS PALAVRAS    o Palito fala 2, você não pode falar nenhuma delas, 5 s
  3 TRÊS PALAVRAS    o Palito fala 3, 5 s
  4 MODO RÁPIDO      3 palavras e só 3 s
Uso: py -3 itens.py   (desenha os emojis que faltam com a fonte Noto Color Emoji, licença OFL)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "68-verdade-ou-mentira"))
from itens import desenhar_emoji, nome   # mesmo desenho de emoji do vídeo 68

PARTES = {1: ("AQUECIMENTO", 5.0), 2: ("DUAS PALAVRAS", 5.0), 3: ("TRÊS PALAVRAS", 5.0), 4: ("MODO RÁPIDO", 3.0)}

# (emoji do tema, "FALE UM/UMA", TEMA, fala do tema, [(emoji, PALAVRA do Palito), ...])
P = [
    # ---------- 1 AQUECIMENTO (1 palavra) ----------
    ("\U0001F34E", "FALE UMA", "FRUTA", "Fale uma fruta!", [("\U0001F34C", "BANANA")]),
    ("\U0001F3A8", "FALE UMA", "COR", "Fale uma cor!", [("\U0001F535", "AZUL")]),
    ("\U0001F43E", "FALE UM", "ANIMAL", "Agora um animal!", [("\U0001F436", "CACHORRO")]),
    ("\U0001F522", "FALE UM", "NÚMERO DE 1 A 10", "Um número de um a dez!", [("7\uFE0F\u20E3", "SETE")]),
    ("\U0001F964", "FALE UMA", "BEBIDA", "Fale uma bebida!", [("\U0001F4A7", "ÁGUA")]),
    ("\U0001F30E", "FALE UM", "PAÍS", "Um país!", [("\U0001F1E7\U0001F1F7", "BRASIL")]),
    ("\U0001F36C", "FALE UM", "DOCE", "Fale um doce!", [("\U0001F36B", "CHOCOLATE")]),
    ("\U0001F3C5", "FALE UM", "ESPORTE", "Um esporte!", [("\u26BD", "FUTEBOL")]),
    ("\U0001F9CD", "FALE UMA", "PARTE DO CORPO", "Uma parte do corpo!", [("\u270B", "MÃO")]),
    ("\U0001F3B5", "FALE UM", "INSTRUMENTO MUSICAL", "Fale um instrumento musical!", [("\U0001F3B8", "VIOLÃO")]),
    ("\U0001F60B", "FALE UMA", "COMIDA", "Última do aquecimento: uma comida!", [("\U0001F355", "PIZZA")]),
    # ---------- 2 DUAS PALAVRAS ----------
    ("\U0001F69C", "FALE UM", "ANIMAL DA FAZENDA", "Um animal da fazenda!", [("\U0001F404", "VACA"), ("\U0001F414", "GALINHA")]),
    ("\U0001FA90", "FALE UM", "PLANETA", "Fale um planeta!", [("\U0001F30D", "TERRA"), ("\U0001F534", "MARTE")]),
    ("\U0001F4C5", "FALE UM", "MÊS DO ANO", "Um mês do ano!", [("\U0001F384", "DEZEMBRO"), ("\U0001F386", "JANEIRO")]),
    ("\U0001F477", "FALE UMA", "PROFISSÃO", "Fale uma profissão!", [("\U0001F9D1\u200D\u2695\uFE0F", "MÉDICO"), ("\U0001F9D1\u200D\U0001F3EB", "PROFESSOR")]),
    ("\U0001F6A6", "FALE UM", "MEIO DE TRANSPORTE", "Um meio de transporte!", [("\U0001F697", "CARRO"), ("\u2708\uFE0F", "AVIÃO")]),
    ("\U0001F352", "FALE UMA", "FRUTA VERMELHA", "Uma fruta vermelha!", [("\U0001F353", "MORANGO"), ("\U0001F34E", "MAÇÃ")]),
    ("\U0001F30A", "FALE UM", "ANIMAL DO MAR", "Fale um animal do mar!", [("\U0001F988", "TUBARÃO"), ("\U0001F433", "BALEIA")]),
    ("\U0001F490", "FALE UMA", "FLOR", "Uma flor!", [("\U0001F339", "ROSA"), ("\U0001F33B", "GIRASSOL")]),
    ("\U0001F9F8", "FALE UM", "BRINQUEDO", "Fale um brinquedo!", [("\u26BD", "BOLA"), ("\U0001FA81", "PIPA")]),
    ("\U0001F37D\uFE0F", "FALE UM", "TALHER", "Um talher, aquilo de comer!", [("\U0001F374", "GARFO"), ("\U0001F944", "COLHER")]),
    ("\U0001F382", "FALE UM", "DOCINHO DE FESTA", "Último da parte dois: um docinho de festa!", [("\U0001F36B", "BRIGADEIRO"), ("\U0001F965", "BEIJINHO")]),
    # ---------- 3 TRÊS PALAVRAS ----------
    ("\U0001F334", "FALE UM", "ANIMAL DA SELVA", "Um animal da selva!", [("\U0001F981", "LEÃO"), ("\U0001F412", "MACACO"), ("\U0001F42F", "TIGRE")]),
    ("\U0001F308", "FALE UMA", "COR DO ARCO-ÍRIS", "Uma cor do arco-íris!", [("\U0001F534", "VERMELHO"), ("\U0001F535", "AZUL"), ("\U0001F7E1", "AMARELO")]),
    ("\U0001F957", "FALE UM", "LEGUME OU VERDURA", "Fale um legume ou uma verdura!", [("\U0001F955", "CENOURA"), ("\U0001F96C", "ALFACE"), ("\U0001F345", "TOMATE")]),
    ("\U0001F3D9\uFE0F", "FALE UMA", "CIDADE DO BRASIL", "Uma cidade do Brasil!", [("\U0001F3E2", "SÃO PAULO"), ("\U0001F3D6\uFE0F", "RIO DE JANEIRO"), ("\U0001F3DB\uFE0F", "BRASÍLIA")]),
    ("\U0001F41B", "FALE UM", "INSETO", "Fale um inseto!", [("\U0001F41C", "FORMIGA"), ("\U0001F41D", "ABELHA"), ("\U0001F98B", "BORBOLETA")]),
    ("\U0001F366", "FALE UM", "SABOR DE SORVETE", "Um sabor de sorvete!", [("\U0001F36B", "CHOCOLATE"), ("\U0001F353", "MORANGO"), ("\U0001F368", "FLOCOS")]),
    ("\U0001F384", "FALE UMA", "COISA DO NATAL", "Uma coisa do Natal!", [("\U0001F385", "PAPAI NOEL"), ("\U0001F384", "ÁRVORE"), ("\U0001F381", "PRESENTE")]),
    ("\U0001F426", "FALE UM", "PÁSSARO", "Fale um pássaro!", [("\U0001F99C", "PAPAGAIO"), ("\U0001F54A\uFE0F", "POMBO"), ("\U0001F989", "CORUJA")]),
    ("\U0001F3EB", "FALE UMA", "COISA DA ESCOLA", "Uma coisa da escola!", [("\u270F\uFE0F", "LÁPIS"), ("\U0001F4D3", "CADERNO"), ("\U0001F392", "MOCHILA")]),
    ("\U0001F49B", "FALE UMA", "FRUTA AMARELA", "Uma fruta amarela!", [("\U0001F34C", "BANANA"), ("\U0001F34D", "ABACAXI"), ("\U0001F96D", "MANGA")]),
    ("\U0001F3DF\uFE0F", "FALE UM", "TIME DE FUTEBOL", "Último da parte três: um time de futebol do Brasil!", [("\u26BD", "FLAMENGO"), ("\u26BD", "CORINTHIANS"), ("\u26BD", "PALMEIRAS")]),
    # ---------- 4 MODO RÁPIDO (3 palavras, 3 s) ----------
    ("\U0001FABD", "FALE UM", "ANIMAL QUE VOA", "Um animal que voa!", [("\U0001F426", "PÁSSARO"), ("\U0001F987", "MORCEGO"), ("\U0001F98B", "BORBOLETA")]),
    ("\u2B55", "FALE UMA", "COISA REDONDA", "Uma coisa redonda!", [("\u26BD", "BOLA"), ("\U0001F315", "LUA"), ("\U0001F355", "PIZZA")]),
    ("\U0001F976", "FALE UMA", "COISA GELADA", "Uma coisa gelada!", [("\U0001F366", "SORVETE"), ("\U0001F9CA", "GELO"), ("\u2744\uFE0F", "NEVE")]),
    ("\U0001F30C", "FALE UMA", "COISA DO CÉU", "Uma coisa do céu!", [("\u2600\uFE0F", "SOL"), ("\u2601\uFE0F", "NUVEM"), ("\u2B50", "ESTRELA")]),
    ("\U0001F993", "FALE UM", "ANIMAL COM LISTRAS", "Um animal com listras!", [("\U0001F993", "ZEBRA"), ("\U0001F42F", "TIGRE"), ("\U0001F41D", "ABELHA")]),
    ("\U0001F49A", "FALE UMA", "FRUTA VERDE", "Uma fruta verde!", [("\U0001F34B\u200D\U0001F7E9", "LIMÃO"), ("\U0001F951", "ABACATE"), ("\U0001F95D", "KIWI")]),
    ("\U0001F6C1", "FALE UMA", "COISA DO BANHEIRO", "Uma coisa do banheiro!", [("\U0001FAA5", "ESCOVA DE DENTE"), ("\U0001F9FC", "SABONETE"), ("\U0001F6BD", "PRIVADA")]),
    ("\U0001F42D", "FALE UM", "ANIMAL PEQUENO", "Um animal pequeno!", [("\U0001F42D", "RATO"), ("\U0001F41C", "FORMIGA"), ("\U0001F41E", "JOANINHA")]),
    ("\U0001F33D", "FALE UMA", "COMIDA DE FESTA JUNINA", "Uma comida de festa junina!", [("\U0001F37F", "PIPOCA"), ("\U0001F33D", "MILHO"), ("\U0001F95C", "PAÇOCA")]),
    ("\U0001F370", "FALE UMA", "SOBREMESA", "Uma sobremesa!", [("\U0001F36E", "PUDIM"), ("\U0001F370", "BOLO"), ("\U0001F368", "SORVETE")]),
    ("\U0001F170\uFE0F", "FALE UMA", "PALAVRA COM A LETRA A", "Uma palavra que começa com A!", [("\u2764\uFE0F", "AMOR"), ("\u2708\uFE0F", "AVIÃO"), ("\U0001F34D", "ABACAXI")]),
]

# reação depois de mostrar o que o Palito falou (varia; nunca a mesma em seguida)
REACAO = [
    "Falou igual? Então não ganha ponto!", "Se falou diferente, mais um ponto!", "Caiu nessa?",
    "Escapou? Ponto pra você!", "Quem falou igual, perdeu essa!", "Essa pegou muita gente!",
    "Falou outra coisa? Boa!", "Ih, aposto que você falou igual!", "Ponto pra quem fugiu!",
    "Essa era fácil de cair!", "Se escapou, tá indo bem!",
]
FALA_P = {1: "O Palito falou... ", 2: "O Palito falou: ", 3: "O Palito falou: ", 4: "O Palito falou: "}


def junta(ps):
    ps = [p.lower() for p in ps]
    return ps[0] if len(ps) == 1 else ", ".join(ps[:-1]) + " e " + ps[-1]


def main():
    os.makedirs(os.path.join(HERE, "assets", "emoji"), exist_ok=True)
    assert len(P) == 44
    itens = []
    for i, (em, fale, tema, fq, pal) in enumerate(P, 1):
        parte = (i - 1) // 11 + 1
        assert len(pal) == (parte if parte < 4 else 3), (i, pal)
        for e in [em] + [p[0] for p in pal]:
            f = os.path.join(HERE, "assets", "emoji", nome(e) + ".png")
            if not os.path.exists(f):
                desenhar_emoji(e, f)
        fr = FALA_P[parte] + junta([p[1] for p in pal]) + "! " + REACAO[(i * 7) % len(REACAO)]
        r = {"n": i, "parte": parte, "parte_nome": PARTES[parte][0], "emoji": nome(em), "fale": fale, "tema": tema,
             "palavras": [{"emoji": nome(e), "txt": t} for e, t in pal], "fala_q": fq, "fala_r": fr,
             "count": PARTES[parte][1]}
        if i == len(P):
            r["final"] = True
            r["count"] = 4.0
        itens.append(r)
    json.dump(itens, open(os.path.join(HERE, "itens.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(itens), "rodadas")


if __name__ == "__main__":
    main()
