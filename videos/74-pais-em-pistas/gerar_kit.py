"""Kit do YouTube do vídeo 74: thumbnail 1280x720 (reserva), título, descrição (com capítulos) e tags.

Uso: py -3 gerar_kit.py           (depois do render; lê tempos.json)
     py -3 gerar_kit.py --thumb   (só a thumbnail)
Miniatura principal: a tarefa do Google Flow gera com youtube/prompt-flow.txt; esta é a reserva.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_pistas as bd
from build_pistas import b, nd, W, H

OUT = os.path.join(HERE, "youtube")
TITULO = "ADIVINHE O PAÍS PELAS PISTAS 🕵️ 40 países do fácil ao IMPOSSÍVEL: quantos você descobre? | Quiz Palito"


def mmss(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def thumb():
    img = b.gradient((40, 110, 230), (15, 45, 150)).convert("RGBA")
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([150, 300, 1250, 1000], fill=140)
    img = Image.composite(Image.new("RGBA", (W, H), (200, 225, 255, 255)), img, glow.filter(ImageFilter.GaussianBlur(170)))
    d = ImageDraw.Draw(img)
    d.rectangle([110, 390, 560, 900], fill=b.WHITE, outline=(200, 200, 200), width=4)      # polaroide "?"
    d.rectangle([140, 420, 530, 800], fill=(40, 45, 60))
    d.text((335, 610), "?", font=b.font(b.F_BLACK, 330), fill=(255, 210, 60), anchor="mm", stroke_width=10, stroke_fill=(15, 15, 25))
    for j, (em, x, y) in enumerate((("1f1ef-1f1f5", 640, 420), ("1f1f3-1f1f5", 880, 470), ("1f1e7-1f1f4", 650, 680))):
        e = bd.emoji(em, 220)
        img.alpha_composite(e, (x, y))
    lu = bd.emoji("1f50d", 300)
    img.alpha_composite(lu, (900, 650))
    d = ImageDraw.Draw(img)
    b.text_outline(d, (40, 120), "QUE PAÍS É ESSE?", nd.fit(d, "QUE PAÍS É ESSE?", 150, 1300), b.WHITE, outline=(15, 15, 30), w=16, anchor="lm")
    b.text_outline(d, (40, 265), "40 CASOS", nd.fit(d, "40 CASOS", 170, 1250), b.YELLOW, outline=(15, 15, 30), w=18, anchor="lm")
    b.put_palito(img, "apontando", 1050, 1620, 1150)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 990), (1250, 965), (1220, 1080), (0, 1080)], fill=(220, 35, 50))
    d.line([(0, 990), (1250, 965)], fill=b.WHITE, width=10)
    b.text_outline(d, (620, 1030), "VOCÊ CONSEGUE?", b.font(b.F_BLACK, 90), b.WHITE, outline=(15, 15, 30), w=10)
    b.selo(img, 1755, 1030, 0.62)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def textos():
    t = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
    nomes = {"1": "Nível 1: Fácil", "11": "Nível 2: Médio", "21": "Nível 3: Difícil (só 2 pistas!)",
             "31": "Nível 4: Impossível", "final": "Quantos casos você resolveu?"}
    linhas = [f"{mmss(t[k])} {v}" for k, v in nomes.items() if k in t]
    linhas[0] = "0:00" + linhas[0][linhas[0].index(" "):]   # o YouTube exige o 1º capítulo em 0:00
    caps = "\n".join(linhas)
    desc = f"""ADIVINHE O PAÍS PELAS PISTAS 🕵️ {bd.TOTAL} países misteriosos do fácil ao impossível! As pistas aparecem uma por uma: descubra o país antes do tempo acabar. Do nível 3 em diante você só ganha 2 PISTAS! Quiz de geografia com bandeiras e curiosidades de todos os continentes: qual país tem mais ovelhas do que pessoas? Qual não tem mar, mas tem marinha? Qual tem a bandeira que não é retângulo?

👇 Comenta quantos casos você resolveu (máximo 40)!
👥 Joga com a família na TV: quem é o melhor detetive?
🔔 Inscreva-se no Quiz Palito e ative o sininho: quiz novo toda semana!

⏱️ Capítulos
{caps}

Emojis e bandeiras: Noto Color Emoji (Google, licença SIL OFL 1.1).
🎵 Música: "Wallpaper" Kevin MacLeod (incompetech.com) – CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

#quiz #geografia #bandeiras #adivinheopais #quizpalito
"""
    tags = ["adivinhe o país", "quiz de geografia", "adivinhe o país pelas pistas", "quiz de países", "quiz de bandeiras",
            "quiz do fácil ao impossível", "perguntas e respostas", "teste de conhecimento", "geografia",
            "quiz", "quiz palito", "quiz em português", "quiz em família", "país misterioso", "40 perguntas"]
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
