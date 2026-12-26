"""Kit do YouTube do vídeo 70: thumbnail 1280x720 (reserva), título, descrição (com capítulos) e tags.

Uso: py -3 gerar_kit.py           (depois do render; lê tempos.json)
     py -3 gerar_kit.py --thumb   (só a thumbnail)
Miniatura principal: a tarefa do Google Flow gera com youtube/prompt-flow.txt; esta é a reserva.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_anonovo as bd
from build_anonovo import b, nd, op, W, H

OUT = os.path.join(HERE, "youtube")
TITULO = "QUIZ DE ANO NOVO 🎆 40 Perguntas até a virada: quantas você acerta? | Quiz Palito"


def mmss(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def thumb():
    img = b.gradient((40, 110, 230), (15, 45, 150)).convert("RGBA")
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([150, 300, 1250, 1000], fill=140)
    img = Image.composite(Image.new("RGBA", (W, H), (200, 225, 255, 255)), img, glow.filter(ImageFilter.GaussianBlur(170)))
    d = ImageDraw.Draw(img)
    for j, (x, y) in enumerate(((330, 560), (900, 520), (620, 760))):
        bd.fogo(d, x, y, 0.45, bd.CORES_FOGO[j * 2], raio=260, raios=22)
    cx, cy, rr = 620, 600, 230                       # relógio gigante quase meia-noite
    d.ellipse([cx - rr - 20, cy - rr - 20, cx + rr + 20, cy + rr + 20], fill=bd.OURO)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(250, 246, 232))
    import math
    for h in range(12):
        a = math.radians(h * 30 - 90)
        d.line([(cx + math.cos(a) * (rr - 40), cy + math.sin(a) * (rr - 40)), (cx + math.cos(a) * (rr - 10), cy + math.sin(a) * (rr - 10))],
               fill=(40, 20, 70), width=12 if h % 3 == 0 else 6)
    d.text((cx, cy - rr + 75), "12", font=b.font(b.F_BLACK, 70), fill=(200, 30, 50), anchor="mm")
    for ang, l, w in ((-96, rr - 60, 18), (-80, rr - 110, 22)):
        a = math.radians(ang)
        d.line([(cx, cy), (cx + math.cos(a) * l, cy + math.sin(a) * l)], fill=(40, 20, 70), width=w)
    d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=(200, 30, 50))
    b.text_outline(d, (40, 120), "QUIZ DE", nd.fit(d, "QUIZ DE", 150, 1200), b.WHITE, outline=(15, 15, 30), w=16, anchor="lm")
    b.text_outline(d, (40, 265), "ANO NOVO: 40", nd.fit(d, "ANO NOVO: 40", 180, 1250), b.YELLOW, outline=(15, 15, 30), w=18, anchor="lm")
    b.put_palito(img, "apontando", 1050, 1620, 1150)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 960), (1250, 935), (1220, 1080), (0, 1080)], fill=(220, 35, 50))
    d.line([(0, 960), (1250, 935)], fill=b.WHITE, width=10)
    b.text_outline(d, (620, 1015), "VOCÊ CONSEGUE?", b.font(b.F_BLACK, 105), b.WHITE, outline=(15, 15, 30), w=10)
    b.selo(img, 1755, 1030, 0.62)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def textos():
    t = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
    nomes = {"1": "Parte 1: Tradições de Ano Novo", "11": "Parte 2: Calendário e tempo", "21": "Parte 3: Fogos e festa",
             "31": "Parte 4: O mundo na virada", "final": "Quantas você acertou?"}
    linhas = [f"{mmss(t[k])} {v}" for k, v in nomes.items() if k in t]
    linhas[0] = "0:00" + linhas[0][linhas[0].index(" "):]   # o YouTube exige o 1º capítulo em 0:00
    caps = "\n".join(linhas)
    desc = f"""QUIZ DE ANO NOVO 🎆 {bd.TOTAL} perguntas de Réveillon até a virada: tradições do Brasil e do mundo, calendário, fogos de artifício e os fusos horários. Por que se pula sete ondas? Quantas uvas se come na Espanha? Qual cor de fogo é a mais difícil de fazer? Qual país chega primeiro no ano novo? Você tem poucos segundos antes do relógio bater meia-noite. Quantas você acerta?

👇 Comenta quantas você acertou!
👥 Chama a família pra jogar junto na ceia, dá pra ver na TV!
🔔 Inscreva-se no Quiz Palito e ative o sininho: quiz novo toda semana!

⏱️ Capítulos
{caps}

Emojis: Noto Color Emoji (Google, licença SIL OFL 1.1).
🎵 Música: "Wallpaper" Kevin MacLeod (incompetech.com) – CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

#anonovo #reveillon #quiz #curiosidades #quizpalito
"""
    tags = ["quiz de ano novo", "quiz de réveillon", "ano novo", "réveillon", "tradições de ano novo",
            "simpatias de ano novo", "curiosidades de ano novo", "quiz 2027", "fogos de artifício", "curiosidades",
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
