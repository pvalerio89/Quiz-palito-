"""Kit do YouTube do vídeo 69: thumbnail 1280x720 (reserva), título, descrição (com capítulos) e tags.

Uso: py -3 gerar_kit.py           (depois do render; lê tempos.json)
     py -3 gerar_kit.py --thumb   (só a thumbnail)
Miniatura principal: a tarefa do Google Flow gera com youtube/prompt-flow.txt; esta é a reserva.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_duelo as bd
from build_duelo import b, nd, op, W, H

OUT = os.path.join(HERE, "youtube")
TITULO = "QUAL É MAIOR? 🆚 40 DUELOS que enganam até adulto: quantos você acerta? | Quiz Palito"


def mmss(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def thumb():
    img = b.gradient((40, 110, 230), (15, 45, 150)).convert("RGBA")
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([150, 300, 1250, 1000], fill=140)
    img = Image.composite(Image.new("RGBA", (W, H), (200, 225, 255, 255)), img, glow.filter(ImageFilter.GaussianBlur(170)))
    d = ImageDraw.Draw(img)
    # dois cartões gigantes: baleia-azul VS dinossauro
    for x0, nm, cor, em in ((60, "BALEIA-AZUL", bd.COR_L, "1f40b"), (680, "DINOSSAURO", bd.COR_R, "1f995")):
        d.rounded_rectangle([x0 + 10, 380, x0 + 540, 830], 50, fill=(0, 0, 0, 90))
        d.rounded_rectangle([x0, 365, x0 + 530, 815], 50, fill=(255, 253, 246), outline=cor, width=14)
        op.colar(img, bd.emoji(em, 290), x0 + 265, 545)
        d.text((x0 + 265, 755), nm, font=nd.fit(d, nm, 80, 480), fill=(25, 30, 70), anchor="mm")
    d.ellipse([560, 500, 740, 680], fill=b.WHITE)
    d.ellipse([572, 512, 728, 668], fill=(220, 35, 50))
    d.text((650, 594), "VS", font=b.font(b.F_BLACK, 90), fill=b.WHITE, anchor="mm")
    b.text_outline(d, (40, 120), "QUAL É", nd.fit(d, "QUAL É", 150, 1200), b.WHITE, outline=(15, 15, 30), w=16, anchor="lm")
    b.text_outline(d, (40, 265), "MAIOR? 40 DUELOS", nd.fit(d, "MAIOR? 40 DUELOS", 170, 1250), b.YELLOW, outline=(15, 15, 30), w=18, anchor="lm")
    b.put_palito(img, "apontando", 1050, 1620, 1150)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 960), (1250, 935), (1220, 1080), (0, 1080)], fill=(220, 35, 50))
    d.line([(0, 960), (1250, 935)], fill=b.WHITE, width=10)
    b.text_outline(d, (620, 1015), "VOCÊ CONSEGUE?", b.font(b.F_BLACK, 105), b.WHITE, outline=(15, 15, 30), w=10)
    b.selo(img, 1755, 1030, 0.62)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def textos():
    t = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
    nomes = {"1": "Parte 1: Animais", "11": "Parte 2: Brasil e mundo", "21": "Parte 3: Comida e casa",
             "31": "Parte 4: Espaço e história", "final": "Quantos duelos você acertou?"}
    linhas = [f"{mmss(t[k])} {v}" for k, v in nomes.items() if k in t]
    linhas[0] = "0:00" + linhas[0][linhas[0].index(" "):]   # o YouTube exige o 1º capítulo em 0:00
    caps = "\n".join(linhas)
    desc = f"""QUAL É MAIOR? 🆚 {bd.TOTAL} duelos de curiosidades: animais, Brasil e mundo, comida e coisas de casa, espaço e história. Quem é mais rápido, o falcão ou um carro de Fórmula 1? Qual tem mais água, a melancia ou o pepino? Cleópatra viveu mais perto das pirâmides ou do homem na Lua? Você tem poucos segundos para escolher o lado, e a resposta vem com os números de cada um. Quantos você acerta?

👇 Comenta quantos duelos você acertou!
👥 Chama a família pra jogar junto, dá pra ver na TV!
🔔 Inscreva-se no Quiz Palito e ative o sininho: quiz novo toda semana!

⏱️ Capítulos
{caps}

Emojis: Noto Color Emoji (Google, licença SIL OFL 1.1).
🎵 Música: "Sneaky Snitch" Kevin MacLeod (incompetech.com) – CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

#qualémaior #curiosidades #quiz #conhecimentosgerais #quizpalito
"""
    tags = ["qual é maior", "duelo de curiosidades", "quiz qual é maior", "curiosidades", "fatos curiosos",
            "curiosidades sobre animais", "curiosidades do mundo", "curiosidades do espaço", "quiz de curiosidades",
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
