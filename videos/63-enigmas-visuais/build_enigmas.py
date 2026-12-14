"""Quiz Palito — vídeo 63 "ENIGMAS VISUAIS" (estilo DETETIVE, sem alternativas A/B/C, ~11 min).

Formato da referência ("15 Enigmas Visuais para Mentes Afiadas!"): uma CENA ILUSTRADA (Google Flow) com 4
personagens numerados 1-4, a pergunta numa faixa VERMELHA no topo ("QUEM ESTÁ COLANDO?"), tempo para achar a pista
e a resposta com o número certo em verde, os outros escurecidos e a PISTA numa linha. Sem fonte nem explicação.
Estilo novo (o 62 foi palco/emojis): quadro de investigação com a cena numa moldura à esquerda e uma coluna à
direita com o Palito detetive (lupa), cronômetro de lupa e o placar "ENIGMA n/30".
Cenas: assets/cenas/eNN.jpg (16:9). Se faltar, usa uma cena PROVISÓRIA desenhada por código (só para a prévia).
Uso: py -3 build_enigmas.py            (monta quiz-palito-enigmas-visuais.mp4)
     py -3 build_enigmas.py --previa   (prancha em previa/)
     py -3 build_enigmas.py --duracao
"""
import json, math, os, random, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
VIDEOS = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(VIDEOS, "modelo-opcoes"))
import opcoes as op
import humano as hu
import engaja as eg
import motion
from opcoes import b, nd, W, H, FPS

R = json.load(open(os.path.join(HERE, "enigmas.json"), encoding="utf-8"))
TOTAL = len(R)
A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "quiz-palito-enigmas-visuais.mp4")
MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Sneaky Snitch.mp3")
GANCHO = "SÓ DETETIVE DE VERDADE\nACERTA OS 30!"
CURTIR_DEPOIS = 3
COUNT = 10
CENA = (40, 175, 1500, 996)          # moldura da cena (16:9 = 1460x821)
COL = 1710                           # centro da coluna da direita
TIMER = (COL - 20, 560, 110)
NIVEL_COR = {"FÁCIL": (40, 170, 90), "MÉDIO": (240, 150, 20), "DIFÍCIL": (220, 40, 50)}
FUNDO = ((60, 40, 30), (25, 15, 10))  # mesa de detetive (madeira escura)
eg.TXT["pergunta"] = "ENIGMA"
eg.TXT["ultima"] = ("ÚLTIMO", "ENIGMA", "O MAIS DIFÍCIL!")
_cache = {}
if not os.path.exists(MUSICA):
    MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Carefree.mp3")


# ---------- cena ----------
def cena_provisoria(r):
    """Cena desenhada por código só para a prévia (a final vem do Google Flow)."""
    img = b.gradient((150, 200, 240), (235, 225, 200)).convert("RGBA")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 760, W, H], fill=(190, 150, 110))
    for i in range(4):
        cx = int(W * (0.125 + 0.25 * i))
        b.put_palito(img, "pensando" if i + 1 != r["resposta"] else "maos_na_cintura", 560, cx, 1000)
    d.text((W / 2, 120), "CENA PROVISÓRIA (Google Flow)", font=b.font(b.F_BLACK, 60), fill=(120, 120, 120), anchor="mm")
    d.text((W / 2, 200), r["pista"].upper(), font=b.font(b.F_BOLD, 44), fill=(150, 150, 150), anchor="mm")
    return img.convert("RGB")


def cena(r):
    k = ("cena", r["n"])
    if k not in _cache:
        p = A(os.path.join("cenas", f"e{r['n']:02d}.jpg"))
        im = Image.open(p).convert("RGB") if os.path.exists(p) else cena_provisoria(r)
        w, h = CENA[2] - CENA[0], CENA[3] - CENA[1]
        _cache[k] = ImageOps.fit(im, (w, h), Image.LANCZOS).convert("RGBA")
    return _cache[k]


def posicoes(r):
    """Centro das bolinhas 1-4 dentro da cena (proporção 0-1); padrão: espaçadas, perto do topo."""
    w, h = CENA[2] - CENA[0], CENA[3] - CENA[1]
    ps = r.get("nums") or [[0.125 + 0.25 * i, 0.16] for i in range(4)]
    return [(CENA[0] + x * w, CENA[1] + y * h) for x, y in ps]


def faixas(r):
    """Faixa horizontal (x0, x1) de cada personagem, para escurecer os errados na resposta."""
    w = CENA[2] - CENA[0]
    fx = r.get("faixas") or [[0.25 * i, 0.25 * (i + 1)] for i in range(4)]
    return [(CENA[0] + a * w, CENA[0] + c * w) for a, c in fx]


def bolinha(n, cor, borda=b.WHITE, tam=92):
    k = ("bol", n, cor, borda, tam)
    if k not in _cache:
        im = Image.new("RGBA", (tam + 16, tam + 16), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.ellipse([4, 8, tam + 12, tam + 16], fill=(0, 0, 0, 90))
        d.ellipse([2, 2, tam + 10, tam + 10], fill=borda)
        d.ellipse([10, 10, tam + 2, tam + 2], fill=cor)
        d.text(((tam + 12) / 2, (tam + 12) / 2 + 2), str(n), font=b.font(b.F_BLACK, int(tam * 0.62)), fill=b.WHITE,
               anchor="mm")
        _cache[k] = im
    return _cache[k]


# ---------- quadro ----------
def fundo(t=0.0):
    if "fundo" not in _cache:
        g = b.gradient(*FUNDO).convert("RGBA")
        d = ImageDraw.Draw(g)
        rnd = random.Random(63)
        for _ in range(70):                                               # veios da madeira
            y = rnd.randint(150, H)
            d.line([(0, y), (W, y + rnd.randint(-20, 20))], fill=(80, 55, 40), width=rnd.randint(1, 3))
        _cache["fundo"] = g
    return _cache["fundo"].copy()


def faixa_pergunta(img, r, s=1.0):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 150], fill=(215, 25, 30))
    d.rectangle([0, 146, W, 156], fill=(140, 10, 15))
    txt = r["pergunta"]
    palavras = txt.split()
    f = nd.fit(d, txt, int(96 * s), 1800)
    # última palavra em amarelo (como na referência)
    a, z = " ".join(palavras[:-1]) + " ", palavras[-1]
    wa, wz = d.textlength(a, font=f), d.textlength(z, font=f)
    x0 = W / 2 - (wa + wz) / 2
    d.text((x0, 78), a, font=f, fill=b.WHITE, anchor="lm", stroke_width=6, stroke_fill=(90, 0, 0))
    d.text((x0 + wa, 78), z, font=f, fill=b.YELLOW, anchor="lm", stroke_width=6, stroke_fill=(90, 0, 0))


def moldura(img, r):
    x0, y0, x1, y1 = CENA
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x0 - 14, y0 - 14, x1 + 14, y1 + 14], 26, fill=b.WHITE)
    img.alpha_composite(cena(r), (x0, y0))


def coluna(img, r):
    d = ImageDraw.Draw(img)
    cor = NIVEL_COR[r["nivel"]]
    d.rounded_rectangle([COL - 175, 190, COL + 175, 270], 40, fill=cor, outline=b.WHITE, width=5)
    d.text((COL, 231), r["nivel"], font=b.font(b.F_BLACK, 50), fill=b.WHITE, anchor="mm")
    d.rounded_rectangle([COL - 175, 290, COL + 175, 370], 40, fill=(30, 20, 15), outline=b.WHITE, width=5)
    d.text((COL, 331), f"ENIGMA {r['n']}/{TOTAL}", font=nd.fit(d, f"ENIGMA {r['n']}/{TOTAL}", 46, 320),
           fill=b.YELLOW, anchor="mm")


def timer(img, frac, t):
    """Cronômetro em forma de LUPA: o vidro esvazia; o cabo aponta para baixo à direita."""
    cx, cy, rr = TIMER
    d = ImageDraw.Draw(img)
    d.line([(cx + rr * 0.6, cy + rr * 0.6), (cx + rr * 1.25, cy + rr * 1.25)], fill=(70, 40, 20), width=40)
    d.ellipse([cx - rr - 16, cy - rr - 16, cx + rr + 16, cy + rr + 16], fill=(60, 60, 70))
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(220, 240, 255))
    if frac > 0.002:
        c = (40, 190, 100) if frac > 0.3 else b.RED
        d.pieslice([cx - rr, cy - rr, cx + rr, cy + rr], -90, -90 + 360 * frac, fill=c)
    d.ellipse([cx - rr + 26, cy - rr + 26, cx + rr - 26, cy + rr - 26], fill=(235, 245, 255))
    n = math.ceil(frac * COUNT)
    sc = 1 + (0.15 * abs(math.sin(t * math.pi)) if 0 < frac < 0.3 else 0)
    d.text((cx, cy + 4), str(n) if n > 0 else "!", font=b.font(b.F_BLACK, int(110 * sc)), fill=b.NAVY, anchor="mm")


def palito(img, pose, dy=0):
    b.put_palito(img, pose, 330, COL + 10, 1065 + dy)


def pergunta_frames(r, fala, count, gancho=None):
    tot = fala + count
    ps = posicoes(r)
    for i in range(int(tot * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / count
        img = fundo(t)
        moldura(img, r)
        for j, (x, y) in enumerate(ps):
            op.colar(img, bolinha(j + 1, b.RED), x, y + 4 * math.sin(t * 3 + j), op.pula((t - 0.25 - 0.12 * j) / 0.3))
        faixa_pergunta(img, r, min(1.0, 0.6 + t / 0.5))
        coluna(img, r)
        timer(img, frac, t)
        pose, mexe = ("pensando", 4) if frac > 0.3 else ("assustado", 16)
        palito(img, pose, int(6 * math.sin(t * mexe)))
        if gancho:
            eg.faixa_gancho(img, (CENA[0] + CENA[2]) / 2, 900, gancho, t, max(fala, 3.0), larg=1300, size=62)
        yield op.zoom(img, 1.0 + 0.015 * t / tot).convert("RGB")


def resposta_frames(r, d):
    ps, fx = posicoes(r), faixas(r)
    certo = r["resposta"] - 1
    for i in range(int(d * FPS)):
        tt = i / FPS
        img = fundo(tt)
        moldura(img, r)
        u = min(1.0, tt / 0.4)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        for j, (a, z) in enumerate(fx):                                   # escurece os errados
            if j != certo:
                dl.rectangle([a, CENA[1], z, CENA[3]], fill=(0, 0, 0, int(150 * u)))
        img.alpha_composite(lay)
        dd = ImageDraw.Draw(img)
        a, z = fx[certo]
        dd.rounded_rectangle([a + 4, CENA[1] + 4, z - 4, CENA[3] - 4], 20, outline=(60, 230, 110), width=10)
        for j, (x, y) in enumerate(ps):
            if j == certo:
                op.colar(img, bolinha(j + 1, (30, 170, 70), tam=120), x, y, op.pula(tt / 0.35) * (1 + 0.06 * math.sin(tt * 6)))
            else:
                op.colar(img, bolinha(j + 1, (110, 110, 110)), x, y, 0.85)
        # pista em uma linha
        s = op.pula((tt - 0.25) / 0.35)
        if s > 0.02:
            txt = "PISTA: " + r["pista"].upper()
            lay = Image.new("RGBA", (1300, 76), (0, 0, 0, 0))   # embaixo da moldura: não cobre a pista
            dl = ImageDraw.Draw(lay)
            dl.rounded_rectangle([4, 4, 1296, 72], 34, fill=b.YELLOW, outline=b.NAVY, width=6)
            dl.text((650, 39), txt, font=nd.fit(dl, txt, 46, 1220), fill=b.NAVY, anchor="mm")
            op.colar(img, lay, (CENA[0] + CENA[2]) / 2, 1041, s)
        faixa_pergunta(img, r)
        coluna(img, r)
        eg.mais_um(img, COL - 40, 560, tt, size=40)
        palito(img, "comemorando", -int(abs(20 * math.sin(tt * 7))))
        if tt < 0.2:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(140 * (1 - tt / 0.2)))))
        z = 1.06 - 0.05 * min(1, tt / 0.5) if tt < 0.5 else 1.01 + 0.015 * tt / d
        yield op.zoom(img, z).convert("RGB")


def nivel_frames(r, d):
    c1 = NIVEL_COR[r["nivel"]]
    c2 = tuple(int(c * 0.35) for c in c1)
    for i in range(int(d * FPS)):
        t = i / FPS
        img = nd.burst(c1, c2, t * 10).convert("RGBA")
        dd = ImageDraw.Draw(img)
        s = max(0.1, min(1.0, eg.pula(t / 0.4)))
        b.text_outline(dd, (720, 300), "NÍVEL", b.font(b.F_BLACK, int(130 * s)), b.WHITE, w=12)
        b.text_outline(dd, (720, 500), r["nivel"], nd.fit(dd, r["nivel"], int(200 * s), 1250), b.YELLOW, w=16)
        op.colar(img, nd.emoji("\U0001F50D", 150), 720, 720, s * (1 + 0.08 * math.sin(t * 8)))
        b.selo(img, 720, 960, 1.0)
        b.put_palito(img, "maos_na_cintura", 600, 1620, 1060 + int((1 - s) * 500), int(5 * math.sin(t * 6)))
        yield img.convert("RGB")


def intro_frames(d):
    fotos = [cena(R[k]).convert("RGB").resize((300, 300 * 821 // 1460)) for k in (0, 10, 20)]
    fotos = [ImageOps.fit(f, (300, 300)).convert("RGBA") for f in fotos]
    return op.intro_rapida("ENIGMAS VISUAIS", "VOCÊ É DETETIVE?", d, fotos=fotos, cor=2,
                           abertura=os.path.join(HERE, "abertura.jpg"))


dur = lambda p: b.duration(p) if os.path.exists(p) else 1.5


def duracao():
    t = dur(A("intro.mp3")) + 0.4
    for r in R:
        n = r["n"]
        if n > 1 and r["nivel"] != R[n - 2]["nivel"]:
            t += dur(A(f"nivel{n}.mp3")) + 0.9 + 1.0
        t += 1.0 + dur(A(f"q{n}.mp3")) + 0.3 + COUNT + dur(A(f"p{n}.mp3")) + 1.0
    t += dur(A("curtir.mp3")) + 0.3 + 1.6 + dur(A("espero.mp3")) + 0.6
    t += dur(A("ultima.mp3")) + 0.8
    return t + dur(A("outro.mp3")) + 1.8


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    fr = [list(intro_frames(2.5))[40]]
    for k in (0, 10, 20, 29):
        r = R[k]
        fala = dur(A(f"q{r['n']}.mp3")) + 0.3
        if k in (10, 20):
            fr.append(list(nivel_frames(r, 1.0))[-1])
        pf = list(pergunta_frames(r, fala, COUNT, GANCHO if k == 0 else None))
        fr += [pf[20], pf[int((fala + COUNT - 2) * FPS)]]
        fr.append(list(resposta_frames(r, 2.5))[-1])
    fr.append(list(hu.curtir_frames(3.0, 1.0))[-1])
    fr.append(list(hu.inscreva_frames(1.0))[-1])
    cols = 3
    th = [f.resize((640, 360), Image.LANCZOS) for f in fr]
    pr = Image.new("RGB", (cols * 650, math.ceil(len(th) / cols) * 370), "black")
    for i, f in enumerate(th):
        pr.paste(f, ((i % cols) * 650, (i // cols) * 370))
    pr.save(os.path.join(out, "prancha.jpg"), quality=88)
    print(out, f"duração estimada {duracao():.0f}s")


def main():
    tmp = tempfile.mkdtemp(prefix="quiz_enigmas_")
    sfx = hu.make_sfx(tmp)
    video = os.path.join(tmp, "video.mp4")
    tl = b.Timeline(video)
    marcas = {}
    di = dur(A("intro.mp3")) + 0.4
    tl.sound(A("intro.mp3"), at=0.15)
    ultimo = None
    for f in intro_frames(di):
        tl.frame(f)
        ultimo = f
    for r in R:
        n = r["n"]
        if n == 1 or r["nivel"] != R[n - 2]["nivel"]:
            marcas[str(n)] = tl.t
        if n > 1 and r["nivel"] != R[n - 2]["nivel"]:
            v = A(f"nivel{n}.mp3")
            fr = list(nivel_frames(r, dur(v) + 0.9))
            motion.sons(tl, sfx, "splash")
            for f in motion.transicao(ultimo, fr[0], "splash"):
                tl.frame(f)
            tl.sound(sfx["acerto"], at=tl.t + 0.1, vol=0.5)
            tl.sound(v, at=tl.t + 0.3)
            for f in fr:
                tl.frame(f)
                ultimo = f
            print(f"nível {r['nivel']} ({tl.t / 60:.1f} min)", flush=True)
        final = n == TOTAL
        if final:
            for f in hu.ultima(tl, sfx, A("ultima.mp3")):
                tl.frame(f)
                ultimo = f
        fala = dur(A(f"q{n}.mp3")) + 0.3
        gancho = GANCHO if n == 1 else None
        primeiro = next(pergunta_frames(r, fala, COUNT, gancho))
        motion.sons(tl, sfx, "splash")
        for f in motion.transicao(ultimo, primeiro, "splash", n=n, total=TOTAL):
            tl.frame(f)
        t0 = tl.t
        tl.sound(A(f"q{n}.mp3"), at=t0 + 0.1)
        op.sons_pergunta(tl, sfx, t0, fala=fala, count=COUNT, entrada=False)
        if final:
            for k in range(int((fala + COUNT) / 0.8)):
                tl.sound(sfx["coracao"], at=t0 + k * 0.8, vol=0.6)
        for f in pergunta_frames(r, fala, COUNT, gancho):
            tl.frame(f)
        tl.sound(A(f"p{n}.mp3"), at=tl.t + 0.3)
        for f in resposta_frames(r, dur(A(f"p{n}.mp3")) + 1.0):
            tl.frame(f)
            ultimo = f
        if n == CURTIR_DEPOIS:
            for f in hu.curtir(tl, sfx, A("curtir.mp3"), A("espero.mp3")):
                tl.frame(f)
                ultimo = f
        print(f"enigma {n} ({tl.t / 60:.1f} min)", flush=True)
    marcas["final"] = tl.t
    for f in hu.inscreva(tl, sfx, A("outro.mp3")):
        tl.frame(f)
    total = tl.t
    tl.close()
    json.dump(marcas, open(os.path.join(HERE, "tempos.json"), "w", encoding="utf-8"), indent=1)
    nd.HERE, nd.SAIDA = HERE, SAIDA
    nd.A = lambda x: MUSICA if x == "musica.mp3" else A(x)
    nd.mixar(tl, video, total)
    print(f"OK {SAIDA} ({total:.1f}s)")


if __name__ == "__main__":
    if "--duracao" in sys.argv:
        print(f"{duracao():.1f}s")
    elif "--previa" in sys.argv:
        previa()
    else:
        main()
