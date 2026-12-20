"""Gera itens.json do vídeo 67 "ESCOLHA SUAS COISAS FAVORITAS E DESCUBRA QUAL SER MÁGICO VOCÊ É"
(jogo de personalidade, estilo CARTINHAS, pensado para as meninas; Patrick 2026-12-20: "faz algo pra menina,
só um vídeo").

36 rodadas em 4 fases. Cada rodada: 4 cartinhas (emoji + nome) e cada cartinha tem um SÍMBOLO embaixo:
💖 = Unicórnio, 💧 = Sereia, 🍀 = Fada, ⭐ = Princesa. A pessoa escolhe 1 e anota o símbolo; no fim conta qual
símbolo apareceu mais e descobre o ser mágico. Os símbolos trocam de lugar a cada rodada (nunca dá para escolher
só pela posição). Itens só com emojis (sem marcas, sem personagens de filme).
Uso: py -3 itens.py   (precisa da fonte NotoColorEmoji.ttf só para desenhar os PNG que faltam)
"""
import json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "66-emoji-diferente"))
from itens import desenhar_emoji, nome

SERES = ["unicornio", "sereia", "fada", "princesa"]
SIMBOLO = {"unicornio": "\U0001F496", "sereia": "\U0001F4A7", "fada": "\U0001F340", "princesa": "⭐"}
FASES = {1: "DOCES E COMIDINHAS", 2: "SEU ESTILO", 3: "BICHINHOS E NATUREZA", 4: "LUGARES E MAGIA"}

# (fase, pergunta na tela, fala, [unicórnio, sereia, fada, princesa] como (emoji, nome))
P = [
    (1, "ESCOLHA UMA SOBREMESA", "Escolha sua sobremesa!",
     [("\U0001F9C1", "CUPCAKE"), ("\U0001F367", "RASPADINHA"), ("\U0001F967", "TORTA"), ("\U0001F370", "BOLO")]),
    (1, "ESCOLHA UMA BEBIDA", "Agora uma bebida!",
     [("\U0001F9CB", "CHÁ DE BOLINHAS"), ("\U0001F965", "ÁGUA DE COCO"), ("\U0001F375", "CHÁ VERDE"), ("☕", "CHOCOLATE QUENTE")]),
    (1, "ESCOLHA UMA FRUTA", "Qual fruta você prefere?",
     [("\U0001F349", "MELANCIA"), ("\U0001F95D", "KIWI"), ("\U0001F34F", "MAÇÃ VERDE"), ("\U0001F347", "UVA")]),
    (1, "ESCOLHA UM DOCINHO", "Hora do docinho!",
     [("\U0001F36C", "BALA"), ("\U0001F36E", "PUDIM"), ("\U0001F36F", "MEL"), ("\U0001F36B", "CHOCOLATE")]),
    (1, "ESCOLHA UM LANCHE", "E de lanche?",
     [("\U0001F355", "PIZZA"), ("\U0001F363", "SUSHI"), ("\U0001F957", "SALADA"), ("\U0001F35D", "MACARRÃO")]),
    (1, "CAFÉ DA MANHÃ", "Seu café da manhã dos sonhos!",
     [("\U0001F95E", "PANQUECA"), ("\U0001F9C7", "WAFFLE"), ("\U0001F963", "IOGURTE COM FRUTA"), ("\U0001FAD6", "CHÁ COM BISCOITO")]),
    (1, "ESCOLHA UM SUCO", "Escolha um suco!",
     [("\U0001F353", "MORANGO"), ("\U0001F34D", "ABACAXI"), ("\U0001F34B", "LIMÃO"), ("\U0001F34A", "LARANJA")]),
    (1, "LANCHE DA TARDE", "Última da comida: lanche da tarde!",
     [("\U0001F369", "ROSQUINHA"), ("\U0001F37F", "PIPOCA"), ("\U0001F96A", "SANDUÍCHE"), ("\U0001F950", "CROISSANT")]),
    # ---------- SEU ESTILO ----------
    (2, "ESCOLHA UM CALÇADO", "Agora o seu estilo! Escolha um calçado!",
     [("\U0001F45F", "TÊNIS COLORIDO"), ("\U0001FA74", "CHINELO"), ("\U0001F462", "BOTA"), ("\U0001F97F", "SAPATILHA")]),
    (2, "ENFEITE DE CABELO", "Um enfeite pro cabelo!",
     [("\U0001F380", "LAÇO"), ("\U0001F41A", "CONCHINHA"), ("\U0001F33C", "FLORZINHA"), ("\U0001F451", "TIARA")]),
    (2, "ESCOLHA UM ACESSÓRIO", "Qual acessório?",
     [("\U0001F392", "MOCHILA"), ("\U0001F576️", "ÓCULOS DE SOL"), ("\U0001F9FA", "CESTINHA"), ("\U0001F45B", "BOLSINHA")]),
    (2, "ESCOLHA UMA ROUPA", "Escolha uma roupa!",
     [("\U0001F45A", "BLUSA COLORIDA"), ("\U0001FA71", "MAIÔ"), ("\U0001F9E2", "BONÉ"), ("\U0001F457", "VESTIDO")]),
    (2, "SUA COR FAVORITA", "Sua cor favorita!",
     [("\U0001FA77", "ROSA"), ("\U0001F499", "AZUL"), ("\U0001F49A", "VERDE"), ("\U0001F49B", "DOURADO")]),
    (2, "ESCOLHA UMA JOIA", "Escolha uma joia!",
     [("✨", "PULSEIRA DE BRILHO"), ("\U0001F48E", "COLAR DE CRISTAL"), ("\U0001F33F", "PULSEIRA DE FOLHA"), ("\U0001F48D", "ANEL")]),
    (2, "ESCOLHA UMA BRINCADEIRA", "Do que você mais gosta de brincar?",
     [("\U0001F3A8", "PINTAR"), ("\U0001F3CA‍♀️", "NADAR"), ("\U0001F331", "PLANTAR"), ("\U0001F483", "DANÇAR")]),
    (2, "ESCOLHA UM PASSATEMPO", "E um passatempo?",
     [("\U0001F6FC", "PATINS"), ("\U0001F3C4‍♀️", "SURFE"), ("\U0001F4D6", "LER HISTÓRIAS"), ("\U0001F3B9", "PIANO")]),
    (2, "ESCOLHA UM INSTRUMENTO", "Último do estilo! Um instrumento!",
     [("\U0001F941", "BATERIA"), ("\U0001F3B8", "VIOLÃO"), ("\U0001FA88", "FLAUTA"), ("\U0001F3BB", "VIOLINO")]),
    # ---------- BICHINHOS E NATUREZA ----------
    (3, "BICHINHO DE ESTIMAÇÃO", "Agora os bichinhos! Qual você teria em casa?",
     [("\U0001F430", "COELHO"), ("\U0001F420", "PEIXINHO"), ("\U0001F426", "PASSARINHO"), ("\U0001F431", "GATINHO")]),
    (3, "ESCOLHA UM ANIMAL", "Escolha um animal!",
     [("\U0001F9A9", "FLAMINGO"), ("\U0001F42C", "GOLFINHO"), ("\U0001F98C", "CERVO"), ("\U0001F9A2", "CISNE")]),
    (3, "O MAIS FOFO", "Qual é o mais fofo?",
     [("\U0001F43C", "PANDA"), ("\U0001F9A6", "LONTRA"), ("\U0001F994", "OURIÇO"), ("\U0001F99A", "PAVÃO")]),
    (3, "ESCOLHA UM BICHINHO", "E dos pequenininhos?",
     [("\U0001F41E", "JOANINHA"), ("\U0001F980", "CARANGUEJO"), ("\U0001F98B", "BORBOLETA"), ("\U0001F41D", "ABELHA RAINHA")]),
    (3, "ESCOLHA UM PASSEIO", "Em qual você daria uma volta?",
     [("\U0001F3A0", "CARROSSEL"), ("\U0001F6F6", "CAIAQUE"), ("\U0001F6B2", "BICICLETA"), ("\U0001F40E", "CAVALO")]),
    (3, "ESCOLHA UMA FLOR", "Escolha uma flor!",
     [("\U0001F337", "TULIPA"), ("\U0001FAB7", "FLOR DE LÓTUS"), ("\U0001F33B", "GIRASSOL"), ("\U0001F339", "ROSA")]),
    (3, "ESCOLHA UMA PLANTA", "E uma plantinha?",
     [("\U0001F33A", "HIBISCO"), ("\U0001FAB8", "CORAL"), ("\U0001F344", "COGUMELO"), ("\U0001FAB4", "PLANTA NO VASO")]),
    (3, "ESCOLHA UM CLIMA", "Qual clima você ama?",
     [("\U0001F308", "ARCO-ÍRIS"), ("\U0001F327️", "CHUVINHA"), ("☀️", "SOL"), ("❄️", "NEVE")]),
    (3, "HORA FAVORITA DO DIA", "Última da natureza: sua hora favorita!",
     [("\U0001F389", "HORA DA FESTA"), ("\U0001F319", "NOITE DE LUA"), ("\U0001F304", "AMANHECER"), ("\U0001F303", "NOITE NA CIDADE")]),
    # ---------- LUGARES E MAGIA ----------
    (4, "ESCOLHA UM PASSEIO", "Agora lugares e magia! Escolha um passeio!",
     [("\U0001F3A1", "PARQUE DE DIVERSÕES"), ("\U0001F3D6️", "PRAIA"), ("\U0001F3D5️", "ACAMPAMENTO"), ("\U0001F3AD", "TEATRO")]),
    (4, "SUA CASA DOS SONHOS", "Sua casa dos sonhos!",
     [("\U0001F36D", "CASA DE DOCES"), ("\U0001F3DD️", "ILHA"), ("\U0001F333", "CASA NA ÁRVORE"), ("\U0001F3F0", "CASTELO")]),
    (4, "ESCOLHA UMA FESTA", "Qual festa?",
     [("\U0001F382", "ANIVERSÁRIO"), ("\U0001F386", "ANO NOVO NA PRAIA"), ("\U0001F384", "NATAL"), ("\U0001FAA9", "BAILE")]),
    (4, "COMO VOCÊ VIAJA?", "Como você viajaria?",
     [("\U0001F388", "BALÃO"), ("⛵", "VELEIRO"), ("\U0001F682", "TREM"), ("\U0001F6E9️", "JATINHO")]),
    (4, "ESCOLHA UM DESTINO", "Pra onde você iria?",
     [("\U0001F3A2", "PARQUE TEMÁTICO"), ("\U0001F420", "FUNDO DO MAR"), ("⛰️", "MONTANHA"), ("\U0001F5FC", "JAPÃO")]),
    (4, "ESCOLHA UM PODER", "Escolha um superpoder!",
     [("✨", "BRILHAR NO ESCURO"), ("\U0001F30A", "RESPIRAR NA ÁGUA"), ("\U0001F331", "FAZER FLORES NASCER"), ("\U0001FA84", "VARINHA MÁGICA")]),
    (4, "UM OBJETO MÁGICO", "Um objeto mágico!",
     [("\U0001F52E", "BOLA DE CRISTAL"), ("\U0001F41A", "CONCHA MÁGICA"), ("\U0001F9EA", "POÇÃO"), ("\U0001FA9E", "ESPELHO MÁGICO")]),
    (4, "UM AMIGO MÁGICO", "Escolha um amigo mágico!",
     [("\U0001F432", "DRAGÃOZINHO"), ("\U0001F419", "POLVO"), ("\U0001F438", "SAPINHO"), ("\U0001F9A2", "CISNE")]),
    (4, "QUANDO CRESCER...", "Quando crescer, você quer...",
     [("\U0001F3A4", "SER CANTORA"), ("\U0001F42C", "CUIDAR DE GOLFINHOS"), ("\U0001F33F", "CUIDAR DA NATUREZA"), ("\U0001F457", "SER ESTILISTA")]),
    (4, "ESCOLHA UM PRESENTE", "Última! Escolha um presente!",
     [("\U0001F9F8", "URSINHO"), ("\U0001F420", "AQUÁRIO"), ("\U0001F331", "KIT DE JARDIM"), ("\U0001F381", "CAIXINHA DE JOIAS")]),
]

DEPOIS = ["Anotou o símbolo?", "Anota aí!", "Escolheu? Anota o símbolo!", "Essa foi difícil, hein?", "Anotou?",
          "Boa escolha!", "Anota o símbolo da sua!", "Já anotou?", "Hum, essa é boa!"]


def main():
    rnd = random.Random(67)
    os.makedirs(os.path.join(HERE, "assets", "emoji"), exist_ok=True)
    for ch in list(SIMBOLO.values()) + ["\U0001F984", "\U0001F9DC‍♀️", "\U0001F9DA‍♀️", "\U0001F478"]:
        f = os.path.join(HERE, "assets", "emoji", nome(ch) + ".png")
        if not os.path.exists(f):
            desenhar_emoji(ch, f)
    itens, ordem_ant = [], None
    for i, (fase, tela, fala, ops) in enumerate(P, 1):
        while True:
            ordem = SERES[:]
            rnd.shuffle(ordem)
            if ordem != ordem_ant and (ordem_ant is None or all(a != b for a, b in zip(ordem, ordem_ant))):
                break
        ordem_ant = ordem
        cartas = []
        for ser in ordem:
            emo, txt = ops[SERES.index(ser)]
            f = os.path.join(HERE, "assets", "emoji", nome(emo) + ".png")
            if not os.path.exists(f):
                desenhar_emoji(emo, f)
            cartas.append({"emoji": nome(emo), "nome": txt, "ser": ser, "simbolo": nome(SIMBOLO[ser])})
        r = {"n": i, "fase": fase, "fase_nome": FASES[fase], "tela": tela, "fala_q": fala, "cartas": cartas,
             "fala_r": DEPOIS[(i - 1) % len(DEPOIS)], "count": 6.0 if i <= 2 else 8.0}
        if i == len(P):
            r["final"] = True
        itens.append(r)
    json.dump(itens, open(os.path.join(HERE, "itens.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(itens), "rodadas")


if __name__ == "__main__":
    main()
