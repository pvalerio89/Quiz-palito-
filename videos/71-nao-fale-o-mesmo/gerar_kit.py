"""Kit do YouTube do vídeo 71: thumbnail 1280x720 (reserva), título, descrição (com capítulos) e tags.

Uso: py -3 gerar_kit.py           (depois do render; lê tempos.json)
     py -3 gerar_kit.py --thumb   (só a thumbnail)
Miniatura principal: a tarefa do Google Flow gera com youtube/prompt-flow.txt; esta é a reserva.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_naofale as bd
from build_naofale import b, nd, W, H

OUT = os.path.join(HERE, "youtube")
TITULO = "NÃO FALE O MESMO QUE O PALITO! 🤐 44 rodadas: você consegue fugir? | Quiz Palito"


def mmss(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def thumb():
    img = b.gradient((40, 110, 230), (15, 45, 150)).convert("RGBA")
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([100, 300, 1300, 1000], fill=140)
    img = Image.composite(Image.new("RGBA", (W, H), (200, 225, 255, 255)), img, glow.filter(ImageFilter.GaussianBlur(170)))
    d = ImageDraw.Draw(img)
    # balão do Palito com 3 cartas
    d.rounded_rectangle([70, 395, 1290, 905], 90, fill=bd.TINTA)
    d.polygon([(1240, 500), (1240, 640), (1420, 470)], fill=bd.TINTA)
    d.rounded_rectangle([55, 380, 1275, 890], 90, fill=b.WHITE, outline=bd.TINTA, width=12)
    d.polygon([(1225, 490), (1225, 625), (1400, 460)], fill=b.WHITE, outline=bd.TINTA)
    d.polygon([(1205, 500), (1205, 615), (1270, 550)], fill=b.WHITE)
    r = bd.R[0]
    sp = bd.carta(r, 0, True)
    for j, (x, ang) in enumerate(((280, 6), (665, 0), (1050, -6))):
        if j == 1:
            c = bd.carta(bd.R[22], 0, True)          # LEÃO
        elif j == 0:
            c = sp                                   # BANANA
        else:
            c = bd.carta(bd.R[1], 0, True)           # AZUL
        c = c.resize((int(c.width * 0.9), int(c.height * 0.9)), Image.LANCZOS).rotate(ang, expand=True, resample=Image.BICUBIC)
        img.alpha_composite(c, (x - c.width // 2, 640 - c.height // 2))
    d = ImageDraw.Draw(img)
    b.text_outline(d, (40, 120), "NÃO FALE", nd.fit(d, "NÃO FALE", 170, 1250), b.WHITE, outline=(15, 15, 30), w=16, anchor="lm")
    b.text_outline(d, (40, 275), "O MESMO!", nd.fit(d, "O MESMO!", 180, 1250), b.YELLOW, outline=(15, 15, 30), w=18, anchor="lm")
    b.put_palito(img, "apontando", 1050, 1640, 1150)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 960), (1250, 935), (1220, 1080), (0, 1080)], fill=(220, 35, 50))
    d.line([(0, 960), (1250, 935)], fill=b.WHITE, width=10)
    b.text_outline(d, (620, 1015), "VOCÊ CONSEGUE?", b.font(b.F_BLACK, 105), b.WHITE, outline=(15, 15, 30), w=10)
    b.selo(img, 1755, 1030, 0.62)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def textos():
    t = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
    nomes = {"1": "Parte 1: Aquecimento (1 palavra)", "12": "Parte 2: Duas palavras", "23": "Parte 3: Três palavras",
             "34": "Parte 4: Modo rápido", "final": "Quantos pontos você fez?"}
    linhas = [f"{mmss(t[k])} {v}" for k, v in nomes.items() if k in t]
    linhas[0] = "0:00" + linhas[0][linhas[0].index(" "):]   # o YouTube exige o 1º capítulo em 0:00
    caps = "\n".join(linhas)
    desc = f"""NÃO FALE O MESMO QUE O PALITO! 🤐 Aparece um tema, você fala uma palavra em voz alta antes do tempo acabar... e depois o Palito mostra o que ELE falou. Se você falou igual, não ganha ponto! São {bd.TOTAL} rodadas que vão ficando mais difíceis: primeiro o Palito fala 1 palavra, depois 2, depois 3, e no final vem o modo rápido com só 3 segundos. Fruta, cor, animal, planeta, sorvete, festa junina... Será que você consegue fugir das respostas mais comuns?

👇 Comenta quantos pontos você fez!
👥 Joga com a família e os amigos: quem falar igual ao Palito, perde!
🔔 Inscreva-se no Quiz Palito e ative o sininho: quiz novo toda semana!

⏱️ Capítulos
{caps}

Emojis: Noto Color Emoji (Google, licença SIL OFL 1.1).
🎵 Música: "Carefree" Kevin MacLeod (incompetech.com) – CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

#naofaleomesmo #quiz #desafio #jogo #quizpalito
"""
    tags = ["não fale o mesmo que eu", "não fale o mesmo", "não diga o mesmo que eu", "desafio não fale igual",
            "jogo de palavras", "desafio em família", "brincadeira para fazer em casa", "quiz", "quiz palito",
            "quiz em português", "jogo para crianças", "desafio", "fale uma fruta", "quiz em família"]
    open(os.path.join(OUT, "titulo.txt"), "w", encoding="utf-8").write(TITULO + "\n")
    open(os.path.join(OUT, "descricao.txt"), "w", encoding="utf-8").write(desc)
    open(os.path.join(OUT, "tags.txt"), "w", encoding="utf-8").write(", ".join(tags) + "\n")
    print(caps)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    thumb()
    if "--thumb" not in sys.argv:
        textos()
    print(OUT)
