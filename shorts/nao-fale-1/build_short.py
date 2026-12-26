"""Short "NÃO FALE O MESMO QUE O PALITO" (nao-fale-1), do vídeo 71 (videos/71-nao-fale-o-mesmo).

Mesmo estilo GIBI / BALÃO DE FALA do longo: fundo de raios + retícula, painel do tema em cima, balão de fala do
Palito com as cartas viradas ("?") que giram e mostram o que ele falou. 4 rodadas do longo, cada uma com mais
palavras (1, 2, 3, 3 rápida). Nada por cima da imagem (Patrick, 2026-12-20). Sem abertura: a 1ª imagem já é a
rodada. Transição SPLASH. Voz nova (automacao/voz.py). Fala final curta.
Uso: py -3 build_short.py            (gera vozes que faltam e monta o Short)
     py -3 build_short.py --previa   (prancha com quadros para conferir)
"""
import json, math, os, sys, tempfile
from PIL import Image, ImageDraw

QP = next(p for p in [os.path.dirname(os.path.abspath(__file__))] + [os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k)) for k in range(1, 6)] if os.path.basename(p) == "Quiz Palito")  # pasta raiz do projeto
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import short_base as s
from short_base import b, W, H, FPS
sys.path.insert(0, os.path.join(QP, "videos", "modelo-opcoes"))
import engaja as eg
sys.path.insert(0, os.path.join(QP, "videos", "71-nao-fale-o-mesmo"))
import build_naofale as L
sys.path.insert(0, os.path.join(QP, "automacao"))
from voz import falar

A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "short-nao-fale-1.mp4")
R71 = {r["n"]: r for r in L.R}
CHAMADA = "NÃO FALE IGUAL AO PALITO!"   # s.CHAMADAS; diferente dos últimos 3 Shorts
MUSICA = os.path.join(QP, "musicas", "Sneaky Snitch.mp3")
PERG = [1, 13, 24, 39]                  # fruta (1), planeta (2), cor do arco-íris (3), fruta verde (3, rápida)
COUNT = [4, 4, 4, 3]
FALA_Q = ["Não fale o mesmo que o Palito! Fala em voz alta: uma fruta!",
          "Um planeta! Não pode falar nenhum dos dois do Palito!",
          "Uma cor do arco-íris! Agora são três!",
          "Última, rápido: uma fruta verde!"]
FALA_R = ["Banana! Falou igual?", "Terra e Marte!", "Vermelho, azul e amarelo!", "Limão, abacate e kiwi!"]
FINAL = "Comenta quantas você escapou! Tem quarenta e quatro no canal!"
TINTA, AMARELO, VERMELHO = L.TINTA, L.AMARELO, L.VERMELHO
PAINEL = (40, 400, 1040, 650)
BALAO = (40, 700, 1040, 1320)
CRONO = (220, 1560, 115)
PAL = (520, 760, 1880)
CSC = 0.76                               # escala das cartas do longo
_cache = {}


def textos():
    t = {"final": FINAL}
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


def gibi(k):
    key = ("gibi", k)
    if key not in _cache:
        c1, c2, c3 = L.PARTE_COR[(k % 4) + 1]
        img = Image.new("RGBA", (W, H), c1 + (255,))
        d = ImageDraw.Draw(img)
        cx, cy = PAL[1], 1500
        for j in range(24):
            a1, a2 = math.radians(j * 15), math.radians(j * 15 + 7.5)
            d.polygon([(cx, cy), (cx + 4000 * math.cos(a1), cy + 4000 * math.sin(a1)),
                       (cx + 4000 * math.cos(a2), cy + 4000 * math.sin(a2))], fill=c2 + (255,))
        for y in range(0, H, 34):
            for x in range((y // 34) % 2 * 17, W, 34):
                rr = 3 + 5 * (y / H)
                d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=c3 + (90,))
        b.selo(img, 540, 140, 1.0)
        _cache[key] = img
    return _cache[key]


def base(k, titulo, cor, rotulo):
    r = R71[PERG[k]]
    img = gibi(k).copy()
    d = ImageDraw.Draw(img)
    s.texto(d, (540, 262), titulo, 70, cor, max_w=1000)
    s.pilula(d, 540, 355, rotulo, TINTA, size=38, pad=30, h=64)
    x0, y0, x1, y1 = PAINEL
    d.rounded_rectangle([x0 + 12, y0 + 12, x1 + 12, y1 + 12], 26, fill=TINTA)
    d.rounded_rectangle([x0, y0, x1, y1], 26, fill=b.WHITE, outline=TINTA, width=9)
    cy = (y0 + y1) // 2
    d.ellipse([x0 + 30, cy - 95, x0 + 220, cy + 95], fill=AMARELO, outline=TINTA, width=8)
    e = L.emoji(r["emoji"], 130)
    img.alpha_composite(e, (x0 + 125 - e.width // 2, cy - e.height // 2))
    cx = x0 + 250 + (x1 - x0 - 270) / 2
    d.text((cx, y0 + 62), r["fale"], font=b.font(b.F_BLACK, 52), fill=VERMELHO, anchor="mm")
    d.text((cx, y0 + 160), r["tema"], font=L.nd.fit(d, r["tema"], 96, x1 - x0 - 300), fill=TINTA, anchor="mm")
    return img


def balao(img, r, t_abre, t, entrada=1.0):
    x0, y0, x1, y1 = BALAO
    d = ImageDraw.Draw(img)
    rabo = [(560, y1 - 30), (720, y1 - 30), (690, 1420)]
    d.rounded_rectangle([x0 + 12, y0 + 12, x1 + 12, y1 + 12], 80, fill=TINTA)
    d.polygon([(x + 12, y + 12) for x, y in rabo], fill=TINTA)
    d.polygon(rabo, fill=b.WHITE)
    d.line(rabo[1:] + rabo[:1], fill=TINTA, width=10)
    d.rounded_rectangle([x0, y0, x1, y1], 80, fill=b.WHITE, outline=TINTA, width=10)
    d.polygon([(572, y1 - 12), (708, y1 - 12), (690, y1 + 30)], fill=b.WHITE)
    n = len(r["palavras"])
    txt = "O PALITO FALOU:" if t_abre is not None else ("O PALITO VAI FALAR..." if n == 1 else f"O PALITO VAI FALAR {n}...")
    d.text((540, y0 + 55), txt, font=L.nd.fit(d, txt, 50, 900), fill=TINTA, anchor="mm")
    cw = L.CARD_W * CSC
    gap = 22
    larg = n * cw + (n - 1) * gap
    cy = (y0 + y1) / 2 + 35
    for j in range(n):
        xc = 540 - larg / 2 + cw / 2 + j * (cw + gap)
        u = 1.0 if entrada >= 1 else max(0.0, min(1.0, eg.pula(max(0.0, (entrada - 0.12 * j) / 0.4))))
        if u <= 0.02:
            continue
        sx, aberta = 1.0, False
        if t_abre is not None:
            v = (t_abre - 0.35 * j) / 0.3
            if 0 < v < 0.5:
                sx = 1 - 2 * v
            elif v >= 0.5:
                sx, aberta = (2 * v - 1 if v < 1 else 1.0), True
        sp = L.carta(r, j, aberta)
        w, hh = int(sp.width * CSC * sx * u), int(sp.height * CSC * u)
        if w < 3:
            continue
        sp = sp.resize((w, hh), Image.BILINEAR)
        dy = int(6 * math.sin(t * 4 + j)) if t_abre is None and u >= 1 else 0
        img.alpha_composite(sp, (int(xc - w / 2), int(cy - hh / 2 + dy)))


def crono(img, frac, count, t):
    cx, cy, rr = CRONO
    d = ImageDraw.Draw(img)
    d.ellipse([cx - rr + 10, cy - rr + 10, cx + rr + 10, cy + rr + 10], fill=TINTA)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=b.WHITE, outline=TINTA, width=8)
    cor = VERMELHO if frac < 0.35 else L.VERDE
    if frac > 0.002:
        d.pieslice([cx - rr + 16, cy - rr + 16, cx + rr - 16, cy + rr - 16], -90, -90 + 360 * frac, fill=cor)
    d.ellipse([cx - rr + 44, cy - rr + 44, cx + rr - 44, cy + rr - 44], fill=b.WHITE, outline=TINTA, width=5)
    n = math.ceil(frac * count)
    sc = 1 + (0.18 * abs(math.sin(t * math.pi)) if 0 < frac < 0.35 else 0)
    d.text((cx, cy + 2), str(n), font=b.font(b.F_BLACK, int(80 * sc)), fill=TINTA, anchor="mm")


def pergunta_frames(k, fala):
    r = R71[PERG[k]]
    count = COUNT[k]
    titulo = CHAMADA if k == 0 else "NÃO FALE O MESMO!"
    for n in range(int((fala + count) * FPS)):
        t = n / FPS
        frac = 1.0 if t < fala else max(0.0, 1 - (t - fala) / count)
        img = base(k, titulo, AMARELO if k == 0 else b.WHITE, f"RODADA {k + 1}/4" if k < 3 else "ÚLTIMA: RÁPIDO!")
        balao(img, r, None, t, entrada=1.0 if k == 0 else min(1.0, t / 0.9))   # 1º quadro = capa limpa
        crono(img, frac, count, t)
        pose, mexe = ("maos_na_cintura", 4) if frac > 0.35 else ("pensando", 14)
        b.put_palito(img, pose, PAL[0], PAL[1], PAL[2], int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(k, dur):
    r = R71[PERG[k]]
    for n in range(int(dur * FPS)):
        t = n / FPS
        msg = "FALOU IGUAL? PERDEU!" if int(t / 1.5) % 2 == 0 else "FALOU DIFERENTE? +1!"
        img = base(k, msg, (255, 235, 235) if int(t / 1.5) % 2 == 0 else (200, 255, 210), f"RODADA {k + 1}/4" if k < 3 else "ÚLTIMA: RÁPIDO!")
        balao(img, r, t, t)
        crono(img, 0.0, 1, t)
        b.put_palito(img, "comemorando", PAL[0], PAL[1], PAL[2], -int(abs(18 * math.sin(t * 7))))
        if t < 0.12:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(100 * (1 - t / 0.12)))))
        yield img.convert("RGB")


def final_frames(dur):
    img = gibi(1).copy()
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([72, 312, 1032, 912], 50, fill=TINTA)
    d.rounded_rectangle([60, 300, 1020, 900], 50, fill=b.WHITE, outline=TINTA, width=10)
    d.text((540, 400), "QUANTAS VOCÊ", font=b.font(b.F_BLACK, 92), fill=TINTA, anchor="mm")
    d.text((540, 515), "ESCAPOU?", font=b.font(b.F_BLACK, 125), fill=VERMELHO, anchor="mm")
    d.rounded_rectangle([130, 610, 950, 740], 50, fill=VERMELHO, outline=TINTA, width=8)
    d.text((540, 675), "COMENTA AÍ!", font=b.font(b.F_BLACK, 84), fill=b.WHITE, anchor="mm")
    d.text((540, 830), "44 RODADAS NO CANAL", font=b.font(b.F_BLACK, 66), fill=TINTA, anchor="mm")
    b.put_palito(img, "apontando", 560, 600, 1850)
    for n in range(int(dur * FPS)):
        yield img.convert("RGB")


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    ims = []
    for k in (0, 1, 2, 3):
        pf = list(pergunta_frames(k, 1.5))
        ims += [pf[0] if k == 0 else pf[int(3.0 * FPS)], list(resposta_frames(k, 2.0))[-1]]
    ims.append(list(final_frames(0.5))[5])
    sheet = Image.new("RGB", (len(ims) * 370, 640), (25, 25, 25))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((360, 640)), (i * 370, 0))
    sheet.save(os.path.join(out, "prancha.jpg"), quality=85)
    print(out)


def main():
    vozes()
    tmp = tempfile.mkdtemp(prefix="short_naofale_")
    sfx = L.hu.make_sfx(tmp)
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
        nps = len(R71[PERG[k]]["palavras"])
        for j in range(nps):
            tl.sound(sfx["pop"], at=tl.t + 0.15 + 0.35 * j, vol=0.9)
        tl.sound(sfx["ding"], at=tl.t + 0.35 * nps, vol=0.7)
        tl.sound(a, at=tl.t + 0.2, voz=True)
        for f in resposta_frames(k, max(s.duracao(a) + 0.9, 0.35 * nps + 1.5)):
            tl.frame(f)
            ultimo = f
    tl.sound(sfx["whoosh"])
    tl.sound(A("final.mp3"), at=tl.t + 0.2, voz=True)
    for f in final_frames(s.duracao(A("final.mp3")) + 0.4):
        tl.frame(f)
    tl.close()
    s.mixar(tl, video, MUSICA, SAIDA)
    print(f"OK {SAIDA} ({tl.t:.1f}s)")


if __name__ == "__main__":
    vozes() if "--vozes" in sys.argv else (previa() if "--previa" in sys.argv else main())
