"""Kit do YouTube do vídeo 66: thumbnail 1280x720 (reserva), título, descrição (com capítulos) e tags.

Uso: py -3 gerar_kit.py           (depois do render; lê tempos.json)
     py -3 gerar_kit.py --thumb   (só a thumbnail)
Miniatura principal: a tarefa do Google Flow gera com youtube/prompt-flow.txt; esta é a reserva.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_emoji as bd
from build_emoji import b, nd, op, W, H

OUT = os.path.join(HERE, "youtube")
TITULO = "ACHE O EMOJI DIFERENTE 👀 Teste de visão com 40 rodadas: só GÊNIO acha os últimos! | Quiz Palito"


def mmss(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def thumb():
    img = b.gradient((40, 110, 230), (15, 45, 150)).convert("RGBA")
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([150, 300, 1250, 1000], fill=140)
    img = Image.composite(Image.new("RGBA", (W, H), (200, 225, 255, 255)), img, glow.filter(ImageFilter.GaussianBlur(170)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([110, 330, 1190, 900], 50, fill=b.WHITE, outline=b.NAVY, width=10)
    for c in range(4):
        for l in range(3):
            nome = "1f611" if (c, l) == (2, 1) else "1f610"
            op.colar(img, bd.emoji(nome, 160), 245 + c * 270, 430 + l * 180, 1.0)
    d.ellipse([245 + 2 * 270 - 115, 610 - 115, 245 + 2 * 270 + 115, 610 + 115], outline=b.RED, width=14)
    b.text_outline(d, (40, 125), "ACHE O EMOJI", nd.fit(d, "ACHE O EMOJI", 140, 1180), b.WHITE, outline=(15, 15, 30), w=16, anchor="lm")
    b.text_outline(d, (40, 255), "DIFERENTE!", nd.fit(d, "DIFERENTE!", 170, 1180), b.YELLOW, outline=(15, 15, 30), w=18, anchor="lm")
    b.put_palito(img, "apontando", 1050, 1620, 1150)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 960), (1250, 935), (1220, 1080), (0, 1080)], fill=(220, 35, 50))
    d.line([(0, 960), (1250, 935)], fill=b.WHITE, width=10)
    b.text_outline(d, (620, 1015), "VOCÊ CONSEGUE?", b.font(b.F_BLACK, 105), b.WHITE, outline=(15, 15, 30), w=10)
    b.selo(img, 1755, 1030, 0.62)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def textos():
    t = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
    nomes = {"1": "Nível fácil", "11": "Nível médio", "21": "Nível difícil", "31": "Nível gênio",
             "final": "Quantos você achou?"}
    linhas = [f"{mmss(t[k])} {v}" for k, v in nomes.items() if k in t]
    linhas[0] = "0:00" + linhas[0][linhas[0].index(" "):]   # o YouTube exige o 1º capítulo em 0:00
    caps = "\n".join(linhas)
    desc = f"""ACHE O EMOJI DIFERENTE 👀 Teste de visão com {bd.TOTAL} rodadas: uma grade cheia de emojis iguais e só UM diferente escondido. Você tem poucos segundos para achar! A grade cresce a cada nível (fácil, médio, difícil e gênio) e as carinhas ficam cada vez mais parecidas. Nos níveis difíceis tem dica no meio do tempo. Quantos você acha?

👇 Comenta quantos você achou!
👥 Chama a família e os amigos pra jogar junto, dá pra ver na TV!
🔔 Inscreva-se no Quiz Palito e ative o sininho: quiz novo toda semana!

⏱️ Capítulos
{caps}

Emojis: Noto Color Emoji (Google, licença SIL OFL 1.1).
🎵 Música: "Wallpaper" Kevin MacLeod (incompetech.com) – CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

#acheodiferente #testedevisao #emojis #desafio #quizpalito
"""
    tags = ["ache o emoji diferente", "encontre o emoji diferente", "ache o diferente", "teste de visão",
            "desafio visual", "quiz de emojis", "teste de atenção", "olho de águia", "desafio de emoji",
            "jogo dos erros", "quiz", "quiz palito", "quiz em português", "quiz em família"]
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
