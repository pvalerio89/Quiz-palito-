"""Kit do YouTube do vídeo 75: thumbnail 1280x720 (reserva), título, descrição (com capítulos) e tags.

Uso: py -3 gerar_kit.py           (depois do render; lê tempos.json)
     py -3 gerar_kit.py --thumb   (só a thumbnail)
Miniatura principal: a tarefa do Google Flow gera com youtube/prompt-flow.txt; esta é a reserva.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_intruso as bd
from build_intruso import b, nd, W, H

OUT = os.path.join(HERE, "youtube")
TITULO = "ACHE O INTRUSO 🔎 40 rodadas do fácil ao IMPOSSÍVEL: qual NÃO combina? | Quiz Palito"


def mmss(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def thumb():
    img = b.gradient((40, 110, 230), (15, 45, 150)).convert("RGBA")
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([150, 300, 1250, 1000], fill=140)
    img = Image.composite(Image.new("RGBA", (W, H), (200, 225, 255, 255)), img, glow.filter(ImageFilter.GaussianBlur(170)))
    d = ImageDraw.Draw(img)
    for j, em in enumerate(("1f438", "1f40a", "1f40d", "1f422")):          # 4 cartões, o sapo é o intruso
        x = 60 + j * 300
        d.rounded_rectangle([x, 420, x + 270, 880], 20, fill=b.WHITE, outline=(200, 200, 200), width=4)
        e = bd.emoji(em, 220)
        img.alpha_composite(e, (int(x + 135 - e.width / 2), int(650 - e.height / 2)))
    d = ImageDraw.Draw(img)
    d.ellipse([20, 380, 370, 920], outline=(235, 40, 50), width=22)
    b.text_outline(d, (40, 120), "ACHE O INTRUSO", nd.fit(d, "ACHE O INTRUSO", 150, 1300), b.WHITE, outline=(15, 15, 30), w=16, anchor="lm")
    b.text_outline(d, (40, 265), "40 RODADAS", nd.fit(d, "40 RODADAS", 170, 1250), b.YELLOW, outline=(15, 15, 30), w=18, anchor="lm")
    b.put_palito(img, "apontando", 1050, 1620, 1150)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 990), (1250, 965), (1220, 1080), (0, 1080)], fill=(220, 35, 50))
    d.line([(0, 990), (1250, 965)], fill=b.WHITE, width=10)
    b.text_outline(d, (620, 1030), "VOCÊ CONSEGUE?", b.font(b.F_BLACK, 90), b.WHITE, outline=(15, 15, 30), w=10)
    b.selo(img, 1755, 1030, 0.62)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def textos():
    t = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
    nomes = {"1": "Nível 1: Fácil", "11": "Nível 2: Médio", "21": "Nível 3: Difícil (agora sem tema!)",
             "31": "Nível 4: Impossível", "final": "Quantos intrusos você achou?"}
    linhas = [f"{mmss(t[k])} {v}" for k, v in nomes.items() if k in t]
    linhas[0] = "0:00" + linhas[0][linhas[0].index(" "):]   # o YouTube exige o 1º capítulo em 0:00
    caps = "\n".join(linhas)
    desc = f"""ACHE O INTRUSO 🔎 {bd.TOTAL} rodadas do fácil ao impossível: 4 cartões na lousa e um deles não combina com os outros! Geografia, Brasil, bandeiras, animais, ciência e matemática. Do nível 3 em diante a lousa não diz mais o tema: você tem que descobrir a regra sozinho! Sydney é capital? O sapo é réptil? Tomate é fruta?

👇 Comenta quantos intrusos você achou (máximo 40)!
👥 Joga com a família na TV: quem acha mais?
🔔 Inscreva-se no Quiz Palito e ative o sininho: quiz novo toda semana!

⏱️ Capítulos
{caps}

Emojis e bandeiras: Noto Color Emoji (Google, licença SIL OFL 1.1).
🎵 Música: "Carefree" Kevin MacLeod (incompetech.com) – CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

#quiz #acheointruso #geografia #conhecimentosgerais #quizpalito
"""
    tags = ["ache o intruso", "qual não combina", "quiz de lógica", "quiz de conhecimentos gerais", "quiz de geografia",
            "quiz do fácil ao impossível", "perguntas e respostas", "teste de raciocínio", "quiz do brasil",
            "quiz", "quiz palito", "quiz em português", "quiz em família", "intruso", "40 perguntas"]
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
