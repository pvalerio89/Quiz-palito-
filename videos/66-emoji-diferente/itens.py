"""Gera itens.json do vídeo 66 "ACHE O EMOJI DIFERENTE" (teste de visão, estilo GRADE, sem alternativas).

40 rodadas em 4 níveis de 10 (fácil 5x3, médio 6x4, difícil 8x5, gênio 10x6): uma grade de emojis iguais com UM
diferente escondido. O espectador procura antes do tempo acabar; na resposta todo o resto escurece e o diferente
ganha um círculo. Nos níveis difícil e gênio, no meio do tempo, a DICA apaga a metade (esquerda/direita) da grade onde ele NÃO está.
Dificuldade média (Patrick, 2026-12-15 e 2026-12-20: nada muito óbvio): já o fácil é da mesma família/cor.
Os emojis são desenhados com a fonte Noto Color Emoji (licença OFL) e ficam em assets/emoji/ (PNG), para o vídeo
sair igual em qualquer máquina.
Uso: py -3 itens.py   (precisa da fonte NotoColorEmoji.ttf só para desenhar os PNG que faltam)
"""
import json, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
NIVEIS = {1: ("FÁCIL", 5, 3, 7.0), 2: ("MÉDIO", 6, 4, 8.0), 3: ("DIFÍCIL", 8, 5, 10.0), 4: ("GÊNIO", 10, 6, 12.0)}

# (emoji da grade, emoji diferente, fala da resposta)
P = [
    # ---------- FÁCIL ----------
    ("\U0001F34E", "\U0001F345", "Era um tomate no meio das maçãs!"),
    ("\U0001F435", "\U0001F648", "O macaquinho tapando os olhos!"),
    ("\U0001F315", "\U0001F31D", "A lua com rostinho!"),
    ("\U0001F34A", "\U0001F351", "Um pêssego no meio das laranjas!"),
    ("\U0001F63A", "\U0001F638", "O gatinho de olho fechado!"),
    ("\U0001F332", "\U0001F333", "A árvore redondinha no meio dos pinheiros!"),
    ("⭐", "\U0001F31F", "A estrela brilhando!"),
    ("\U0001F36A", "\U0001F369", "Uma rosquinha no meio dos biscoitos!"),
    ("\U0001F697", "\U0001F699", "O carro azul!"),
    ("\U0001F981", "\U0001F42F", "Um tigre no meio dos leões!"),
    # ---------- MÉDIO ----------
    ("\U0001F600", "\U0001F603", "Esse tem os olhos maiores!"),
    ("\U0001F604", "\U0001F601", "Esse mostra os dentes!"),
    ("\U0001F642", "\U0001F643", "A carinha de cabeça pra baixo!"),
    ("\U0001F41F", "\U0001F420", "O peixe listrado!"),
    ("\U0001F34F", "\U0001F350", "Uma pera no meio das maçãs verdes!"),
    ("\U0001F311", "\U0001F31A", "A lua nova com rostinho!"),
    ("\U0001F439", "\U0001F42D", "Um ratinho no meio dos hamsters!"),
    ("\U0001F512", "\U0001F513", "O cadeado aberto!"),
    ("\U0001F499", "\U0001F49C", "O coração roxo!"),
    ("\U0001F411", "\U0001F40F", "O carneiro de chifre!"),
    # ---------- DIFÍCIL ----------
    ("\U0001F610", "\U0001F611", "A carinha de olho fechado!"),
    ("\U0001F62E", "\U0001F62F", "Essa tem sobrancelha!"),
    ("\U0001F641", "☹️", "A mais tristinha, com a boca maior!"),
    ("\U0001F617", "\U0001F619", "O beijinho de olho fechado!"),
    ("\U0001F550", "\U0001F551", "O relógio das duas horas!"),
    ("\U0001F316", "\U0001F317", "A meia lua!"),
    ("\U0001F402", "\U0001F403", "O búfalo no meio dos bois!"),
    ("\U0001F606", "\U0001F602", "O que está chorando de rir!"),
    ("\U0001F508", "\U0001F509", "O alto-falante com uma ondinha!"),
    ("\U0001F61B", "\U0001F61D", "O de olho apertado!"),
    # ---------- GÊNIO ----------
    ("\U0001F614", "\U0001F61E", "O de olho aberto!"),
    ("\U0001F623", "\U0001F616", "A boca em zigue-zague!"),
    ("\U0001F613", "\U0001F625", "Esse tem sobrancelha!"),
    ("\U0001F626", "\U0001F627", "Esse tem sobrancelha preocupada!"),
    ("\U0001F552", "\U0001F553", "O relógio das quatro horas!"),
    ("\U0001F318", "\U0001F312", "A lua virada pro outro lado!"),
    ("\U0001F61A", "\U0001F619", "O beijinho sem bochecha rosada!"),
    ("\U0001F642", "\U0001F636", "A carinha sem boca!"),
    ("\U0001F636", "\U0001F610", "Esse tem boca!"),
    ("\U0001F60A", "☺️", "A bochecha mais rosada e o sorriso diferente!"),
]

# entrada falada de cada rodada (varia; nunca diz qual é o diferente)
Q = [
    "Pra começar, essa é rapidinha! Ache o diferente!", "Olha bem os macaquinhos!", "Agora no céu!",
    "Repara nas frutas!", "Gatinhos! Um é diferente!", "Olha a floresta!", "Cadê a estrela diferente?",
    "Hora do lanche!", "Trânsito! Ache o diferente!", "Último do nível fácil!",
    "Agora é médio! Carinhas felizes!", "Essa engana muita gente!", "Repara bem nas carinhas!",
    "Fundo do mar! Cadê o diferente?", "Frutas verdes!", "Agora à noite!", "Bichinhos fofos!",
    "Olha os cadeados!", "Corações! Ache o diferente!", "Último do médio! Olha o rebanho!",
    "Nível difícil! Carinhas sérias!", "Cuidado, que essa tem pegadinha!", "Carinhas tristes! Procura!",
    "Beijinhos! Ache o diferente!", "Que horas são? Ache o diferente!", "Fases da lua!", "Olha a fazenda!",
    "Muita risada aqui!", "Aumenta o som! Ache o diferente!", "Último do difícil! Linguinha de fora!",
    "Agora é o nível gênio! Boa sorte!", "Essa derruba muita gente!", "Carinhas suando!",
    "Olho de águia agora!", "Relógios de novo, mas bem mais difícil!", "Lua de novo! Agora é sério!",
    "Beijinhos de novo! Cuidado!", "Quase lá! Ache o diferente!", "Essa é só pra gênio!", "",
]
REACAO = ["Começou bem?", "Achou rapidinho?", "Fácil, né?", "", "Acertou?", "", "Tá contando os pontos?", "", "",
          "Fechou o fácil!", "Achou?", "Caiu na pegadinha?", "", "Esse foi bom!", "", "Viu?", "", "", "",
          "Acabou o médio!", "Achou essa?", "Olho bom, hein!", "", "", "Esse é difícil!", "", "", "", "",
          "Se acertou, você é fera!", "Agora complicou!", "Achou?", "", "Muito parecido!", "", "", "",
          "Olho de águia!", "Só gênio acha essa!", "Se achou, comenta aí!"]


def desenhar_emoji(ch, dest):
    from PIL import Image, ImageDraw, ImageFont
    fonte = next(f for f in ("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", "NotoColorEmoji.ttf")
                 if os.path.exists(f))
    F = ImageFont.truetype(fonte, 109)
    im = Image.new("RGBA", (180, 180), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((90, 90), ch, font=F, embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox())
    im.save(dest)


def nome(ch):
    return "-".join(f"{ord(c):x}" for c in ch if ord(c) != 0xFE0F)


def main():
    rnd = random.Random(66)
    os.makedirs(os.path.join(HERE, "assets", "emoji"), exist_ok=True)
    itens = []
    for i, (base, dif, fala_r) in enumerate(P, 1):
        nivel = (i - 1) // 10 + 1
        nn, cols, rows, count = NIVEIS[nivel]
        # posição do diferente: nunca na mesma linha/coluna da rodada anterior; evita o centro exato no gênio
        while True:
            pos = (rnd.randrange(cols), rnd.randrange(rows))
            if not itens or (pos[0] != itens[-1]["pos"][0] and pos[1] != itens[-1]["pos"][1]) or itens[-1]["nivel"] != nivel:
                break
        for ch in (base, dif):
            f = os.path.join(HERE, "assets", "emoji", nome(ch) + ".png")
            if not os.path.exists(f):
                desenhar_emoji(ch, f)
        r = {"n": i, "nivel": nivel, "nivel_nome": nn, "cols": cols, "rows": rows, "base": nome(base),
             "dif": nome(dif), "pos": pos, "count": count, "fala_q": Q[i - 1] or "Última! Ache o diferente!",
             "fala_r": ("Tava aqui! " + fala_r + " " + REACAO[i - 1]).strip()}
        if nivel >= 3:
            r["dica"] = "direita" if pos[0] >= cols / 2 else "esquerda"
        if i <= 2:
            r["count"] = 6.0
        if i == len(P):
            r["final"] = True
            r["count"] = 13.0
        itens.append(r)
    json.dump(itens, open(os.path.join(HERE, "itens.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(itens), "rodadas")


if __name__ == "__main__":
    main()
