"""Short "QUAL É MAIOR? DUELO" (duelo-1), do vídeo 69 (videos/69-qual-e-maior).

Mesmo estilo DUELO do longo: dois cartões lado a lado (emoji + nome) com VS no meio; a pergunta fica no título
acima dos cartões. Na resposta o cartão certo brilha, o outro fica cinza, e os números aparecem em pílulas EMBAIXO
dos cartões (nada por cima, Patrick 2026-12-20). 4 duelos do longo. Sem abertura: a 1ª imagem já é a pergunta.
Transição SPLASH. Voz nova (automacao/voz.py). Fala final curta + "tem mais no canal".
Uso: py -3 build_short.py            (gera vozes que faltam e monta o Short)
     py -3 build_short.py --previa   (prancha com quadros para conferir)
"""
import json, math, os, sys, tempfile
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
SAIDA = os.path.join(HERE, "short-duelo-1.mp4")
V69 = os.path.join(QP, "videos", "69-qual-e-maior")
R69 = {r["n"]: r for r in json.load(open(os.path.join(V69, "itens.json"), encoding="utf-8"))}
CHAMADA = "A 3ª ENGANA TODO MUNDO!"   # s.CHAMADAS; diferente dos últimos 3 Shorts
MUSICA = os.path.join(QP, "musicas", "Carefree.mp3")
DUELOS = [8, 13, 24, 33]                 # falcão x F1, China x Índia, melancia x pepino, cachorro x macaco
COUNT = [4, 4, 4, 4]
CORES = [((40, 170, 90), (10, 80, 40)), ((240, 120, 30), (150, 40, 0)), ((200, 50, 140), (90, 15, 70)),
         ((40, 90, 210), (10, 20, 90))]
FALA_Q = ["A terceira engana todo mundo! Quem é mais rápido: carro de Fórmula 1 ou falcão mergulhando?",
          "Qual tem mais gente: China ou Índia?",
          "Qual tem mais água: melancia ou pepino?",
          "Última! Quem foi ao espaço primeiro: cachorro ou macaco?"]
FALA_R = ["O falcão!", "A Índia!", "O pepino! Enganou?", "O macaco, antes da Laika!"]
FINAL = "Comenta quantas acertou! Tem quarenta no canal!"
CARD_W, CARD_H = 470, 560
CX_L, CX_R, CY = 285, 795, 800
PILL_Y = 1160
COR_L, COR_R, VERDE = (40, 120, 230), (235, 90, 40), (40, 180, 80)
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
        im = Image.open(os.path.join(V69, "assets", "emoji", nome + ".png")).convert("RGBA")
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


def cartao(lado, cor, cinza=False):
    key = ("c", lado["nome"], cor, cinza)
    if key not in _cache:
        im = Image.new("RGBA", (CARD_W + 24, CARD_H + 24), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([14, 18, CARD_W + 14, CARD_H + 18], 40, fill=(0, 0, 0, 90))
        d.rounded_rectangle([0, 0, CARD_W, CARD_H], 40, fill=(255, 253, 246), outline=cor, width=14)
        e = emoji(lado["emoji"], 250)
        im.alpha_composite(e, (CARD_W // 2 - e.width // 2, 200 - e.height // 2))
        for tam in (60, 52, 46, 40):
            f = b.font(b.F_BLACK, tam)
            ls = wrap(d, lado["nome"], f, CARD_W - 50)
            if len(ls) <= 2 and all(d.textlength(x, font=f) <= CARD_W - 50 for x in ls):
                break
        lh = int(f.size * 1.12)
        y = 445 - lh * (len(ls) - 1) / 2
        for ln in ls:
            d.text((CARD_W // 2, y), ln, font=f, fill=(25, 30, 70), anchor="mm")
            y += lh
        if cinza:
            im = ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(0.15)).enhance(0.62)
        _cache[key] = im
    return _cache[key]


def colar(img, sp, cx, cy, sc=1.0):
    if sc != 1.0:
        sp = sp.resize((max(1, int(sp.width * sc)), max(1, int(sp.height * sc))), Image.BILINEAR)
    img.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))


def vs(img, t):
    d = ImageDraw.Draw(img)
    x, y, r = 540, CY, 66 * (1 + 0.05 * math.sin(t * 6))
    d.ellipse([x - r - 8, y - r - 8, x + r + 8, y + r + 8], fill=b.WHITE)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(220, 35, 50))
    d.text((x, y + 4), "VS", font=b.font(b.F_BLACK, 66), fill=b.WHITE, anchor="mm")


def base(k, titulo, cor=b.WHITE):
    key = ("base", k, titulo)
    if key not in _cache:
        r = R69[DUELOS[k]]
        img = s.fundo(*CORES[k], seed=k + 69).convert("RGBA")
        d = ImageDraw.Draw(img)
        b.selo(img, 540, 150, 1.0)
        s.texto(d, (540, 265), titulo, 66, cor, max_w=1000)
        s.pilula(d, 540, 370, f"{r['pergunta']}", b.NAVY, size=44, pad=34, h=80)
        s.pilula(d, 540, 455, f"DUELO {k + 1}/4", (220, 35, 50), size=34, pad=26, h=58)
        _cache[key] = img
    return _cache[key].copy()


def relogio(img, frac, count, t):
    cx, cy, rr = 250, 1530, 90
    d = ImageDraw.Draw(img)
    d.ellipse([cx - rr - 10, cy - rr - 10, cx + rr + 10, cy + rr + 10], fill=b.WHITE)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(30, 30, 60))
    if frac > 0.002:
        d.pieslice([cx - rr, cy - rr, cx + rr, cy + rr], -90, -90 + 360 * frac,
                   fill=(40, 200, 100) if frac > 0.3 else b.RED)
    d.ellipse([cx - rr + 22, cy - rr + 22, cx + rr - 22, cy + rr - 22], fill=(18, 16, 40))
    n = math.ceil(frac * count)
    d.text((cx, cy + 3), str(n) if n > 0 else "!", font=b.font(b.F_BLACK, 86), fill=b.WHITE, anchor="mm")


def pergunta_frames(k, fala):
    r = R69[DUELOS[k]]
    count = COUNT[k]
    titulo = CHAMADA if k == 0 else "QUAL GANHA?"
    for n in range(int((fala + count) * FPS)):
        t = n / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / count
        img = base(k, titulo, b.YELLOW if k == 0 else b.WHITE)
        u = min(1.0, eg.pula(min(1.0, t / 0.35))) if t < 0.4 and k > 0 else 1.0   # 1º quadro = capa limpa
        dx = int((1 - u) * 700)
        colar(img, cartao(r["lados"][0], COR_L), CX_L - dx + 12, CY + 12)
        colar(img, cartao(r["lados"][1], COR_R), CX_R + dx + 12, CY + 12)
        vs(img, t)
        relogio(img, frac, count, t)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("assustado", 18)
        b.put_palito(img, pose, 270, 640, 1690, int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(k, dur):
    r = R69[DUELOS[k]]
    c = r["certo"]
    for n in range(int(dur * FPS)):
        t = n / FPS
        img = base(k, r["lados"][c]["nome"] + "!", (90, 255, 140))
        d = ImageDraw.Draw(img)
        for j, (cx, cor) in enumerate(((CX_L, COR_L), (CX_R, COR_R))):
            lado = r["lados"][j]
            if j == c:
                sc = 1 + 0.06 * eg.pula(min(1.0, t / 0.35))
                gw, gh = CARD_W * sc / 2 + 14, CARD_H * sc / 2 + 14
                d.rounded_rectangle([cx - gw, CY - gh, cx + gw, CY + gh], 50, fill=(255, 240, 120))
                colar(img, cartao(lado, VERDE), cx + 12, CY + 12, sc)
            else:
                colar(img, cartao(lado, cor, cinza=True), cx + 12, CY + 12, 0.94)
            u = (t - 0.2 - 0.15 * j) / 0.3
            if u > 0:
                f = b.font(b.F_BLACK, 44)
                for tam in (44, 40, 36, 32):
                    f = b.font(b.F_BLACK, tam)
                    if d.textlength(lado["valor"], font=f) <= CARD_W - 40:
                        break
                w = min(CARD_W, d.textlength(lado["valor"], font=f) + 60) * min(1.0, u)
                d.rounded_rectangle([cx - w / 2, PILL_Y - 48, cx + w / 2, PILL_Y + 48], 48,
                                    fill=VERDE if j == c else (110, 110, 125), outline=b.WHITE, width=5)
                if u >= 0.8:
                    d.text((cx, PILL_Y + 3), lado["valor"], font=f, fill=b.WHITE, anchor="mm")
        vs(img, t)
        relogio(img, 0.0, 1, t)
        b.put_palito(img, "comemorando", 270, 640, 1690, -int(abs(18 * math.sin(t * 7))))
        if t < 0.15:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(110 * (1 - t / 0.15)))))
        yield img.convert("RGB")


def final_frames(dur):
    img = s.fundo((40, 90, 210), (10, 20, 90), seed=6).convert("RGBA")
    d = ImageDraw.Draw(img)
    s.texto(d, (540, 360), "QUANTOS", 110, b.WHITE)
    s.texto(d, (540, 490), "VOCÊ ACERTOU?", 110, b.YELLOW)
    d.rounded_rectangle([110, 610, 970, 750], 50, fill=b.RED, outline=b.WHITE, width=8)
    s.texto(d, (540, 680), "COMENTA AÍ!", 80, b.WHITE, max_w=820)
    s.texto(d, (540, 860), "40 DUELOS NO CANAL:", 60, b.WHITE, max_w=900)
    b.selo(img, 540, 960, 1.3)
    b.put_palito(img, "apontando", 380, 540, 1500)
    for n in range(int(dur * FPS)):
        yield img.convert("RGB")


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    ims = []
    for k in (0, 2, 3):
        pf = list(pergunta_frames(k, 1.5))
        ims += [pf[0], pf[int(3.0 * FPS)], list(resposta_frames(k, 2.0))[-1]]
    ims.append(list(final_frames(0.5))[5])
    sheet = Image.new("RGB", (len(ims) * 370, 640), (25, 25, 25))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((360, 640)), (i * 370, 0))
    sheet.save(os.path.join(out, "prancha.jpg"), quality=85)
    print(out)


def main():
    vozes()
    tmp = tempfile.mkdtemp(prefix="short_duelo_")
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
    previa() if "--previa" in sys.argv else main()
