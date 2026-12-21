"""Kit do YouTube do vídeo 68: thumbnail 1280x720 (reserva), título, descrição (com capítulos) e tags.

Uso: py -3 gerar_kit.py           (depois do render; lê tempos.json)
     py -3 gerar_kit.py --thumb   (só a thumbnail)
Miniatura principal: a tarefa do Google Flow gera com youtube/prompt-flow.txt; esta é a reserva.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_verdade as bd
from build_verdade import b, nd, op, W, H

OUT = os.path.join(HERE, "youtube")
TITULO = "VERDADE OU MENTIRA? ✅❌ 40 frases que parecem mentira: quantas você acerta? | Quiz Palito"


def mmss(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def thumb():
    img = b.gradient((40, 110, 230), (15, 45, 150)).convert("RGBA")
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([150, 300, 1250, 1000], fill=140)
    img = Image.composite(Image.new("RGBA", (W, H), (200, 225, 255, 255)), img, glow.filter(ImageFilter.GaussianBlur(170)))
    d = ImageDraw.Draw(img)
    # dois cartões gigantes: VERDADE e MENTIRA
    for x0, txt, cor, em in ((70, "VERDADE", bd.VERDE, "\u2705"), (650, "MENTIRA", bd.VERMELHO, "\u274C")):
        d.rounded_rectangle([x0 + 10, 380, x0 + 560, 830], 50, fill=(0, 0, 0, 90))
        d.rounded_rectangle([x0, 365, x0 + 550, 815], 50, fill=cor, outline=b.WHITE, width=12)
        sys.path.insert(0, HERE)
        bd.card(em)
        import itens
        op.colar(img, bd.emoji(itens.nome(em), 230), x0 + 275, 520)
        d.text((x0 + 275, 720), txt, font=nd.fit(d, txt, 110, 500), fill=b.WHITE, anchor="mm")
    b.text_outline(d, (40, 120), "VERDADE OU", nd.fit(d, "VERDADE OU", 150, 1200), b.WHITE, outline=(15, 15, 30), w=16, anchor="lm")
    b.text_outline(d, (40, 265), "MENTIRA?", nd.fit(d, "MENTIRA?", 180, 1200), b.YELLOW, outline=(15, 15, 30), w=18, anchor="lm")
    b.put_palito(img, "apontando", 1050, 1620, 1150)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 960), (1250, 935), (1220, 1080), (0, 1080)], fill=(220, 35, 50))
    d.line([(0, 960), (1250, 935)], fill=b.WHITE, width=10)
    b.text_outline(d, (620, 1015), "VOCÊ CONSEGUE?", b.font(b.F_BLACK, 105), b.WHITE, outline=(15, 15, 30), w=10)
    b.selo(img, 1755, 1030, 0.62)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def textos():
    t = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
    nomes = {"1": "Parte 1: Animais", "11": "Parte 2: Corpo humano", "21": "Parte 3: Mundo e Brasil",
             "31": "Parte 4: Espaço e ciência", "final": "Quantos pontos você fez?"}
    linhas = [f"{mmss(t[k])} {v}" for k, v in nomes.items() if k in t]
    linhas[0] = "0:00" + linhas[0][linhas[0].index(" "):]   # o YouTube exige o 1º capítulo em 0:00
    caps = "\n".join(linhas)
    desc = f"""VERDADE OU MENTIRA? ✅❌ {bd.TOTAL} frases sobre animais, corpo humano, o mundo, o Brasil e o espaço. Algumas parecem mentira e são verdade, outras todo mundo acredita e são mito! Você tem poucos segundos para decidir: verdade ou mentira? No fim de cada frase vem a resposta com uma explicação rápida. Quantas você acerta?

👇 Comenta quantos pontos você fez!
👥 Chama a família pra jogar junto, dá pra ver na TV!
🔔 Inscreva-se no Quiz Palito e ative o sininho: quiz novo toda semana!

⏱️ Capítulos
{caps}

Emojis: Noto Color Emoji (Google, licença SIL OFL 1.1).
🎵 Música: "Fluffing a Duck" Kevin MacLeod (incompetech.com) – CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

#verdadeoumentira #curiosidades #quiz #mitoouverdade #quizpalito
"""
    tags = ["verdade ou mentira", "mito ou verdade", "quiz verdade ou mentira", "curiosidades", "fatos curiosos",
            "curiosidades sobre animais", "curiosidades do corpo humano", "curiosidades do espaço", "quiz de curiosidades",
            "quiz", "quiz palito", "quiz em português", "quiz em família", "teste de conhecimentos gerais"]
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
