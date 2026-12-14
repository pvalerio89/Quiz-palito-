"""Kit do YouTube do vídeo 63: thumbnail 1280x720 (reserva), título, descrição (com capítulos) e tags.

Uso: py -3 gerar_kit.py           (depois do render; lê tempos.json)
     py -3 gerar_kit.py --thumb   (só a thumbnail)
Miniatura principal: Google Flow com youtube/prompt-flow.txt; esta é a reserva.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_enigmas as bd
from build_enigmas import b, nd, op, W, H

OUT = os.path.join(HERE, "youtube")
TITULO = "ENIGMAS VISUAIS 🔍 30 desafios: quem está colando? Só detetive de verdade acerta todos! | Quiz Palito"


def mmss(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def thumb():
    img = b.gradient((40, 110, 230), (15, 45, 150)).convert("RGBA")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 190], fill=(215, 25, 30))
    f = b.font(b.F_BLACK, 130)
    d.text((70, 95), "QUEM ESTÁ ", font=f, fill=b.WHITE, anchor="lm", stroke_width=10, stroke_fill=(60, 0, 0))
    x = 70 + d.textlength("QUEM ESTÁ ", font=f)
    d.text((x, 95), "COLANDO?", font=f, fill=b.YELLOW, anchor="lm", stroke_width=10, stroke_fill=(60, 0, 0))
    cn = ImageOps.fit(bd.cena(bd.R[10]), (1250, 703))
    d.rounded_rectangle([50, 250, 1320, 973], 30, fill=b.WHITE)
    img.alpha_composite(cn, (60, 260))
    for j in range(4):
        op.colar(img, bd.bolinha(j + 1, b.RED, tam=110), 60 + 1250 * (0.125 + 0.25 * j), 260 + 703 * 0.16, 1.0)
    b.put_palito(img, "pensando", 900, 1640, 1100)
    op.colar(img, nd.emoji("\U0001F50D", 260), 1450, 470, 1.0)
    b.selo(img, 1755, 1030, 0.62)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def textos():
    t = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
    nomes = {"1": "Nível fácil", "11": "Nível médio", "21": "Nível difícil", "final": "Quantos você acertou?"}
    linhas = [f"{mmss(t[k])} {v}" for k, v in nomes.items() if k in t]
    linhas[0] = "0:00" + linhas[0][linhas[0].index(" "):]
    caps = "\n".join(linhas)
    desc = f"""ENIGMAS VISUAIS 🔍 São {bd.TOTAL} cenas com 4 suspeitos e uma pista escondida: quem está colando na prova? Quem comeu o bolo? Quem quebrou a janela? Você tem 10 segundos para achar a pista em cada enigma. São 3 níveis: fácil, médio e difícil. Será que você é um bom detetive?

👇 Comenta quantos enigmas você acertou!
👥 Chama a família e os amigos pra jogar junto, dá pra ver na TV!
🔔 Inscreva-se no Quiz Palito e ative o sininho: quiz novo toda semana!

⏱️ Capítulos
{caps}

🎵 Música: "Sneaky Snitch" Kevin MacLeod (incompetech.com) – CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

#enigmas #enigmasvisuais #desafio #quiz #quizpalito
"""
    tags = ["enigmas visuais", "enigmas", "enigmas para mentes afiadas", "quem está colando", "teste de detetive",
            "desafio visual", "enigmas com resposta", "quiz de lógica", "teste de observação", "charadas",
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
