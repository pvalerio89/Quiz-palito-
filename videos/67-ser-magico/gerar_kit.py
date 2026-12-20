"""Kit do YouTube do vídeo 67: thumbnail 1280x720 (reserva), título, descrição (com capítulos) e tags.

Uso: py -3 gerar_kit.py           (depois do render; lê tempos.json)
     py -3 gerar_kit.py --thumb   (só a thumbnail)
Miniatura principal: a tarefa do Google Flow gera com youtube/prompt-flow.txt; esta é a reserva.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_magico as bd
from build_magico import b, nd, op, W, H

OUT = os.path.join(HERE, "youtube")
TITULO = "QUAL SER MÁGICO VOCÊ É? 🦄🧜‍♀️ Unicórnio, sereia, fada ou princesa: escolha e descubra! | Quiz Palito"


def mmss(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def thumb():
    img = b.gradient((40, 110, 230), (15, 45, 150)).convert("RGBA")
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([150, 300, 1250, 1000], fill=140)
    img = Image.composite(Image.new("RGBA", (W, H), (200, 225, 255, 255)), img, glow.filter(ImageFilter.GaussianBlur(170)))
    d = ImageDraw.Draw(img)
    for k, (key, x) in enumerate(zip(bd.SER, (190, 460, 730, 1000))):
        d.rounded_rectangle([x - 125, 400, x + 125, 720], 40, fill=b.WHITE, outline=(90, 40, 130), width=8)
        op.colar(img, bd.emoji(bd.SER[key][1], 200), x, 545, 1.0)
        op.colar(img, bd.emoji(bd.SER[key][2], 80), x, 745, 1.0)
    b.text_outline(d, (40, 125), "QUAL SER MÁGICO", nd.fit(d, "QUAL SER MÁGICO", 130, 1180), b.WHITE, outline=(15, 15, 30), w=16, anchor="lm")
    b.text_outline(d, (40, 270), "VOCÊ É?", nd.fit(d, "VOCÊ É?", 180, 1180), b.YELLOW, outline=(15, 15, 30), w=18, anchor="lm")
    b.put_palito(img, "apontando", 1050, 1620, 1150)
    d = ImageDraw.Draw(img)
    d.polygon([(0, 960), (1250, 935), (1220, 1080), (0, 1080)], fill=(220, 35, 50))
    d.line([(0, 960), (1250, 935)], fill=b.WHITE, width=10)
    b.text_outline(d, (620, 1015), "ESCOLHA E DESCUBRA!", nd.fit(d, "ESCOLHA E DESCUBRA!", 100, 1150), b.WHITE, outline=(15, 15, 30), w=10)
    b.selo(img, 1755, 1030, 0.62)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, "thumbnail.jpg"), quality=92)


def textos():
    t = json.load(open(os.path.join(HERE, "tempos.json"), encoding="utf-8"))
    nomes = {"1": "Doces e comidinhas", "9": "Seu estilo", "18": "Bichinhos e natureza", "27": "Lugares e magia",
             "final": "Resultado: qual ser mágico você é?"}
    linhas = [f"{mmss(t[k])} {v}" for k, v in nomes.items() if k in t]
    linhas[0] = "0:00" + linhas[0][linhas[0].index(" "):]   # o YouTube exige o 1º capítulo em 0:00
    caps = "\n".join(linhas)
    desc = f"""QUAL SER MÁGICO VOCÊ É? 🦄🧜‍♀️🧚‍♀️👸 São {bd.TOTAL} escolhas divertidas: doces, estilo, bichinhos, lugares e magia. Em cada rodada, escolha uma cartinha e anote o símbolo dela (💖 💧 🍀 ⭐). No final, o símbolo que você mais anotou mostra se você é UNICÓRNIO, SEREIA, FADA ou PRINCESA!

👇 Comenta qual ser mágico você é!
👭 Chama a irmã, a prima e as amigas pra jogar junto e comparar o resultado!
🔔 Inscreva-se no Quiz Palito e ative o sininho: quiz novo toda semana!

⏱️ Capítulos
{caps}

Emojis: Noto Color Emoji (Google, licença SIL OFL 1.1).
🎵 Música: "Carefree" Kevin MacLeod (incompetech.com) – CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

#escolhaum #testedepersonalidade #unicornio #sereia #quizpalito
"""
    tags = ["qual ser mágico você é", "escolha um", "escolha e descubra", "teste de personalidade",
            "quiz para meninas", "unicórnio", "sereia", "fada", "princesa", "jogo das escolhas", "você prefere",
            "quiz", "quiz palito", "quiz em português"]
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
