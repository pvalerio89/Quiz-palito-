"""Kit do YouTube do vídeo 72: thumbnail 1280x720 (reserva), título, descrição (com capítulos) e tags.

Uso: py -3 gerar_kit.py           (depois do render; lê tempos.json)
     py -3 gerar_kit.py --thumb   (só a thumbnail)
Miniatura principal: a tarefa do Google Flow gera com youtube/prompt-flow.txt; esta é a reserva.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_mundo as bd
from build_mundo import b, nd, W, H

OUT = os.path.join(HERE, "youtube")
TITULO = "VOLTA AO MUNDO EM 40 PERGUNTAS ✈️ Geografia do fácil ao IMPOSSÍVEL: até onde você chega? | Quiz Palito"


def mmss(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def thumb():
    img = b.gradient((40, 110, 230), (15, 45, 150)).convert("RGBA")
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([150, 300, 1250, 1000], fill=140)
    img = Image.composite(Image.new("RGBA", (W, H), (200, 225, 255, 255)), img, glow.filter(ImageFilter.GaussianBlur(170)))
    globo = bd.emoji("1f30d", 520)
    img.alpha_composite(globo, (380, 360))
    for nome, (x, y), tam in (("1f1e7-1f1f7", (90, 380), 240), ("1f1ef-1f1f5", (110, 660), 220),
                              ("1f1f3-1f1f5", (900, 640), 230), ("2708", (820, 330), 260)):
        e = bd.emoji(nome, tam)
        img.alpha_composite(e, (x, y))
    d = ImageDraw.Draw(img)
    b.text_outline(d, (40, 120), "VOLTA AO MUNDO", nd.fit(d, "VOLTA AO MUNDO", 150, 1250), b.WHITE, outline=(15, 15, 30), w=16, anchor="lm")
    b.text_outline(d, (40, 265), "40 PERGUNTAS", nd.fit(d, "40 PERGUNTAS", 170, 1250), b.YELLOW, outline=(15, 15, 30), w=18, anchor="lm")
    b.put_palito(img, "apontando", 1050, 1620, 1150)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 960), (1250, 935), (1220, 1080), (0, 1080)], fill=(220, 35, 50))
    d.line([(0, 960), (1250, 935)], fill=b.WHITE, width=10)
    b.text_outline(d, (620, 1015), "VOCÊ CONSEGUE?", b.font(b.F_BLACK, 105), b.WHITE, outline=(15, 15, 30), w=10)
    b.selo(img, 1755, 1030, 0.62)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def textos():
    t = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
    nomes = {"1": "Nível 1: Fácil", "11": "Nível 2: Médio", "21": "Nível 3: Difícil (vale o dobro!)",
             "31": "Nível 4: Impossível", "final": "Quantos pontos você fez?"}
    linhas = [f"{mmss(t[k])} {v}" for k, v in nomes.items() if k in t]
    linhas[0] = "0:00" + linhas[0][linhas[0].index(" "):]   # o YouTube exige o 1º capítulo em 0:00
    caps = "\n".join(linhas)
    desc = f"""VOLTA AO MUNDO EM {bd.TOTAL} PERGUNTAS ✈️ Quiz de geografia do fácil ao impossível: capitais do mundo, bandeiras, estados do Brasil, rios, montanhas, oceanos e países. Cada nível é mais difícil, e do nível 3 em diante cada acerto vale o DOBRO! Qual é a capital da Austrália? Qual é a única bandeira que não é retangular? Qual estado tem o ponto mais a leste das Américas? Até onde você chega?

👇 Comenta quantos pontos você fez (máximo 60)!
👥 Joga com a família na TV: quem ganha?
🔔 Inscreva-se no Quiz Palito e ative o sininho: quiz novo toda semana!

⏱️ Capítulos
{caps}

Emojis e bandeiras: Noto Color Emoji (Google, licença SIL OFL 1.1).
🎵 Música: "Fluffing a Duck" Kevin MacLeod (incompetech.com) – CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

#geografia #quiz #bandeiras #capitais #quizpalito
"""
    tags = ["quiz de geografia", "volta ao mundo", "capitais do mundo", "quiz de bandeiras", "bandeiras do mundo",
            "geografia do brasil", "estados do brasil", "quiz de capitais", "teste de geografia", "países do mundo",
            "quiz", "quiz palito", "quiz em português", "quiz em família", "do fácil ao impossível"]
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
