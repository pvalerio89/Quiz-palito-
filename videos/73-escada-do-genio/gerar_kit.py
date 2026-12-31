"""Kit do YouTube do vídeo 73: thumbnail 1280x720 (reserva), título, descrição (com capítulos) e tags.

Uso: py -3 gerar_kit.py           (depois do render; lê tempos.json)
     py -3 gerar_kit.py --thumb   (só a thumbnail)
Miniatura principal: a tarefa do Google Flow gera com youtube/prompt-flow.txt; esta é a reserva.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_escada as bd
from build_escada import b, nd, W, H

OUT = os.path.join(HERE, "youtube")
TITULO = "A ESCADA DO GÊNIO 🧠 40 perguntas do fácil ao IMPOSSÍVEL: em qual degrau você cai? | Quiz Palito"


def mmss(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def thumb():
    img = b.gradient((40, 110, 230), (15, 45, 150)).convert("RGBA")
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([150, 300, 1250, 1000], fill=140)
    img = Image.composite(Image.new("RGBA", (W, H), (200, 225, 255, 255)), img, glow.filter(ImageFilter.GaussianBlur(170)))
    d = ImageDraw.Draw(img)
    for j in range(5):                                       # escada gigante subindo
        x, y = 60 + j * 190, 895 - j * 115
        cor = [bd.NIVEL_COR[1], bd.NIVEL_COR[2], bd.NIVEL_COR[3], bd.NIVEL_COR[4], bd.OURO][j]
        d.rounded_rectangle([x, y, x + 210, y + 70], 18, fill=cor, outline=b.WHITE, width=8)
        d.text((x + 105, y + 35), str(j * 10 if j else 1), font=b.font(b.F_BLACK, 52), fill=b.WHITE, anchor="mm",
               stroke_width=4, stroke_fill=bd.NAVY)
    cer = bd.emoji("1f9e0", 260)
    img.alpha_composite(cer, (110, 420))
    tr = bd.emoji("1f3c6", 230)
    img.alpha_composite(tr, (1050, 380))
    d = ImageDraw.Draw(img)
    b.text_outline(d, (40, 120), "ESCADA DO GÊNIO", nd.fit(d, "ESCADA DO GÊNIO", 150, 1300), b.WHITE, outline=(15, 15, 30), w=16, anchor="lm")
    b.text_outline(d, (40, 265), "40 DEGRAUS", nd.fit(d, "40 DEGRAUS", 170, 1250), b.YELLOW, outline=(15, 15, 30), w=18, anchor="lm")
    b.put_palito(img, "apontando", 1050, 1620, 1150)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 990), (1250, 965), (1220, 1080), (0, 1080)], fill=(220, 35, 50))
    d.line([(0, 990), (1250, 965)], fill=b.WHITE, width=10)
    b.text_outline(d, (620, 1030), "VOCÊ CONSEGUE?", b.font(b.F_BLACK, 90), b.WHITE, outline=(15, 15, 30), w=10)
    b.selo(img, 1755, 1030, 0.62)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def textos():
    t = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
    nomes = {"1": "Nível 1: Fácil", "11": "Nível 2: Médio", "21": "Nível 3: Difícil (só 5 segundos!)",
             "31": "Nível 4: Impossível", "final": "Até qual degrau você chegou?"}
    linhas = [f"{mmss(t[k])} {v}" for k, v in nomes.items() if k in t]
    linhas[0] = "0:00" + linhas[0][linhas[0].index(" "):]   # o YouTube exige o 1º capítulo em 0:00
    caps = "\n".join(linhas)
    desc = f"""A ESCADA DO GÊNIO 🧠 {bd.TOTAL} perguntas de conhecimentos gerais do fácil ao impossível: geografia, bandeiras, Brasil, corpo humano, animais e ciência. Cada acerto é um degrau, e do nível 3 em diante você só tem 5 SEGUNDOS! Qual é o maior órgão do corpo humano? Qual é o animal mais rápido do mundo? Qual país tem mais fusos horários? Em qual degrau você cai?

👇 Comenta até qual degrau você chegou (máximo 40)!
👥 Joga com a família na TV: quem sobe mais?
🔔 Inscreva-se no Quiz Palito e ative o sininho: quiz novo toda semana!

⏱️ Capítulos
{caps}

Emojis e bandeiras: Noto Color Emoji (Google, licença SIL OFL 1.1).
🎵 Música: "Sneaky Snitch" Kevin MacLeod (incompetech.com) – CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

#quiz #conhecimentosgerais #geografia #bandeiras #quizpalito
"""
    tags = ["quiz de conhecimentos gerais", "escada do gênio", "quiz do fácil ao impossível", "perguntas e respostas",
            "quiz de geografia", "quiz de bandeiras", "quiz do brasil", "quiz de ciências", "teste de conhecimento",
            "quiz", "quiz palito", "quiz em português", "quiz em família", "você é gênio", "40 perguntas"]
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
