"""Quiz Palito — vídeo 64 "ENIGMAS VISUAIS 2" (mais difícil que o 63; estilo CINEMA + LUPA, 8 s por enigma).

Mesmo formato da referência (cena com 4 personagens numerados, achar quem fez), mas com cara nova (o 63 foi
"detetive": mesa de madeira, cena numa moldura à esquerda e coluna à direita):
- cena em TELA CHEIA (imagens do Google Flow em estilo filme de animação 3D, resolução nativa);
- barra de vidro escuro no topo com a pergunta (última palavra em ciano) e o selo do nível (ATENTO/ESPERTO/MESTRE);
- cronômetro em ANEL no canto de baixo à direita, 8 s (Patrick, 2026-12-15: "coloca 8 segundos");
- resposta: os errados escurecem, o número certo fica verde e uma LUPA gigante aparece em cima da pista,
  ampliando o detalhe; a pista em uma linha no lugar da pergunta.
Cenas: assets/cenas/eNN.jpg. Posições (números, faixas, lupa) em enigmas.json (gerado por enigmas.py).
Uso: py -3 build_enigmas.py            (monta quiz-palito-enigmas-visuais-2.mp4)
     py -3 build_enigmas.py --previa   (prancha em previa/)
     py -3 build_enigmas.py --duracao
"""
import json, math, os, sys, tempfile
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
SAIDA = os.path.join(HERE, "quiz-palito-enigmas-visuais-2.mp4")
MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Wallpaper.mp3")
GANCHO = "AGORA É MAIS DIFÍCIL!\nVOCÊ ACHA AS 30 PISTAS?"
CURTIR_DEPOIS = 3
COUNT = 8.0
TOPO = 150
NIVEL_COR = {"ATENTO": (30, 150, 230), "ESPERTO": (245, 140, 20), "MESTRE": (200, 40, 160)}
CIANO = (90, 230, 255)
NUM_COR = (120, 60, 220)               # bolinhas roxas (no 63 eram vermelhas)
VERDE = (30, 180, 80)
LUPA_R, LUPA_Z = 185, 2.2
TIMER = (1795, 950, 82)
eg.TXT["pergunta"] = "ENIGMA"
eg.TXT["ultima"] = ("ÚLTIMO", "ENIGMA", "O MAIS DIFÍCIL!")
_cache = {}


# ---------- cena ----------
def cena_img(r):
    p = A(os.path.join("cenas", f"e{r['n']:02d}.jpg"))
    if os.path.exists(p):
        return Image.open(p).convert("RGB")
    im = b.gradient((150, 200, 240), (235, 225, 200))
    ImageDraw.Draw(im).text((W / 2, H / 2), "CENA PROVISÓRIA", font=b.font(b.F_BLACK, 80), fill=(120, 120, 120),
                            anchor="mm")
    return im


def cena(r):
    """Só a cena atual fica em cache (imagens grandes: não acumular, ver CLAUDE.md)."""
    if _cache.get("cena_n") != r["n"]:
        _cache["cena_n"] = r["n"]
        _cache["cena"] = ImageOps.fit(cena_img(r), (W, H), Image.LANCZOS).convert("RGBA")
        _cache["escura"] = None
    return _cache["cena"]


def posicoes(r):
    """Bolinha logo acima da cabeça; se a cabeça encosta na barra do topo, vai para o lado da cabeça."""
    ps = []
    for x, t in r["nums"]:
        y = t * H - 48
        if y < TOPO + 52:
            ps.append((x * W - 95, max(TOPO + 52, t * H + 40)))
        else:
            ps.append((x * W, y))
    return ps


def faixas(r):
    return [(a * W, c * W) for a, c in r["faixas"]]


def bolinha(n, cor, tam=84):
    k = ("bol", n, cor, tam)
    if k not in _cache:
        im = Image.new("RGBA", (tam + 16, tam + 16), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.ellipse([4, 9, tam + 12, tam + 16], fill=(0, 0, 0, 110))
        d.ellipse([2, 2, tam + 10, tam + 10], fill=b.WHITE)
        d.ellipse([9, 9, tam + 3, tam + 3], fill=cor)
        d.text(((tam + 12) / 2, (tam + 12) / 2 + 2), str(n), font=b.font(b.F_BLACK, int(tam * 0.62)), fill=b.WHITE,
               anchor="mm")
        _cache[k] = im
    return _cache[k]


# ---------- quadro ----------
def barra_topo(img, r, txt=None, cor_ult=CIANO, s=1.0):
    """Barra de vidro escuro com o selo do nível à esquerda, a pergunta no meio e ENIGMA n/30 à direita."""
    if "barra" not in _cache:
        lay = Image.new("RGBA", (W, TOPO + 30), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for y in range(TOPO + 30):
            a = 205 if y < TOPO else int(205 * (1 - (y - TOPO) / 30))
            d.line([(0, y), (W, y)], fill=(10, 12, 30, a))
        _cache["barra"] = lay
    img.alpha_composite(_cache["barra"])
    d = ImageDraw.Draw(img)
    cor = NIVEL_COR[r["nivel"]]
    d.rounded_rectangle([24, 40, 264, 110], 35, fill=cor, outline=b.WHITE, width=4)
    d.text((144, 76), r["nivel"], font=nd.fit(d, r["nivel"], 44, 210), fill=b.WHITE, anchor="mm")
    t2 = f"{r['n']}/{TOTAL}"
    d.rounded_rectangle([W - 210, 40, W - 24, 110], 35, fill=(255, 255, 255, 40), outline=b.WHITE, width=4)
    d.text((W - 117, 76), t2, font=b.font(b.F_BLACK, 46), fill=b.YELLOW, anchor="mm")
    txt = txt or r["pergunta"]
    pal = txt.split()
    f = nd.fit(d, txt, int(78 * s), 1330)
    a_, z_ = " ".join(pal[:-1]) + " ", pal[-1]
    wa, wz = d.textlength(a_, font=f), d.textlength(z_, font=f)
    x0 = W / 2 - (wa + wz) / 2
    d.text((x0, 76), a_, font=f, fill=b.WHITE, anchor="lm", stroke_width=4, stroke_fill=(0, 0, 0))
    d.text((x0 + wa, 76), z_, font=f, fill=cor_ult, anchor="lm", stroke_width=4, stroke_fill=(0, 0, 0))


def timer(img, frac, t):
    """Anel que esvazia (azul -> vermelho), número grande no meio."""
    cx, cy, rr = TIMER
    d = ImageDraw.Draw(img)
    d.ellipse([cx - rr - 12, cy - rr - 12, cx + rr + 12, cy + rr + 12], fill=(10, 12, 30))
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(60, 65, 90), width=18)
    if frac > 0.002:
        c = CIANO if frac > 0.3 else (255, 60, 60)
        d.arc([cx - rr, cy - rr, cx + rr, cy + rr], -90, -90 + 360 * frac, fill=c, width=18)
    n = math.ceil(frac * COUNT)
    sc = 1 + (0.18 * abs(math.sin(t * math.pi)) if 0 < frac < 0.3 else 0)
    d.text((cx, cy + 3), str(n) if n > 0 else "!", font=b.font(b.F_BLACK, int(92 * sc)),
           fill=b.WHITE if frac > 0.3 else (255, 90, 90), anchor="mm")


def palito(img, pose, dy=0):
    b.put_palito(img, pose, 250, 105, 1075 + dy)


def pergunta_frames(r, fala, count, gancho=None):
    tot = fala + count
    ps = posicoes(r)
    base = cena(r)
    for i in range(int(tot * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / count
        img = base.copy()
        for j, (x, y) in enumerate(ps):
            op.colar(img, bolinha(j + 1, NUM_COR), x, y + 4 * math.sin(t * 3 + j), op.pula((t - 0.25 - 0.12 * j) / 0.3))
        barra_topo(img, r, s=min(1.0, 0.6 + t / 0.5))
        timer(img, frac, t)
        palito(img, "pensando", int(6 * math.sin(t * (4 if frac > 0.3 else 14))))
        if gancho:
            eg.faixa_gancho(img, W / 2, 600, gancho, t, max(fala, 3.0), larg=1250, size=70)
        yield op.zoom(img, 1.0 + 0.025 * t / tot).convert("RGB")


def lupa(img, r, s):
    """Lupa gigante em cima da pista, mostrando o detalhe ampliado LUPA_Z vezes."""
    lx, ly, _ = r["lupa"]
    px, py = lx * W, ly * H
    rr = int(LUPA_R * s)
    if rr < 8:
        return
    src = cena(r)
    lado = LUPA_R * 2 / LUPA_Z
    crop = src.crop((int(px - lado / 2), int(py - lado / 2), int(px + lado / 2), int(py + lado / 2)))
    crop = crop.resize((rr * 2, rr * 2), Image.LANCZOS)
    mask = Image.new("L", (rr * 2, rr * 2), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, rr * 2 - 1, rr * 2 - 1], fill=255)
    cx = min(max(px, rr + 30), W - rr - 30)
    cy = min(max(py, TOPO + rr + 20), H - rr - 20)
    d = ImageDraw.Draw(img)
    ang = math.radians(45)
    hx, hy = cx + (rr + 10) * math.cos(ang), cy + (rr + 10) * math.sin(ang)
    if hy > H - 40 or hx > W - 40:
        ang = math.radians(225 if cy > H / 2 else 135)
        hx, hy = cx + (rr + 10) * math.cos(ang), cy + (rr + 10) * math.sin(ang)
    ex, ey = hx + 120 * s * math.cos(ang), hy + 120 * s * math.sin(ang)
    d.line([(hx, hy), (ex, ey)], fill=(60, 35, 20), width=int(34 * s) + 1)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([cx - rr - 6, cy - rr + 6, cx + rr + 14, cy + rr + 26], fill=(0, 0, 0, 120))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    img.paste(crop, (int(cx - rr), int(cy - rr)), mask)
    d.ellipse([cx - rr - 14, cy - rr - 14, cx + rr + 14, cy + rr + 14], outline=(40, 40, 50), width=16)
    d.ellipse([cx - rr - 6, cy - rr - 6, cx + rr + 6, cy + rr + 6], outline=(230, 200, 90), width=6)
    d.arc([cx - rr + 20, cy - rr + 20, cx + rr - 20, cy + rr - 20], 200, 250, fill=(255, 255, 255), width=8)


def escurecida(r):
    if _cache.get("escura") is None:
        certo = r["resposta"] - 1
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        for j, (a, z) in enumerate(faixas(r)):
            if j != certo:
                dl.rectangle([a, 0, z, H], fill=(0, 0, 0, 160))
        _cache["escura"] = lay
    return _cache["escura"]


def resposta_frames(r, d):
    ps, fx = posicoes(r), faixas(r)
    certo = r["resposta"] - 1
    base = cena(r)
    esc = escurecida(r)
    for i in range(int(d * FPS)):
        tt = i / FPS
        img = base.copy()
        u = min(1.0, tt / 0.4)
        if u < 1:
            img.alpha_composite(Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 0)), esc, u))
        else:
            img.alpha_composite(esc)
        dd = ImageDraw.Draw(img)
        a, z = fx[certo]
        dd.rounded_rectangle([a + 6, TOPO + 6, z - 6, H - 6], 24, outline=(70, 235, 120), width=10)
        for j, (x, y) in enumerate(ps):
            if j == certo:
                op.colar(img, bolinha(j + 1, VERDE, tam=112), x, y, op.pula(tt / 0.35) * (1 + 0.06 * math.sin(tt * 6)))
            else:
                op.colar(img, bolinha(j + 1, (110, 110, 110)), x, y, 0.85)
        lupa(img, r, op.pula((tt - 0.45) / 0.4))
        barra_topo(img, r, txt="PISTA: " + r["pista"].upper(), cor_ult=b.YELLOW)
        eg.mais_um(img, TIMER[0] - 60, TIMER[1] - 10, tt, size=40)
        palito(img, "comemorando", -int(abs(18 * math.sin(tt * 7))))
        if tt < 0.2:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(140 * (1 - tt / 0.2)))))
        zz = 1.05 - 0.04 * min(1, tt / 0.5) if tt < 0.5 else 1.01 + 0.015 * tt / d
        yield op.zoom(img, zz).convert("RGB")


def nivel_frames(r, d):
    c1 = NIVEL_COR[r["nivel"]]
    c2 = tuple(int(c * 0.3) for c in c1)
    for i in range(int(d * FPS)):
        t = i / FPS
        img = nd.burst(c1, c2, t * 10).convert("RGBA")
        dd = ImageDraw.Draw(img)
        s = max(0.1, min(1.0, eg.pula(t / 0.4)))
        b.text_outline(dd, (720, 300), "NÍVEL", b.font(b.F_BLACK, int(130 * s)), b.WHITE, w=12)
        b.text_outline(dd, (720, 500), r["nivel"], nd.fit(dd, r["nivel"], int(200 * s), 1250), b.YELLOW, w=16)
        op.colar(img, nd.emoji("\U0001F50E", 150), 720, 720, s * (1 + 0.08 * math.sin(t * 8)))
        b.selo(img, 720, 960, 1.0)
        b.put_palito(img, "maos_na_cintura", 600, 1620, 1060 + int((1 - s) * 500), int(5 * math.sin(t * 6)))
        yield img.convert("RGB")


def intro_frames(d):
    fotos = []
    for k in (2, 12, 23):
        im = cena_img(R[k])
        fotos.append(ImageOps.fit(im, (300, 300), Image.LANCZOS).convert("RGBA"))
    return op.intro_rapida("ENIGMAS VISUAIS 2", "MAIS DIFÍCIL!", d, fotos=fotos, cor=3,
                           abertura=os.path.join(HERE, "abertura.jpg"))


dur = lambda p: b.duration(p) if os.path.exists(p) else 1.5


def duracao():
    t = dur(A("intro.mp3")) + 0.4
    for r in R:
        n = r["n"]
        if n > 1 and r["nivel"] != R[n - 2]["nivel"]:
            t += dur(A(f"nivel{n}.mp3")) + 0.9 + 1.0
        t += 1.0 + dur(A(f"q{n}.mp3")) + 0.3 + COUNT + dur(A(f"p{n}.mp3")) + 1.6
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
        pf = pergunta_frames(r, fala, COUNT, GANCHO if k == 0 else None)
        for i, f in enumerate(pf):
            if i in (20, int((fala + COUNT - 2) * FPS)):
                fr.append(f)
        fr.append(list(resposta_frames(r, 2.5))[-1])
    fr.append(list(hu.curtir_frames(3.0, 1.0))[-1])
    cols = 3
    th = [f.resize((640, 360), Image.LANCZOS) for f in fr]
    pr = Image.new("RGB", (cols * 650, math.ceil(len(th) / cols) * 370), "black")
    for i, f in enumerate(th):
        pr.paste(f, ((i % cols) * 650, (i // cols) * 370))
    pr.save(os.path.join(out, "prancha.jpg"), quality=88)
    # todas as respostas (conferir número, faixa e lupa de cada cena)
    th = []
    for r in R:
        th.append(list(resposta_frames(r, 1.6))[-1].resize((480, 270), Image.LANCZOS))
    pr = Image.new("RGB", (5 * 485, 6 * 275), "black")
    for i, f in enumerate(th):
        pr.paste(f, ((i % 5) * 485, (i // 5) * 275))
    pr.save(os.path.join(out, "respostas.jpg"), quality=85)
    print(out, f"duração estimada {duracao():.0f}s")


def main():
    tmp = tempfile.mkdtemp(prefix="quiz_enigmas2_")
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
        op.sons_pergunta(tl, sfx, t0, fala=fala, count=int(COUNT), entrada=False)
        if final:
            for k in range(int((fala + COUNT) / 0.8)):
                tl.sound(sfx["coracao"], at=t0 + k * 0.8, vol=0.6)
        for f in pergunta_frames(r, fala, COUNT, gancho):
            tl.frame(f)
        tl.sound(A(f"p{n}.mp3"), at=tl.t + 0.3)
        for f in resposta_frames(r, dur(A(f"p{n}.mp3")) + 1.6):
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
