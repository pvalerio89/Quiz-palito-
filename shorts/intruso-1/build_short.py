"""Short "ACHE O INTRUSO" (intruso-1), do vídeo 75 (videos/75-ache-o-intruso).

Mesmo estilo LOUSA DE ESCOLA do longo: lousa com moldura de madeira, tudo escrito a giz, 4 cartões de papel com fita
(aqui em grade 2x2 para caber no celular), letra A/B/C/D em giz e o relógio de giz sendo apagado. Na resposta o
intruso ganha o círculo de giz vermelho e a regra aparece escrita embaixo (nada por cima dos cartões).
Sem abertura: a 1ª imagem já é a rodada. Transição SPLASH. Voz nova (automacao/voz.py).
Termina na última resposta (sem despedida, 28/12).
Uso: py -3 build_short.py            (gera vozes que faltam e monta o Short)
     py -3 build_short.py --previa   (prancha com quadros para conferir)
"""
import math, os, random, sys, tempfile
from PIL import Image, ImageChops, ImageDraw, ImageFilter

QP = next(p for p in [os.path.dirname(os.path.abspath(__file__))] + [os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k)) for k in range(1, 6)] if os.path.basename(p) == "Quiz Palito")  # pasta raiz do projeto
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import short_base as s
from short_base import b, W, H, FPS
sys.path.insert(0, os.path.join(QP, "automacao"))
from voz import falar
V75 = os.path.join(QP, "videos", "75-ache-o-intruso")
sys.path.insert(0, V75)
import build_intruso as bi
eg = bi.eg

A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "short-intruso-1.mp4")
R75 = {r["n"]: r for r in bi.R}
CHAMADA = "A 3ª ENGANA TODO MUNDO!"   # s.CHAMADAS; diferente dos últimos 3 Shorts
MUSICA = os.path.join(QP, "musicas", "Sneaky Snitch.mp3")
PERG = [11, 15, 27, 34]                 # Sydney, sapo, alface (pegadinha), bandeira da França
COUNT = [3, 3, 4, 4]
FALA_Q = ["A terceira engana todo mundo! Qual não é capital de país?",
          "Qual desses não é réptil?",
          "Agora sem tema: qual é o intruso?",
          "Última! Olha as bandeiras: qual é a intrusa?"]
FALA_R = ["Sydney! A capital da Austrália é Camberra.", "O sapo! Ele é anfíbio.",
          "A alface! Tomate e pepino também são frutos.", "A França! As outras bandeiras têm verde."]
GRADE = [(290, 770), (790, 770), (290, 1260), (790, 1260)]   # centro de cada cartão
SC = 1.05
RELOGIO = (200, 1730, 100)
_cache = {}


def textos():
    t = {}
    for k in range(4):
        t[f"q{k + 1}"] = FALA_Q[k]
        t[f"a{k + 1}"] = FALA_R[k]
    return t


def vozes():
    os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
    for k, txt in textos().items():
        if not os.path.exists(A(f"{k}.mp3")):
            falar(txt, A(f"{k}.mp3"))
            print("voz", k, "-", txt, flush=True)


def lousa(p):
    key = ("lousa", p)
    if key not in _cache:
        img = b.gradient(*bi.LOUSA[p]).convert("RGBA").resize((W, H))
        rnd = random.Random(p)
        m = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dm = ImageDraw.Draw(m)
        for _ in range(30):
            x, y = rnd.randrange(W), rnd.randrange(H)
            dm.rounded_rectangle([x, y, x + rnd.randrange(150, 380), y + rnd.randrange(50, 110)], 40,
                                 fill=(255, 255, 255, rnd.randrange(6, 14)))
        img.alpha_composite(m.filter(ImageFilter.GaussianBlur(18)))
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, W, 20], fill=bi.MAD)
        d.rectangle([0, 0, 20, H], fill=bi.MAD)
        d.rectangle([W - 20, 0, W, H], fill=bi.MAD)
        d.rectangle([0, 1880, W, H], fill=bi.MAD)
        d.rounded_rectangle([600, 1860, 690, 1880], 8, fill=(250, 250, 245))
        d.rounded_rectangle([720, 1860, 810, 1880], 8, fill=(255, 230, 120))
        _cache[key] = img
    return _cache[key]


def base(k, titulo, cor):
    r = R75[PERG[k]]
    img = lousa(r["parte"]).copy()
    b.selo(img, 540, 120, 0.9)
    bi.giz(img, (540, 225), titulo, 62, cor, maxw=980)
    bi.giz(img, (540, 310), f"RODADA {k + 1}: {r['parte_nome']}", 44, bi.NIVEL_COR[r["parte"]], maxw=900)
    bi.giz(img, (540, 445), r["pergunta"], 74, bi.GIZ_AM if r["parte"] >= 3 else bi.GIZ, maxw=1000)
    return img


def cartoes(img, r, t, estados=None):
    rot = (-2.0, 1.5, -1.0, 2.2)
    for i in range(4):
        st = estados[i] if estados else None
        u = 1.0 if estados or t >= 0.9 or t < 0 else max(0.0, min(1.0, eg.pula(max(0.0, (t - 0.12 * i) / 0.35))))
        c = bi.cartao(r, i, st).rotate(rot[i], expand=True, resample=Image.BICUBIC)
        cx, cy = GRADE[i]
        bi.op.colar(img, c, cx, cy, SC * max(0.05, u))
        bi.giz(img, (cx - 215, cy - 200), bi.LETRAS[i], 56, bi.GIZ if st != "outro" else (150, 160, 150))


def circulo(img, i, u):
    if u <= 0:
        return
    cx, cy = GRADE[i]
    rx, ry = 215, 265
    n = int(80 * min(1.0, u))
    pts = [(cx + rx * (1 + 0.03 * math.sin(a * 5)) * math.cos(a), cy + ry * (1 + 0.03 * math.sin(a * 5)) * math.sin(a))
           for a in (-math.pi / 2 + 2.15 * math.pi * k / 80 for k in range(n + 1))]
    lay = Image.new("RGBA", (W, H), bi.GIZ_VM + (0,))
    if len(pts) > 1:
        ImageDraw.Draw(lay).line(pts, fill=bi.GIZ_VM + (255,), width=14, joint="curve")
    img.alpha_composite(lay)


def relogio(img, frac, count):
    cx, cy, rr = RELOGIO
    S = 2 * rr + 20
    lay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([10, 10, S - 10, S - 10], outline=(255, 255, 255, 50), width=14)
    cor = bi.GIZ if frac >= 0.3 else bi.GIZ_VM
    if frac > 0.002:
        d.arc([10, 10, S - 10, S - 10], -90, -90 + 360 * frac, fill=cor + (255,), width=14)
    lay.putalpha(ImageChops.multiply(lay.getchannel("A"), bi.textura().crop((0, 0, S, S))))
    img.alpha_composite(lay, (cx - S // 2, cy - S // 2))
    bi.giz(img, (cx, cy + 4), str(math.ceil(frac * count)), 130, cor)


def pergunta_frames(k, fala):
    r = R75[PERG[k]]
    count = COUNT[k]
    titulo = CHAMADA if k == 0 else "ACHE O INTRUSO"
    for n in range(int((fala + count) * FPS)):
        t = n / FPS
        frac = 1.0 if t < fala else max(0.0, 1 - (t - fala) / count)
        img = base(k, titulo, bi.GIZ_AM if k == 0 else bi.GIZ)
        cartoes(img, r, t if k > 0 else 9)          # 1º quadro = capa limpa
        relogio(img, frac, count)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("apontando", 12)
        b.put_palito(img, pose, 300, 880, 1875, int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(k, dur):
    r = R75[PERG[k]]
    c = r["certo"]
    est = ["certo" if i == c else "outro" for i in range(4)]
    for n in range(int(dur * FPS)):
        t = n / FPS
        img = base(k, r["cartas"][c] + "!", (140, 255, 160))
        cartoes(img, r, 9, est)
        circulo(img, c, t / 0.6)
        if t > 0.4:
            bi.giz(img, (540, 1515), r["regra"].split(";")[0].split("!")[0], 52, bi.GIZ_AM, maxw=960)
        relogio(img, 0.0, 1)
        b.put_palito(img, "comemorando", 300, 880, 1875, -int(abs(18 * math.sin(t * 7))))
        if t < 0.12:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(90 * (1 - t / 0.12)))))
        yield img.convert("RGB")


def previa():
    vozes()
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    ims = []
    for k in range(4):
        pf = list(pergunta_frames(k, 1.5))
        ims += [pf[0] if k == 0 else pf[int(3.0 * FPS)], list(resposta_frames(k, 1.0))[-1]]
    sheet = Image.new("RGB", (len(ims) * 370, 640), (25, 25, 25))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((360, 640)), (i * 370, 0))
    sheet.save(os.path.join(out, "prancha.jpg"), quality=85)
    print(out)


def main():
    vozes()
    tmp = tempfile.mkdtemp(prefix="short_intruso_")
    sfx = b.make_sfx(tmp)
    video = os.path.join(tmp, "video.mp4")
    tl = s.Timeline(video)
    ultimo = None
    for k in range(4):
        q = A(f"q{k + 1}.mp3")
        fala = s.duracao(q) + 0.2
        if ultimo is None:
            tl.sound(sfx["whoosh"], vol=0.6)
        else:
            s.transicao(tl, sfx, ultimo, next(pergunta_frames(k, fala)), n=k + 1, total=4)
        tl.sound(q, at=tl.t + 0.1, voz=True)
        for n in range(COUNT[k]):
            tl.sound(sfx["tick"], at=tl.t + fala + n, vol=0.8)
        for f in pergunta_frames(k, fala):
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
