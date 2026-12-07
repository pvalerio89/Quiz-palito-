"""Kit do YouTube do vídeo 61: thumbnail 1280x720 (reserva), título, descrição (com capítulos) e tags.

Uso: py -3 gerar_kit.py           (depois do render; lê tempos.json)
     py -3 gerar_kit.py --thumb   (só a thumbnail)
Miniatura principal: a tarefa do Google Flow gera com youtube/prompt-flow.txt; esta é a reserva.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_natal as bd
from build_natal import b, nd, op, W, H

OUT = os.path.join(HERE, "youtube")
TITULO = "ESCOLHA SEU PRESENTE DE NATAL 🎁 Rosa, dourado ou verde? 36 escolhas: quantos presentões você pega? | Quiz Palito"


def mmss(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def thumb():
    img = b.gradient((40, 110, 230), (15, 45, 150)).convert("RGBA")
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([200, 250, 1300, 1050], fill=140)
    img = Image.composite(Image.new("RGBA", (W, H), (200, 225, 255, 255)), img, glow.filter(ImageFilter.GaussianBlur(170)))
    for k, (c, x) in enumerate([("rosa", 260), ("dourada", 640), ("verde", 1020)]):
        y = 700 + (30 if k == 1 else 0)
        op.colar(img, bd.corpo_sprite(c), x, y, 1.05)
        op.colar(img, bd.tampa_sprite(c), x, y - (bd.BH / 2 + 55) * 1.05, 1.05)
    d = ImageDraw.Draw(img)
    b.text_outline(d, (40, 110), "ESCOLHA SEU", nd.fit(d, "ESCOLHA SEU", 150, 1180), b.WHITE, outline=(15, 15, 30), w=16, anchor="lm")
    b.text_outline(d, (40, 270), "PRESENTE!", nd.fit(d, "PRESENTE!", 200, 1180), b.YELLOW, outline=(15, 15, 30), w=18, anchor="lm")
    b.put_palito(img, "apontando", 1050, 1620, 1150)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 950), (1250, 925), (1220, 1080), (0, 1080)], fill=(220, 35, 50))
    d.line([(0, 950), (1250, 925)], fill=b.WHITE, width=10)
    b.text_outline(d, (620, 1010), "QUAL VOCÊ ESCOLHE?", b.font(b.F_BLACK, 100), b.WHITE, outline=(15, 15, 30), w=10)
    b.selo(img, 1755, 1030, 0.62)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def textos():
    t = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
    nomes = {"1": "Fase 1: o presente", "2": "Fase 2: a ceia", "3": "Fase 3: a roupa", "4": "Fase 4: o bichinho",
             "5": "Fase 5: as férias", "6": "Fase 6: o superpoder", "final": "Quantos presentões você pegou?"}
    linhas = [f"{mmss(t[k])} {v}" for k, v in nomes.items() if k in t]
    linhas[0] = "0:00" + linhas[0][linhas[0].index(" "):]   # o YouTube exige o 1º capítulo em 0:00
    caps = "\n".join(linhas)
    desc = f"""ESCOLHA SEU PRESENTE DE NATAL 🎁 São {bd.TOTAL} escolhas: em cada rodada aparecem 3 caixas de presente (rosa, dourada, verde...) e você escolhe uma antes do tempo acabar. Depois elas abrem: em uma tem um PRESENTÃO, em outra algo legal e na outra um MICO! 6 fases: o presente, a ceia de Natal, a roupa, o bichinho, as férias e o superpoder. Conta quantos presentões você pegou!

👇 Comenta quantos presentões você pegou e qual caixa você escolheu na última!
👥 Joga com a família no Natal, dá pra ver na TV!
🔔 Inscreva-se no Quiz Palito e ative o sininho: quiz novo toda semana!

⏱️ Capítulos
{caps}

🎵 Música: "Wallpaper" Kevin MacLeod (incompetech.com) – CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

#natal #escolhaseupresente #jogodasescolhas #quiz #quizpalito
"""
    tags = ["escolha seu presente", "escolha seu presente de natal", "jogo das escolhas", "natal", "presente de natal",
            "escolha uma caixa", "rosa dourado ou verde", "quiz de natal", "jogo de natal", "brincadeira de natal",
            "quiz", "quiz palito", "quiz em português", "quiz em família"]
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
