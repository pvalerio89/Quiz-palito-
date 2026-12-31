"""Short "A ESCADA DO GÊNIO" (escada-1), do vídeo 73 (videos/73-escada-do-genio).

Mesmo estilo SHOW NO PALCO do longo: palco escuro com holofotes balançando, a pergunta num painel de vidro com borda
dourada (emoji/bandeira na bolinha), as 4 alternativas A/B/C/D em losangos de game show, o cronômetro redondo e a
ESCADA com 4 degraus (um por nível do longo: fácil, médio, difícil, impossível); o Palito sobe um degrau a cada
resposta. Na resposta a certa fica verde e as outras apagam (nada por cima, Patrick 2026-12-20).
Sem abertura: a 1ª imagem já é a pergunta. Transição SPLASH. Voz nova (automacao/voz.py).
Termina na última resposta (sem despedida, 28/12).
Uso: py -3 build_short.py            (gera vozes que faltam e monta o Short)
     py -3 build_short.py --previa   (prancha com quadros para conferir)
"""
import json, math, os, sys, tempfile
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

QP = next(p for p in [os.path.dirname(os.path.abspath(__file__))] + [os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k)) for k in range(1, 6)] if os.path.basename(p) == "Quiz Palito")  # pasta raiz do projeto
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import short_base as s
from short_base import b, W, H, FPS
sys.path.insert(0, os.path.join(QP, "videos", "modelo-opcoes"))
import engaja as eg
sys.path.insert(0, os.path.join(QP, "automacao"))
from voz import falar

A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "short-escada-1.mp4")
V73 = os.path.join(QP, "videos", "73-escada-do-genio")
R73 = {r["n"]: r for r in json.load(open(os.path.join(V73, "itens.json"), encoding="utf-8"))}
CHAMADA = "SÓ GÊNIO ACERTA TODAS!"   # s.CHAMADAS; diferente dos últimos 3 Shorts
MUSICA = os.path.join(QP, "musicas", "Carefree.mp3")
PERG = [9, 19, 27, 39]                  # Itália, Noronha, falcão-peregrino, fusos da França (1 de cada nível)
COUNT = [4, 4, 3, 4]
FALA_Q = ["Só gênio acerta todas! Primeiro degrau: essa bandeira é de qual país?",
          "Segundo degrau: Fernando de Noronha faz parte de qual estado?",
          "Terceiro degrau, só três segundos: qual é o animal mais rápido do mundo?",
          "Último degrau! Qual país tem mais fusos horários?"]
FALA_R = ["Itália!", "Pernambuco!", "O falcão-peregrino!", "A França! Por causa das ilhas pelo mundo."]
PALCO = {1: ((25, 30, 90), (70, 40, 140)), 2: ((20, 45, 95), (30, 110, 150)),
         3: ((60, 20, 70), (150, 40, 80)), 4: ((15, 10, 30), (90, 20, 40))}
NIVEL_COR = {1: (40, 170, 80), 2: (240, 175, 20), 3: (235, 100, 30), 4: (210, 30, 60)}
NAVY, OURO, VIDRO, VERDE = (20, 25, 60), (255, 200, 50), (30, 25, 70), (40, 175, 80)
PAINEL = (50, 420, 1030, 800)
OP_Y, OP_H, OP_X0, OP_X1 = (840, 990, 1140, 1290), 130, 60, 1020
RELOGIO = (210, 1610, 105)
ESC = (430, 640)                       # trilhos da mini escada (x)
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


def emoji(nome, tam):
    key = ("e", nome, tam)
    if key not in _cache:
        im = Image.open(os.path.join(V73, "assets", "emoji", nome + ".png")).convert("RGBA")
        f = tam / max(im.size)
        _cache[key] = im.resize((max(1, int(im.width * f)), max(1, int(im.height * f))), Image.LANCZOS)
    return _cache[key]


def wrap(d, txt, f, maxw):
    ls, cur = [], ""
    for w in txt.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw or not cur:
            cur = t
        else:
            ls.append(cur)
            cur = w
    return ls + [cur]


def palco(p):
    key = ("palco", p)
    if key not in _cache:
        img = b.gradient(*PALCO[p]).convert("RGBA").resize((W, H))
        luz = Image.new("L", (W, H), 0)
        ImageDraw.Draw(luz).ellipse([-200, 1760, W + 200, 2150], fill=150)
        img = Image.composite(Image.new("RGBA", (W, H), (255, 220, 160, 255)), img,
                              luz.filter(ImageFilter.GaussianBlur(60)).point(lambda v: int(v * 0.45)))
        ImageDraw.Draw(img).line([(0, 1800), (W, 1800)], fill=(255, 230, 180), width=4)
        _cache[key] = img
    return _cache[key]


def holofotes(t):
    key = ("holo", int(t * 10))
    if key in _cache:
        return _cache[key]
    for kk in [kk for kk in _cache if kk[0] == "holo"]:
        del _cache[kk]
    w, h = W // 4, H // 4
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    for x0, fase in ((0.15, 0.0), (0.5, 2.1), (0.85, 4.2)):
        ang = math.sin(t * 0.7 + fase) * 0.3
        cx, cy, L = x0 * w, -10, h * 1.2
        for a, val in ((0.13, 40), (0.08, 55)):
            d.polygon([(cx, cy), (cx + L * math.sin(ang - a), cy + L * math.cos(ang - a)),
                       (cx + L * math.sin(ang + a), cy + L * math.cos(ang + a))], fill=val)
    lay = Image.new("RGBA", (W, H), (255, 245, 210, 0))
    lay.putalpha(m.filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BILINEAR))
    _cache[key] = lay
    return lay


def base(k, titulo, cor, t):
    r = R73[PERG[k]]
    p = r["parte"]
    img = palco(p).copy()
    img.alpha_composite(holofotes(t))
    key = ("top", k, titulo)
    if key not in _cache:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        b.selo(lay, 540, 150, 1.0)
        s.texto(d, (540, 265), titulo, 66, cor, max_w=1000)
        s.pilula(d, 540, 365, f"DEGRAU {k + 1}: {r['parte_nome']}", NIVEL_COR[p], size=40, pad=30, h=70)
        x0, y0, x1, y1 = PAINEL
        d.rounded_rectangle([x0 + 10, y0 + 16, x1 + 10, y1 + 16], 44, fill=(0, 0, 0, 90))
        d.rounded_rectangle([x0, y0, x1, y1], 44, fill=VIDRO + (235,), outline=OURO, width=8)
        cy = (y0 + y1) / 2
        d.ellipse([x0 + 30, cy - 115, x0 + 260, cy + 115], fill=(255, 255, 255), outline=OURO, width=8)
        e = emoji(r["emoji"], 190 if r.get("bandeira") else 160)
        lay.alpha_composite(e, (int(x0 + 145 - e.width / 2), int(cy - e.height / 2)))
        maxw = x1 - x0 - 330
        for tam in (66, 60, 54, 48):
            f = b.font(b.F_BLACK, tam)
            ls = wrap(d, r["pergunta"], f, maxw)
            if len(ls) <= 4 and all(d.textlength(x, font=f) <= maxw for x in ls):
                break
        lh = int(f.size * 1.18)
        y = cy - lh * (len(ls) - 1) / 2
        for ln in ls:
            d.text((x0 + 295 + maxw / 2, y), ln, font=f, fill=b.WHITE, anchor="mm", stroke_width=3, stroke_fill=NAVY)
            y += lh
        _cache[key] = lay
    img.alpha_composite(_cache[key])
    return img


def opcoes(img, r, t, estados=None):
    for i, txt in enumerate(r["opcoes"]):
        st = estados[i] if estados else None
        u = 1.0 if estados or t >= 0.7 or (t < 0.05) else max(0.0, min(1.0, eg.pula(max(0.0, (t - 0.1 * i) / 0.3))))
        lay = Image.new("RGBA", (W, OP_H + 40), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        y0, y1, x0, x1, pt = 10, 10 + OP_H, OP_X0, OP_X1, 55
        forma = lambda e: [(x0 + pt + e, y0 + e), (x1 - pt - e, y0 + e), (x1 - e, (y0 + y1) / 2), (x1 - pt - e, y1 - e),
                           (x0 + pt + e, y1 - e), (x0 + e, (y0 + y1) / 2)]
        if st == "certo":
            d.rounded_rectangle([x0 - 14, y0 - 10, x1 + 14, y1 + 10], 50, fill=(255, 240, 120))
        d.polygon(forma(0), fill=b.WHITE if st == "certo" else OURO)
        d.polygon(forma(8), fill=VERDE if st == "certo" else (35, 45, 130))
        cy = (y0 + y1) / 2
        d.ellipse([x0 + 50, cy - 48, x0 + 146, cy + 48], fill=b.WHITE if st == "certo" else OURO, outline=NAVY, width=5)
        d.text((x0 + 98, cy + 2), "ABCD"[i], font=b.font(b.F_BLACK, 62), fill=VERDE if st == "certo" else NAVY, anchor="mm")
        f = b.font(b.F_BLACK, 66)
        while d.textlength(txt, font=f) > 700 and f.size > 36:
            f = b.font(b.F_BLACK, f.size - 2)
        d.text((x0 + 180, cy + 2), txt, font=f, fill=b.WHITE, anchor="lm", stroke_width=3, stroke_fill=NAVY)
        if st == "errado":
            lay = ImageEnhance.Brightness(ImageEnhance.Color(lay).enhance(0.3)).enhance(0.55)
        img.alpha_composite(lay, (int((1 - u) * -1100), OP_Y[i] - 10))


def relogio(img, frac, count, t):
    cx, cy, rr = RELOGIO
    d = ImageDraw.Draw(img)
    d.ellipse([cx - rr - 22, cy - rr - 22, cx + rr + 22, cy + rr + 22], fill=VIDRO, outline=b.WHITE, width=6)
    d.ellipse([cx - rr - 8, cy - rr - 8, cx + rr + 8, cy + rr + 8], outline=(70, 65, 120), width=16)
    if frac > 0.002:
        d.arc([cx - rr - 8, cy - rr - 8, cx + rr + 8, cy + rr + 8], -90, -90 + 360 * frac, fill=OURO if frac >= 0.3 else b.RED, width=16)
    n = math.ceil(frac * count)
    d.text((cx, cy + 4), str(n), font=b.font(b.F_BLACK, 130), fill=b.WHITE if frac >= 0.3 else b.RED, anchor="mm",
           stroke_width=6, stroke_fill=NAVY)


def escada(img, k, feito):
    """Mini escada de 4 degraus (FÁCIL embaixo, IMPOSSÍVEL em cima)."""
    d = ImageDraw.Draw(img)
    x0, x1 = ESC
    for x in (x0, x1):
        d.rounded_rectangle([x - 12, 1430, x + 12, 1800], 8, fill=(150, 95, 45), outline=(90, 55, 25), width=3)
    for j in range(4):
        y = 1740 - j * 95
        if j < k or (j == k and feito):
            cor, tc = VERDE, b.WHITE
        elif j == k:
            cor, tc = OURO, NAVY
        else:
            cor, tc = (110, 105, 140), (225, 225, 235)
        d.rounded_rectangle([x0 - 22, y - 28, x1 + 22, y + 28], 14, fill=cor, outline=NAVY, width=4)
        nome = ("FÁCIL", "MÉDIO", "DIFÍCIL", "IMPOSSÍVEL")[j]
        d.text(((x0 + x1) / 2, y + 1), nome, font=b.font(b.F_BLACK, 30 if j < 3 else 26), fill=tc, anchor="mm")


def pergunta_frames(k, fala):
    r = R73[PERG[k]]
    count = COUNT[k]
    titulo = CHAMADA if k == 0 else "A ESCADA DO GÊNIO"
    for n in range(int((fala + count) * FPS)):
        t = n / FPS
        frac = 1.0 if t < fala else max(0.0, 1 - (t - fala) / count)
        img = base(k, titulo, b.YELLOW if k == 0 else b.WHITE, t)
        opcoes(img, r, t if k > 0 else 9)          # 1º quadro = capa limpa
        relogio(img, frac, count, t)
        escada(img, k, False)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("apontando", 12)
        b.put_palito(img, pose, 430, 860, 1860, int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(k, dur):
    r = R73[PERG[k]]
    c = r["certo"]
    est = ["certo" if i == c else "errado" for i in range(4)]
    for n in range(int(dur * FPS)):
        t = n / FPS
        img = base(k, r["opcoes"][c] + "!", (90, 255, 140), t + 9)
        opcoes(img, r, t, est)
        relogio(img, 0.0, 1, t)
        escada(img, k, True)
        b.put_palito(img, "comemorando", 430, 860, 1860, -int(abs(18 * math.sin(t * 7))))
        if t < 0.15:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(110 * (1 - t / 0.15)))))
        yield img.convert("RGB")


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    ims = []
    for k in (0, 1, 2, 3):
        pf = list(pergunta_frames(k, 1.5))
        ims += [pf[0] if k == 0 else pf[int(3.0 * FPS)], list(resposta_frames(k, 1.0))[-1]]
    sheet = Image.new("RGB", (len(ims) * 370, 640), (25, 25, 25))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((360, 640)), (i * 370, 0))
    sheet.save(os.path.join(out, "prancha.jpg"), quality=85)
    print(out)


def main():
    vozes()
    tmp = tempfile.mkdtemp(prefix="short_escada_")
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
    # 28/12: termina na última resposta, sem tela de despedida (o Short "dá a volta"; análise 28/12)
    tl.close()
    s.mixar(tl, video, MUSICA, SAIDA)
    print(f"OK {SAIDA} ({tl.t:.1f}s)")


if __name__ == "__main__":
    vozes() if "--vozes" in sys.argv else (previa() if "--previa" in sys.argv else main())
