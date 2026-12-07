"""Kit do YouTube do vídeo 62: thumbnail 1280x720 (reserva), título, descrição (com capítulos) e tags.

Uso: py -3 gerar_kit.py           (depois do render; lê tempos.json)
     py -3 gerar_kit.py --thumb   (só a thumbnail)
Miniatura principal: a tarefa do Google Flow gera com youtube/prompt-flow.txt; esta é a reserva.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_musica as bd
from build_musica import b, nd, op, W, H

OUT = os.path.join(HERE, "youtube")
TITULO = "ADIVINHE A MÚSICA DO TIKTOK PELOS EMOJIS 🎵 36 hits: as últimas são IMPOSSÍVEIS! | Quiz Palito"


def mmss(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def thumb():
    img = b.gradient((40, 110, 230), (15, 45, 150)).convert("RGBA")
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([150, 300, 1250, 1000], fill=140)
    img = Image.composite(Image.new("RGBA", (W, H), (200, 225, 255, 255)), img, glow.filter(ImageFilter.GaussianBlur(170)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([110, 380, 1190, 830], 50, fill=(255, 60, 200))
    d.rounded_rectangle([130, 400, 1170, 810], 40, fill=(18, 16, 40), outline=b.WHITE, width=8)
    for k, (e, x) in enumerate([("\U0001F37F", 330), ("\U0001F4A5", 650), ("❓", 970)]):
        op.colar(img, nd.emoji(e, 270), x, 605, 1.0)
    b.text_outline(d, (40, 135), "ADIVINHE A", nd.fit(d, "ADIVINHE A", 140, 1180), b.WHITE, outline=(15, 15, 30), w=16, anchor="lm")
    b.text_outline(d, (40, 285), "MÚSICA!", nd.fit(d, "MÚSICA!", 200, 1180), b.YELLOW, outline=(15, 15, 30), w=18, anchor="lm")
    b.put_palito(img, "apontando", 1050, 1620, 1150)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 950), (1250, 925), (1220, 1080), (0, 1080)], fill=(220, 35, 50))
    d.line([(0, 950), (1250, 925)], fill=b.WHITE, width=10)
    b.text_outline(d, (620, 1010), "SÓ COM EMOJIS!", b.font(b.F_BLACK, 110), b.WHITE, outline=(15, 15, 30), w=10)
    b.selo(img, 1755, 1030, 0.62)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def textos():
    t = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
    nomes = {"1": "Nível fácil", "10": "Nível médio", "19": "Nível difícil", "28": "Nível impossível",
             "final": "Quantas você acertou?"}
    linhas = [f"{mmss(t[k])} {v}" for k, v in nomes.items() if k in t]
    linhas[0] = "0:00" + linhas[0][linhas[0].index(" "):]   # o YouTube exige o 1º capítulo em 0:00
    caps = "\n".join(linhas)
    desc = f"""ADIVINHE A MÚSICA DO TIKTOK PELOS EMOJIS 🎵 São {bd.TOTAL} músicas que bombaram no TikTok e no Brasil (Peão Todo Tatuado, Jetski, Morena, Pipoco, Lua Cheia, P do Pecado, Tubarões, Espresso...): aparecem só os EMOJIS do nome da música, você tem alguns segundos e, no meio, vem a dica com o artista. São 4 níveis: fácil, médio, difícil e impossível. Quantas você acerta?

👇 Comenta quantas você acertou!
👥 Chama a família e os amigos pra jogar junto, dá pra ver na TV!
🔔 Inscreva-se no Quiz Palito e ative o sininho: quiz novo toda semana!

⏱️ Capítulos
{caps}

Este quiz não toca nenhuma das músicas: só emojis e os nomes escritos.
🎵 Música de fundo: "Carefree" Kevin MacLeod (incompetech.com) – CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

#adivinheamusica #musicasdotiktok #quizdemusica #emojis #quizpalito
"""
    tags = ["adivinhe a música", "adivinhe a música pelos emojis", "músicas do tiktok", "músicas do tiktok 2026",
            "quiz de música", "quiz de emojis", "adivinhe a música do tiktok", "hits do tiktok", "músicas virais",
            "quiz musical", "quiz", "quiz palito", "quiz em português", "quiz em família"]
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
