"""Short "VERDADE OU MENTIRA?" (verdade-1), do vídeo 68 (videos/68-verdade-ou-mentira).

Mesmo estilo CADERNO do longo: a frase escrita numa folha pautada com espiral e o emoji do assunto; embaixo da
folha os botões VERDADE e MENTIRA, o cronômetro e o Palito. 4 frases do longo (uma de cada parte).
REGRA (Patrick, 2026-12-20): nada por cima da folha. A chamada fica no título acima dela; a explicação aparece de
caneta vermelha no espaço livre da folha, embaixo da frase. Sem abertura: a 1ª imagem já é a pergunta.
Transição SPLASH. Voz nova (automacao/voz.py). Fala final curta + "o quiz completo tá no canal".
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
sys.path.insert(0, os.path.join(QP, "automacao"))
from voz import falar

A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "short-verdade-1.mp4")
V68 = os.path.join(QP, "videos", "68-verdade-ou-mentira")
R68 = {r["n"]: r for r in json.load(open(os.path.join(V68, "itens.json"), encoding="utf-8"))}
CHAMADA = "APOSTO QUE VOCÊ ERRA UMA!"   # s.CHAMADAS; diferente dos últimos 3 Shorts
MUSICA = os.path.join(QP, "musicas", "Wallpaper.mp3")
FRASES = [7, 12, 23, 33]                 # tubarão, 10% do cérebro, Muralha da China, Vênus
COUNT = [4, 4, 4, 4]
CORES = [((255, 150, 40), (200, 70, 0)), ((230, 70, 120), (130, 20, 70)), ((30, 160, 170), (10, 70, 90)),
         ((70, 60, 200), (20, 15, 90))]
FALA_Q = ["Aposto que você erra uma! O tubarão é um peixe.",
          "A gente só usa dez por cento do cérebro.",
          "Dá pra ver a Muralha da China da Lua, a olho nu.",
          "Última! Vênus demora mais pra girar em si mesmo que pra dar a volta no Sol."]
FALA_R = ["Verdade! É peixe, com esqueleto de cartilagem!", "Mentira! A gente usa o cérebro todo!",
          "Mentira! Ela é fina demais pra ver de lá!", "Verdade! Ele gira devagarzinho!"]
FINAL = "Comenta quantas acertou! Tem mais no canal!"
CAD = (50, 410, 1030, 1190)
CX = 590
VERDE, VERMELHO, CANETA, TINTA = (40, 180, 80), (225, 55, 55), (210, 30, 40), (25, 35, 90)
BOT_V, BOT_M = (60, 1230, 525, 1360), (555, 1230, 1020, 1360)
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
        im = Image.open(os.path.join(V68, "assets", "emoji", nome + ".png")).convert("RGBA")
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


def base(k, titulo, cor=b.WHITE):
    key = ("base", k, titulo)
    if key not in _cache:
        r = R68[FRASES[k]]
        img = s.fundo(*CORES[k], seed=k + 68).convert("RGBA")
        d = ImageDraw.Draw(img)
        b.selo(img, 540, 160, 1.0)
        s.texto(d, (540, 265), titulo, 66, cor, max_w=1000)
        s.pilula(d, 540, 355, f"{r['parte_nome']}  •  {k + 1}/4", b.NAVY, size=38, pad=30, h=66)
        x0, y0, x1, y1 = CAD
        d.rounded_rectangle([x0 + 8, y0 + 12, x1 + 8, y1 + 12], 30, fill=(0, 0, 0, 80))
        d.rounded_rectangle(CAD, 30, fill=(255, 253, 244), outline=b.NAVY, width=6)
        for y in range(y0 + 110, y1 - 20, 68):
            d.line([(x0 + 6, y), (x1 - 6, y)], fill=(150, 190, 235), width=3)
        d.line([(x0 + 110, y0 + 6), (x0 + 110, y1 - 6)], fill=(235, 110, 110), width=4)
        for y in range(y0 + 50, y1 - 20, 78):
            d.ellipse([x0 + 28, y - 13, x0 + 54, y + 13], fill=(60, 60, 80))
        e = emoji(r["emoji"], 190)
        img.alpha_composite(e, (CX - e.width // 2, 560 - e.height // 2))
        for tam in (78, 70, 62, 56):
            f = b.font(b.F_BLACK, tam)
            ls = wrap(d, r["frase"], f, 840)
            if len(ls) <= 4:
                break
        lh = int(f.size * 1.2)
        y = 820 - lh * (len(ls) - 1) / 2
        for ln in ls:
            d.text((CX, y), ln, font=f, fill=TINTA, anchor="mm")
            y += lh
        _cache[key] = img
    return _cache[key].copy()


def botao(img, box, txt, cor, sc=1.0, apagado=False, brilho=False):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    w, h = (x1 - x0) * sc / 2, (y1 - y0) * sc / 2
    d = ImageDraw.Draw(img)
    if apagado:
        cor = (120, 120, 130)
    if brilho:
        d.rounded_rectangle([cx - w - 14, cy - h - 14, cx + w + 14, cy + h + 14], 50, fill=(255, 255, 160))
    d.rounded_rectangle([cx - w + 6, cy - h + 10, cx + w + 6, cy + h + 10], 44, fill=(0, 0, 0, 70))
    d.rounded_rectangle([cx - w, cy - h, cx + w, cy + h], 44, fill=cor, outline=b.WHITE, width=7)
    f = b.font(b.F_BLACK, int(70 * sc))
    d.text((cx, cy + 3), txt, font=f, fill=(220, 220, 225) if apagado else b.WHITE, anchor="mm")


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
    count = COUNT[k]
    total = fala + count
    titulo = CHAMADA if k == 0 else "VERDADE OU MENTIRA?"
    for n in range(int(total * FPS)):
        t = n / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / count
        img = base(k, titulo, b.YELLOW if k == 0 else b.WHITE)
        botao(img, BOT_V, "VERDADE", VERDE, 1 + 0.04 * max(0, math.sin(t * 4)))
        botao(img, BOT_M, "MENTIRA", VERMELHO, 1 + 0.04 * max(0, math.sin(t * 4 + math.pi)))
        relogio(img, frac, count, t)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("assustado", 18)
        b.put_palito(img, pose, 270, 640, 1690, int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(k, dur):
    r = R68[FRASES[k]]
    v = r["verdade"]
    for n in range(int(dur * FPS)):
        t = n / FPS
        img = base(k, "É VERDADE!" if v else "É MENTIRA!", (90, 255, 140) if v else (255, 130, 130))
        d = ImageDraw.Draw(img)
        f = b.font(b.F_BLACK, 52)
        ls = wrap(d, r["expl"], f, 820)
        m = max(0, int((t - 0.2) * 45))
        y = 1125 - 64 * (len(ls) - 1)
        for ln in ls:
            if m <= 0:
                break
            d.text((CX - d.textlength(ln, font=f) / 2, y), ln[:m], font=f, fill=CANETA, anchor="lm")
            m -= len(ln) + 1
            y += 64
        sc = 1 + 0.1 * eg.pula(t / 0.35)
        botao(img, BOT_V, "VERDADE", VERDE, sc if v else 0.92, apagado=not v, brilho=v)
        botao(img, BOT_M, "MENTIRA", VERMELHO, 0.92 if v else sc, apagado=v, brilho=not v)
        relogio(img, 0.0, 1, t)
        b.put_palito(img, "comemorando", 270, 640, 1690, -int(abs(18 * math.sin(t * 7))))
        if t < 0.15:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(110 * (1 - t / 0.15)))))
        yield img.convert("RGB")


def final_frames(dur):
    img = s.fundo((70, 60, 200), (20, 15, 90), seed=5).convert("RGBA")
    d = ImageDraw.Draw(img)
    s.texto(d, (540, 360), "QUANTAS", 110, b.WHITE)
    s.texto(d, (540, 490), "VOCÊ ACERTOU?", 110, b.YELLOW)
    d.rounded_rectangle([110, 610, 970, 750], 50, fill=b.RED, outline=b.WHITE, width=8)
    s.texto(d, (540, 680), "COMENTA AÍ!", 80, b.WHITE, max_w=820)
    s.texto(d, (540, 860), "40 FRASES NO CANAL:", 60, b.WHITE, max_w=900)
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
        ims += [pf[0], pf[int(3.0 * FPS)], list(resposta_frames(k, 2.0))[-1]]
    ims.append(list(final_frames(0.5))[5])
    sheet = Image.new("RGB", (len(ims) * 370, 640), (25, 25, 25))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((360, 640)), (i * 370, 0))
    sheet.save(os.path.join(out, "prancha.jpg"), quality=85)
    print(out)


def main():
    vozes()
    tmp = tempfile.mkdtemp(prefix="short_verdade_")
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
        for f in resposta_frames(k, s.duracao(a) + 0.35):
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
