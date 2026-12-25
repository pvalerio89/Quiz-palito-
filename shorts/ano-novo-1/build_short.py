"""Short "QUIZ DE ANO NOVO" (ano-novo-1), do vídeo 70 (videos/70-quiz-ano-novo).

Mesmo estilo CONTAGEM PARA A MEIA-NOITE do longo: céu de noite com fogos no fundo, painel da pergunta (emoji num
círculo dourado + texto), 3 alternativas douradas empilhadas e o relógio cujo ponteiro corre até o 12.
Na resposta a certa fica verde e as outras apagam (nada por cima, Patrick 2026-12-20). 4 perguntas do longo.
Sem abertura: a 1ª imagem já é a pergunta. Transição SPLASH. Voz nova (automacao/voz.py). Fala final curta.
Uso: py -3 build_short.py            (gera vozes que faltam e monta o Short)
     py -3 build_short.py --previa   (prancha com quadros para conferir)
"""
import json, math, os, random, sys, tempfile
from PIL import Image, ImageDraw, ImageEnhance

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
SAIDA = os.path.join(HERE, "short-ano-novo-1.mp4")
V70 = os.path.join(QP, "videos", "70-quiz-ano-novo")
R70 = {r["n"]: r for r in json.load(open(os.path.join(V70, "itens.json"), encoding="utf-8"))}
CHAMADA = "A ÚLTIMA É MUITO DIFÍCIL!"   # s.CHAMADAS; diferente dos últimos 3 Shorts
MUSICA = os.path.join(QP, "musicas", "Fluffing a Duck.mp3")
PERG = [2, 23, 32, 39]                  # uvas, cor mais difícil, hora em Portugal, fusos da França
COUNT = [4, 4, 4, 5]
CEUS = [((60, 30, 120), (15, 8, 45)), ((120, 25, 80), (40, 5, 35)), ((20, 60, 130), (5, 15, 50)), ((15, 90, 110), (4, 25, 40))]
FALA_Q = ["A última é muito difícil! Na Espanha, quantas uvas se come na virada?",
          "Qual cor de fogo de artifício é a mais difícil de fazer?",
          "Meia-noite em Brasília: que horas são em Portugal?",
          "Última! Qual país tem mais fusos horários, contando as ilhas?"]
FALA_R = ["Doze! Uma por badalada.", "O azul!", "Três da manhã!", "A França! Doze fusos!"]
FINAL = "Comenta quantas acertou! Tem quarenta no canal!"
OURO, VERDE = (245, 195, 60), (40, 175, 80)
OP_Y, OP_H = (830, 1010, 1190), 155
CLOCK = (250, 1545, 125)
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


def emoji(nome, tam):
    key = ("e", nome, tam)
    if key not in _cache:
        im = Image.open(os.path.join(V70, "assets", "emoji", nome + ".png")).convert("RGBA")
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


CORES_FOGO = [(255, 90, 90), (255, 215, 80), (120, 200, 255), (160, 255, 140), (255, 130, 230)]
PONTOS_FOGO = [(150, 380), (950, 330), (900, 1450), (560, 1700), (120, 1900)]


def fogo(d, cx, cy, u, cor, raio=150, raios=18):
    if not 0 <= u <= 1:
        return
    rr = raio * (1 - (1 - u) ** 2.2)
    a = int(255 * (1 - u) ** 0.8)
    for j in range(raios):
        ang = j * 2 * math.pi / raios
        x1, y1 = cx + math.cos(ang) * rr * 0.55, cy + math.sin(ang) * rr * 0.55
        x2, y2 = cx + math.cos(ang) * rr, cy + math.sin(ang) * rr + 30 * u * u
        d.line([(x1, y1), (x2, y2)], fill=cor + (a,), width=5)


def base(k, titulo, cor, t):
    key = ("base", k, titulo)
    if key not in _cache:
        r = R70[PERG[k]]
        img = b.gradient(*CEUS[k][::-1]).convert("RGBA") if hasattr(b, "gradient") else s.fundo(*CEUS[k], seed=k)
        img = img.resize((W, H)) if img.size != (W, H) else img
        d = ImageDraw.Draw(img)
        rnd = random.Random(k + 70)
        for _ in range(120):
            x, y, rr = rnd.randint(0, W), rnd.randint(0, H), rnd.choice((1, 2, 2, 3))
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, rnd.randint(90, 220)))
        b.selo(img, 540, 150, 1.0)
        s.texto(d, (540, 265), titulo, 66, cor, max_w=1000)
        s.pilula(d, 540, 365, f"PERGUNTA {k + 1}/4", OURO, size=38, pad=30, h=66)
        # painel da pergunta
        d.rounded_rectangle([40, 420, 1040, 780], 40, fill=(10, 10, 38, 235), outline=OURO, width=7)
        d.ellipse([75, 490, 295, 710], fill=(255, 248, 225), outline=OURO, width=7)
        e = emoji(r["emoji"], 150)
        img.alpha_composite(e, (185 - e.width // 2, 600 - e.height // 2))
        for tam in (62, 56, 50, 44):
            f = b.font(b.F_BLACK, tam)
            ls = wrap(d, r["pergunta"], f, 690)
            if len(ls) <= 4 and all(d.textlength(x, font=f) <= 690 for x in ls):
                break
        lh = int(f.size * 1.15)
        y = 600 - lh * (len(ls) - 1) / 2
        for ln in ls:
            d.text((675, y), ln, font=f, fill=b.WHITE, anchor="mm")
            y += lh
        _cache[key] = img
    img = _cache[key].copy()
    d = ImageDraw.Draw(img)
    for j, (x, y) in enumerate(PONTOS_FOGO):
        per = 2.1 + 0.4 * j
        fogo(d, x, y, ((t + j * 0.7) % per) / 1.4, CORES_FOGO[j])
    return img


def opcoes(img, r, t, estados=None):
    d = ImageDraw.Draw(img)
    for i, txt in enumerate(r["opcoes"]):
        st = estados[i] if estados else None
        u = 1.0 if estados or t >= 0.6 or (t < 0.05) else max(0.0, min(1.0, eg.pula(max(0.0, (t - 0.1 * i) / 0.3))))
        dx = int((1 - u) * 1100)
        y0 = OP_Y[i]
        fill = VERDE if st == "certo" else ((70, 70, 80) if st == "errado" else (45, 30, 120))
        if st == "certo":
            d.rounded_rectangle([42 + dx, y0 - 12, 1038 + dx, y0 + OP_H + 12], 50, fill=(255, 240, 120))
        d.rounded_rectangle([60 + dx, y0, 1020 + dx, y0 + OP_H], 44, fill=fill, outline=OURO if st != "errado" else (120, 120, 130), width=8)
        d.ellipse([85 + dx, y0 + 22, 195 + dx, y0 + 132], fill=OURO if st != "errado" else (130, 130, 140))
        d.text((140 + dx, y0 + 79), "ABC"[i], font=b.font(b.F_BLACK, 70), fill=(40, 20, 70), anchor="mm")
        f = b.font(b.F_BLACK, 66)
        while d.textlength(txt, font=f) > 760 and f.size > 36:
            f = b.font(b.F_BLACK, f.size - 2)
        d.text((610 + dx, y0 + 80), txt, font=f, fill=b.WHITE if st != "errado" else (190, 190, 195), anchor="mm")


def relogio(img, frac, count, t):
    cx, cy, rr = CLOCK
    d = ImageDraw.Draw(img)
    d.ellipse([cx - rr - 12, cy - rr - 12, cx + rr + 12, cy + rr + 12], fill=OURO)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(250, 246, 232))
    for h in range(12):
        a = math.radians(h * 30 - 90)
        d.line([(cx + math.cos(a) * (rr - 22), cy + math.sin(a) * (rr - 22)), (cx + math.cos(a) * (rr - 6), cy + math.sin(a) * (rr - 6))],
               fill=(40, 20, 70), width=7 if h % 3 == 0 else 3)
    d.text((cx, cy - rr + 45), "12", font=b.font(b.F_BLACK, 38), fill=(200, 30, 50), anchor="mm")
    a = math.radians(-90 - 180 * frac)
    d.line([(cx, cy), (cx + math.cos(a) * (rr - 28), cy + math.sin(a) * (rr - 28))], fill=(40, 20, 70), width=11)
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=(200, 30, 50))
    n = math.ceil(frac * count)
    d.rounded_rectangle([cx - 75, cy + rr + 22, cx + 75, cy + rr + 112], 40,
                        fill=b.RED if frac < 0.3 else (10, 10, 35), outline=OURO, width=5)
    d.text((cx, cy + rr + 67), str(n), font=b.font(b.F_BLACK, 66), fill=b.WHITE, anchor="mm")


def pergunta_frames(k, fala):
    r = R70[PERG[k]]
    count = COUNT[k]
    titulo = CHAMADA if k == 0 else "QUIZ DE ANO NOVO"
    for n in range(int((fala + count) * FPS)):
        t = n / FPS
        frac = 1.0 if t < fala else max(0.0, 1 - (t - fala) / count)
        img = base(k, titulo, b.YELLOW if k == 0 else b.WHITE, t)
        opcoes(img, r, t if k > 0 else 9)          # 1º quadro = capa limpa
        relogio(img, frac, count, t)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("assustado", 18)
        b.put_palito(img, pose, 470, 760, 1840, int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(k, dur):
    r = R70[PERG[k]]
    c = r["certo"]
    est = ["certo" if i == c else "errado" for i in range(3)]
    for n in range(int(dur * FPS)):
        t = n / FPS
        img = base(k, r["opcoes"][c] + "!", (90, 255, 140), t + 9)
        opcoes(img, r, t, est)
        relogio(img, 0.0, 1, t)
        b.put_palito(img, "comemorando", 470, 760, 1840, -int(abs(18 * math.sin(t * 7))))
        if t < 0.15:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(110 * (1 - t / 0.15)))))
        yield img.convert("RGB")


def final_frames(dur):
    img = b.gradient((15, 8, 45), (60, 30, 120)).convert("RGBA")
    img = img.resize((W, H)) if img.size != (W, H) else img
    d = ImageDraw.Draw(img)
    for j, (x, y) in enumerate(((200, 300), (880, 260), (540, 1250))):
        fogo(d, x, y, 0.5, CORES_FOGO[j], raio=220)
    s.texto(d, (540, 360), "QUANTAS", 110, b.WHITE)
    s.texto(d, (540, 490), "VOCÊ ACERTOU?", 110, OURO)
    d.rounded_rectangle([110, 610, 970, 750], 50, fill=b.RED, outline=b.WHITE, width=8)
    s.texto(d, (540, 680), "COMENTA AÍ!", 80, b.WHITE, max_w=820)
    s.texto(d, (540, 860), "40 PERGUNTAS NO CANAL:", 60, b.WHITE, max_w=900)
    b.selo(img, 540, 960, 1.3)
    b.put_palito(img, "apontando", 380, 540, 1500)
    for n in range(int(dur * FPS)):
        yield img.convert("RGB")


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    ims = []
    for k in (0, 1, 3):
        pf = list(pergunta_frames(k, 1.5))
        ims += [pf[0], pf[int(3.0 * FPS)], list(resposta_frames(k, 1.0))[-1]]
    ims.append(list(final_frames(0.5))[5])
    sheet = Image.new("RGB", (len(ims) * 370, 640), (25, 25, 25))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((360, 640)), (i * 370, 0))
    sheet.save(os.path.join(out, "prancha.jpg"), quality=85)
    print(out)


def main():
    vozes()
    tmp = tempfile.mkdtemp(prefix="short_anonovo_")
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
    tl.sound(sfx["whoosh"])
    tl.sound(A("final.mp3"), at=tl.t + 0.2, voz=True)
    for f in final_frames(s.duracao(A("final.mp3")) + 0.4):
        tl.frame(f)
    tl.close()
    s.mixar(tl, video, MUSICA, SAIDA)
    print(f"OK {SAIDA} ({tl.t:.1f}s)")


if __name__ == "__main__":
    vozes() if "--vozes" in sys.argv else (previa() if "--previa" in sys.argv else main())
