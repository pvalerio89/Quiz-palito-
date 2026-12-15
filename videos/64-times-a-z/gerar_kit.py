"""Kit do YouTube do vídeo 64: thumbnail 1280x720 (reserva), título, descrição (com capítulos) e tags.

Uso: py -3 gerar_kit.py           (depois do render; lê tempos.json)
     py -3 gerar_kit.py --thumb   (só a thumbnail)
Miniatura principal: Google Flow com youtube/prompt-flow.txt; esta é a reserva.
"""
import json, os, sys
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_letras as bd
from build_letras import b, op, W, H

OUT = os.path.join(HERE, "youtube")
TITULO = "Fale um TIME para cada LETRA de A a Z ⚽ 10 segundos por letra: você trava no K? | Quiz Palito"


def mmss(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def thumb():
    img = b.gradient((40, 110, 230), (15, 45, 150)).convert("RGBA")
    d = ImageDraw.Draw(img)
    b.text_outline(d, (700, 120), "UM TIME PARA", b.font(b.F_BLACK, 130), b.WHITE, w=12)
    b.text_outline(d, (700, 260), "CADA LETRA!", b.font(b.F_BLACK, 150), b.YELLOW, w=14)
    for i, (l, cor) in enumerate(zip("ABKZ", bd.CORES_LETRA)):
        x = 150 + i * 330
        d.rounded_rectangle([x - 140, 380, x + 140, 660], 40, fill=b.WHITE, outline=b.NAVY, width=10)
        d.text((x, 525), l, font=b.font(b.F_BLACK, 240), fill=cor, anchor="mm", stroke_width=10, stroke_fill=b.NAVY)
    d.rectangle([0, 890, W, 1080], fill=b.YELLOW)
    d.text((700, 985), "VOCÊ CONSEGUE?", font=b.font(b.F_BLACK, 130), fill=b.NAVY, anchor="mm")
    b.put_palito(img, "apontando", 900, 1660, 1080)
    b.selo(img, 1755, 60, 0.62)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def textos():
    t = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
    nomes = {"A": "Letras A a H", "I": "Letras I a Q", "R": "Letras R a W", "X": "X, Y e Z: as mais difíceis",
             "final": "Em qual letra você travou?"}
    linhas = [f"{mmss(t[k])} {v}" for k, v in nomes.items() if k in t]
    linhas[0] = "0:00" + linhas[0][linhas[0].index(" "):]
    caps = "\n".join(linhas)
    desc = f"""Fale um TIME DE FUTEBOL para cada LETRA de A a Z! ⚽ Aparece a letra, você tem 10 segundos para falar um time com ela, e depois o Palito mostra 3 times que valiam. Do Atlético ao Zenit, passando pelas letras difíceis: K, Q, W, X, Y e Z. Times do Brasil e do mundo!

👇 Comenta em qual letra você travou!
👥 Chama a família e os amigos pra jogar junto, dá pra ver na TV!
🔔 Inscreva-se no Quiz Palito e ative o sininho: quiz novo toda semana!

⏱️ Capítulos
{caps}

🎵 Música: "Fluffing a Duck" Kevin MacLeod (incompetech.com) – CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

#futebol #quizdefutebol #timesdefutebol #quiz #quizpalito
"""
    tags = ["times de A a Z", "alfabeto dos times", "um time para cada letra", "times de futebol", "quiz de futebol",
            "desafio de futebol", "adivinhe o time", "escudos de times", "futebol brasileiro", "stop de futebol",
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
