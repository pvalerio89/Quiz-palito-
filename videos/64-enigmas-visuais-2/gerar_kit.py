"""Kit do YouTube do vídeo 64: thumbnail 1280x720 (reserva), título, descrição (com capítulos) e tags.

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
TITULO = "ENIGMAS VISUAIS 2 🔍 Agora MAIS DIFÍCIL! 30 pistas escondidas: você acha todas? | Quiz Palito"


def mmss(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def thumb():
    img = b.gradient((30, 100, 230), (15, 45, 150)).convert("RGBA")
    d = ImageDraw.Draw(img)
    f = b.font(b.F_BLACK, 150)
    d.text((60, 120), "QUEM SE VESTIU", font=f, fill=b.WHITE, anchor="lm", stroke_width=12, stroke_fill=(0, 0, 60))
    d.text((60, 270), "NO ESCURO?", font=f, fill=b.YELLOW, anchor="lm", stroke_width=12, stroke_fill=(0, 0, 60))
    r = bd.R[28]
    cn = ImageOps.fit(bd.cena_img(r), (1150, 647)).convert("RGBA")
    d.rounded_rectangle([50, 380, 1220, 1047], 30, fill=b.WHITE)
    img.alpha_composite(cn, (60, 390))
    for j, (x, t) in enumerate(r["nums"]):
        op.colar(img, bd.bolinha(j + 1, bd.NUM_COR, tam=100), 60 + 1150 * x, 390 + max(60, 647 * t - 40), 1.0)
    b.put_palito(img, "pensando", 820, 1610, 1100)
    op.colar(img, nd.emoji("\U0001F50E", 240), 1450, 520, 1.0)
    b.selo(img, 1755, 1030, 0.62)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def textos():
    t = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
    nomes = {"1": "Nível atento", "11": "Nível esperto", "21": "Nível mestre", "final": "Quantos você acertou?"}
    linhas = [f"{mmss(t[k])} {v}" for k, v in nomes.items() if k in t]
    linhas[0] = "0:00" + linhas[0][linhas[0].index(" "):]
    caps = "\n".join(linhas)
    desc = f"""ENIGMAS VISUAIS 2 🔍 Agora mais difícil! São {bd.TOTAL} cenas com 4 suspeitos e uma pista PEQUENA escondida, com pegadinha em cada uma: quem acabou de chegar do frio? Quem bebeu neste copo? Quem NÃO saiu na chuva? Você tem 8 segundos para achar a pista. 3 níveis: atento, esperto e mestre. Na resposta, a lupa mostra o detalhe!

👇 Comenta quantos enigmas você acertou!
👥 Chama a família e os amigos pra jogar junto, dá pra ver na TV!
🔔 Inscreva-se no Quiz Palito e ative o sininho: quiz novo toda semana!

⏱️ Capítulos
{caps}

🎵 Música: "Wallpaper" Kevin MacLeod (incompetech.com) – CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

#enigmas #enigmasvisuais #desafio #quiz #quizpalito
"""
    tags = ["enigmas visuais", "enigmas visuais 2", "enigmas", "enigmas difíceis", "enigmas para mentes afiadas",
            "teste de detetive", "desafio visual", "enigmas com resposta", "teste de observação", "ache a pista",
            "charadas", "quiz", "quiz palito", "quiz em português", "quiz em família"]
    open(os.path.join(OUT, "titulo.txt"), "w", encoding="utf-8").write(TITULO + "\n")
    open(os.path.join(OUT, "descricao.txt"), "w", encoding="utf-8").write(desc)
    open(os.path.join(OUT, "tags.txt"), "w", encoding="utf-8").write(", ".join(tags) + "\n")
    print(caps)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    thumb()
    if "--thumb" not in sys.argv:
        textos()
