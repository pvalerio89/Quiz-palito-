"""Short "O PAÍS MISTERIOSO" (pistas-1), do vídeo 74 (videos/74-pais-em-pistas).

Mesmo estilo MESA DE DETETIVE do longo: parede escura, quadro de cortiça com moldura de madeira, a polaroide do caso
("?" enquanto é mistério, a bandeira e o nome quando resolve, carimbo RESOLVIDO embaixo da foto, nunca por cima),
2 pistas em papéis presos com tachinha que aparecem junto com a voz, e a LUPA que conta o tempo. Sem alternativas.
Sem abertura: a 1ª imagem já é o caso. Transição SPLASH. Voz nova (automacao/voz.py).
Termina na última resposta (sem despedida, 28/12).
Uso: py -3 build_short.py            (gera vozes que faltam e monta o Short)
     py -3 build_short.py --previa   (prancha com quadros para conferir)
"""
import json, math, os, random, sys, tempfile
from PIL import Image, ImageDraw

QP = next(p for p in [os.path.dirname(os.path.abspath(__file__))] + [os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k)) for k in range(1, 6)] if os.path.basename(p) == "Quiz Palito")  # pasta raiz do projeto
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import short_base as s
from short_base import b, W, H, FPS
sys.path.insert(0, os.path.join(QP, "videos", "modelo-opcoes"))
import engaja as eg
sys.path.insert(0, os.path.join(QP, "automacao"))
from voz import falar
V74 = os.path.join(QP, "videos", "74-pais-em-pistas")
sys.path.insert(0, V74)
import build_pistas as bp

A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "short-pistas-1.mp4")
R74 = {r["n"]: r for r in bp.R}
CHAMADA = "QUASE NINGUÉM ACERTA A ÚLTIMA!"   # s.CHAMADAS; diferente dos últimos 3 Shorts
MUSICA = os.path.join(QP, "musicas", "Fluffing a Duck.mp3")
# (caso do longo, pistas usadas, fala de cada pista, fala da resposta)
CASOS = [
    (14, ["LÁ SE FALA INGLÊS E FRANCÊS", "TEM UMA FOLHA VERMELHA NA BANDEIRA"],
     ["Quase ninguém acerta a última! Caso um: lá se fala inglês e francês.", "E tem uma folha vermelha na bandeira!"],
     "O Canadá!"),
    (22, ["TEM MAIS OVELHAS DO QUE PESSOAS", "É TERRA DOS MAORIS E DO PÁSSARO KIWI"],
     ["Caso dois: tem mais ovelhas do que pessoas.", "E é a terra do pássaro kiwi!"],
     "A Nova Zelândia!"),
    (33, ["A BANDEIRA NÃO É UM RETÂNGULO", "TEM O MONTE EVEREST"],
     ["Caso três: a bandeira não é um retângulo.", "E tem o Monte Everest!"],
     "O Nepal!"),
    (32, ["NÃO TEM MAR, MAS TEM MARINHA", "TEM O MAIOR DESERTO DE SAL DO MUNDO"],
     ["Último caso: não tem mar, mas tem marinha!", "E tem o maior deserto de sal do mundo."],
     "A Bolívia! A marinha navega no lago Titicaca."),
]
COUNT = [3, 3, 4, 4]
NIVEL = {1: "FÁCIL", 2: "MÉDIO", 3: "DIFÍCIL", 4: "IMPOSSÍVEL"}
PAREDE = ((30, 48, 90), (12, 20, 45))
QUADRO = (30, 420, 1050, 1560)
FOTO = (350, 480, 730, 860)
NOTA_Y = (1075, 1355)
NOTA_H = 250
LUPA = (230, 1700, 110)
_cache = {}


def textos():
    t = {}
    for k, (_, _, fq, fr) in enumerate(CASOS):
        for j, f in enumerate(fq):
            t[f"q{k + 1}_{j + 1}"] = f
        t[f"a{k + 1}"] = fr
    return t


def vozes():
    os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
    for k, txt in textos().items():
        if not os.path.exists(A(f"{k}.mp3")):
            falar(txt, A(f"{k}.mp3"))
            print("voz", k, "-", txt, flush=True)


def parede():
    if "parede" not in _cache:
        img = b.gradient(*PAREDE).convert("RGBA").resize((W, H))
        d = ImageDraw.Draw(img)
        for x in range(0, W, 64):
            d.line([(x, 0), (x, H)], fill=(255, 255, 255, 10), width=22)
        x0, y0, x1, y1 = QUADRO
        d.rounded_rectangle([x0 + 12, y0 + 16, x1 + 12, y1 + 16], 16, fill=(0, 0, 0, 110))
        d.rounded_rectangle([x0, y0, x1, y1], 16, fill=bp.MADEIRA, outline=(70, 40, 20), width=4)
        cort = Image.new("RGBA", (x1 - x0 - 40, y1 - y0 - 40), (196, 150, 98, 255))
        dc = ImageDraw.Draw(cort)
        rnd = random.Random(7)
        for _ in range(7000):
            px, py = rnd.randrange(cort.width), rnd.randrange(cort.height)
            c = rnd.choice(((160, 115, 70), (215, 175, 120), (140, 95, 55), (225, 190, 140)))
            rr = rnd.choice((1, 1, 2, 3))
            dc.ellipse([px, py, px + rr, py + rr], fill=c)
        img.alpha_composite(cort, (x0 + 20, y0 + 20))
        _cache["parede"] = img
    return _cache["parede"]


def nota(k, j, aberta):
    key = ("nota", k, j, aberta)
    if key not in _cache:
        w, h = 900, NOTA_H
        im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle([30, 32, 30 + w, 32 + h], fill=(0, 0, 0, 80))
        d.rectangle([20, 20, 20 + w, 20 + h], fill=bp.PAPEL if aberta else (205, 200, 180))
        for yy in range(90, 20 + h, 56):
            d.line([(30, yy), (10 + w, yy)], fill=(170, 200, 230) if aberta else (175, 170, 150), width=2)
        d.line([(90, 20), (90, 20 + h)], fill=(235, 150, 150), width=3)
        d.text((110, 54), "ÚLTIMA PISTA" if j == 1 else "PISTA 1", font=b.font(b.F_BLACK, 36), fill=bp.VERMELHO, anchor="lm")
        if aberta:
            txt, maxw = CASOS[k][1][j], w - 130
            for tam in (70, 64, 58, 52, 48, 44):
                f = b.font(b.F_BLACK, tam)
                ls = bp.nd.wrap(d, txt, f, maxw)
                if len(ls) <= 2 and all(d.textlength(x, font=f) <= maxw for x in ls):
                    break
            lh = int(f.size * 1.15)
            y = 20 + h / 2 + 16 - lh * (len(ls) - 1) / 2
            for ln in ls:
                d.text((110 + maxw / 2, y), ln, font=f, fill=bp.NAVY, anchor="mm")
                y += lh
        else:
            d.text((20 + w / 2, 20 + h / 2 + 22), "? ? ?", font=b.font(b.F_BLACK, 96), fill=(150, 145, 125), anchor="mm")
        _cache[key] = im.rotate((-1.4, 1.1)[j], expand=True, resample=Image.BICUBIC)
    return _cache[key]


def base(k, titulo, cor, abertas, t_abre, resolvido, t):
    r = R74[CASOS[k][0]]
    img = parede().copy()
    d = ImageDraw.Draw(img)
    b.selo(img, 540, 150, 1.0)
    s.texto(d, (540, 265), titulo, 66, cor, max_w=1000)
    s.pilula(d, 540, 365, f"CASO {k + 1}: {NIVEL[r['parte']]}", bp.NIVEL_COR[r["parte"]], size=40, pad=30, h=70)
    fx0, fy0, fx1, fy1 = FOTO
    cx = (fx0 + fx1) / 2
    for j in range(2):
        d.line([(cx, fy0), (540, NOTA_Y[j] - NOTA_H / 2 + 8)], fill=(190, 25, 35), width=5)
    d.rectangle([fx0 + 10, fy0 + 12, fx1 + 10, fy1 + 82], fill=(0, 0, 0, 80))
    d.rectangle([fx0 - 20, fy0 - 20, fx1 + 20, fy1 + 70], fill=b.WHITE)
    if resolvido:
        d.rectangle([fx0, fy0, fx1, fy1], fill=(235, 240, 250))
        e = bp.emoji(r["emoji"], 320)
        img.alpha_composite(e, (int(cx - e.width / 2), int((fy0 + fy1) / 2 - e.height / 2)))
        d.text((cx, fy1 + 36), r["pais"], font=bp.nd.fit(d, r["pais"], 46, fx1 - fx0), fill=bp.NAVY, anchor="mm")
        u = min(1.0, t / 0.25)
        sc = 1.3 - 0.3 * u
        c = Image.new("RGBA", (250, 84), (0, 0, 0, 0))
        dc = ImageDraw.Draw(c)
        dc.rounded_rectangle([5, 5, 245, 79], 14, outline=bp.VERMELHO, width=7)
        dc.text((125, 44), "RESOLVIDO", font=b.font(b.F_BLACK, 44), fill=bp.VERMELHO, anchor="mm")
        c = c.rotate(-8, expand=True, resample=Image.BICUBIC)
        c = c.resize((int(c.width * sc), int(c.height * sc)))
        c.putalpha(c.getchannel("A").point(lambda v: int(v * u)))
        img.alpha_composite(c, (int(890 - c.width / 2), int(800 - c.height / 2)))
    else:
        d.rectangle([fx0, fy0, fx1, fy1], fill=(40, 45, 60))
        d.text((cx, (fy0 + fy1) / 2), "?", font=b.font(b.F_BLACK, 260), fill=(255, 210, 60), anchor="mm",
               stroke_width=8, stroke_fill=(15, 15, 25))
        d.text((cx, fy1 + 36), "PAÍS MISTERIOSO", font=bp.nd.fit(d, "PAÍS MISTERIOSO", 42, fx1 - fx0), fill=bp.NAVY, anchor="mm")
    bp.tachinha(d, int(cx), fy0 - 6)
    for j in range(2):
        nt = nota(k, j, j < abertas)
        sc = 1.0
        if j < abertas and t_abre and t_abre[j] is not None and t_abre[j] < 0.35:
            sc = max(0.05, eg.pula(t_abre[j] / 0.35))
        bp.op.colar(img, nt, 560, NOTA_Y[j] + 10, sc)
        bp.tachinha(ImageDraw.Draw(img), 540, int(NOTA_Y[j] - NOTA_H / 2 + 8), (40, 110, 210) if j else bp.VERMELHO)
    return img


def lupa(img, frac, count, resolvido=False):
    cx, cy, rr = LUPA
    d = ImageDraw.Draw(img)
    a = math.radians(45)
    d.line([(cx + (rr + 10) * math.cos(a), cy + (rr + 10) * math.sin(a)),
            (cx + (rr + 120) * math.cos(a), cy + (rr + 120) * math.sin(a))], fill=bp.MADEIRA, width=36)
    d.ellipse([cx - rr - 24, cy - rr - 24, cx + rr + 24, cy + rr + 24], fill=(50, 50, 60), outline=b.WHITE, width=5)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(190, 245, 200) if resolvido else (190, 225, 245))
    if frac > 0.002:
        d.arc([cx - rr - 12, cy - rr - 12, cx + rr + 12, cy + rr + 12], -90, -90 + 360 * frac,
              fill=(255, 200, 50) if frac >= 0.3 else b.RED, width=16)
    if resolvido:
        d.text((cx, cy + 4), "✓", font=b.font(b.F_BLACK, 140), fill=bp.VERDE, anchor="mm")
    else:
        d.text((cx, cy + 4), str(math.ceil(frac * count)), font=b.font(b.F_BLACK, 130),
               fill=bp.NAVY if frac >= 0.3 else b.RED, anchor="mm", stroke_width=4, stroke_fill=b.WHITE)


def tempos(k):
    ini, t = [], 0.05
    for j in range(2):
        ini.append(t)
        t += s.duracao(A(f"q{k + 1}_{j + 1}.mp3")) + 0.25
    return ini, t


def pergunta_frames(k):
    ini, fala = tempos(k)
    count = COUNT[k]
    titulo = CHAMADA if k == 0 else "O PAÍS MISTERIOSO"
    for n in range(int((fala + count) * FPS)):
        t = n / FPS
        frac = 1.0 if t < fala else max(0.0, 1 - (t - fala) / count)
        ab = sum(1 for x in ini if t >= x) if (k > 0 or n > 0) else 1        # 1º quadro = capa limpa com a 1ª pista
        img = base(k, titulo, b.YELLOW if k == 0 else b.WHITE, ab, [t - x if t >= x else None for x in ini] if n else None,
                   False, t)
        lupa(img, frac, count)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("apontando", 12)
        b.put_palito(img, pose, 330, 870, 1890, int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(k, dur):
    for n in range(int(dur * FPS)):
        t = n / FPS
        img = base(k, CASOS[k][3].split("!")[0].upper() + "!", (90, 255, 140), 2, None, True, t)
        lupa(img, 0.0, 1, True)
        b.put_palito(img, "comemorando", 330, 870, 1890, -int(abs(18 * math.sin(t * 7))))
        if t < 0.15:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(110 * (1 - t / 0.15)))))
        yield img.convert("RGB")


def previa():
    vozes()
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    ims = []
    for k in range(4):
        pf = list(pergunta_frames(k))
        ims += [pf[0] if k == 0 else pf[int((tempos(k)[1] + 1) * FPS)], list(resposta_frames(k, 1.0))[-1]]
    sheet = Image.new("RGB", (len(ims) * 370, 640), (25, 25, 25))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((360, 640)), (i * 370, 0))
    sheet.save(os.path.join(out, "prancha.jpg"), quality=85)
    print(out)


def main():
    vozes()
    tmp = tempfile.mkdtemp(prefix="short_pistas_")
    sfx = b.make_sfx(tmp)
    video = os.path.join(tmp, "video.mp4")
    tl = s.Timeline(video)
    ultimo = None
    for k in range(4):
        ini, fala = tempos(k)
        if ultimo is None:
            tl.sound(sfx["whoosh"], vol=0.6)
        else:
            s.transicao(tl, sfx, ultimo, next(pergunta_frames(k)), n=k + 1, total=4)
        for j, x in enumerate(ini):
            tl.sound(A(f"q{k + 1}_{j + 1}.mp3"), at=tl.t + x + 0.05, voz=True)
        for n in range(COUNT[k]):
            tl.sound(sfx["tick"], at=tl.t + fala + n, vol=0.8)
        for f in pergunta_frames(k):
            tl.frame(f)
        a = A(f"a{k + 1}.mp3")
        tl.sound(sfx["ding"], vol=0.8)
        tl.sound(a, at=tl.t + 0.15, voz=True)
        for f in resposta_frames(k, s.duracao(a) + 0.9):
            tl.frame(f)
            ultimo = f
    # 28/12: termina na última resposta, sem tela de despedida
    tl.close()
    s.mixar(tl, video, MUSICA, SAIDA)
    print(f"OK {SAIDA} ({tl.t:.1f}s)")


if __name__ == "__main__":
    vozes() if "--vozes" in sys.argv else (previa() if "--previa" in sys.argv else main())
