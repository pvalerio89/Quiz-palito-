"""Quiz Palito — vídeo 67 "QUAL SER MÁGICO VOCÊ É?" (jogo de personalidade para as meninas, estilo CARTINHAS, ~9 min).

Estilo NOVO (2026-12-05: cada vídeo diferente do anterior; o 66 foi grade de emojis): fundo pastel com brilhinhos,
4 CARTINHAS lado a lado (emoji grande + nome) e, embaixo de cada uma, um SÍMBOLO (💖 unicórnio, 💧 sereia,
🍀 fada, ⭐ princesa). Contagem na barra de baixo; depois os símbolos pulam e a voz lembra de anotar.
No fim: "qual símbolo você mais anotou?" e as 4 telas de resultado (unicórnio, sereia, fada, princesa).
REGRA (Patrick, 2026-12-20): nada de faixa/tarja por cima das imagens. Pergunta e avisos ficam na barra do topo
ou na barra de baixo, nunca por cima das cartinhas.
Transição SPLASH, inscreva+like depois da 3ª, "última escolha", fim com "inscreva-se". Voz nova (automacao/voz.py).
Uso: py -3 build_magico.py            (monta quiz-palito-ser-magico.mp4)
     py -3 build_magico.py --previa   (prancha em previa/)
     py -3 build_magico.py --duracao  (só calcula a duração pelo tamanho das falas)
"""
import json, math, os, random, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
VIDEOS = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(VIDEOS, "modelo-opcoes"))
import opcoes as op
import humano as hu
import engaja as eg
import motion
from opcoes import b, nd, W, H, FPS

R = json.load(open(os.path.join(HERE, "itens.json"), encoding="utf-8"))
TOTAL = len(R)
A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "quiz-palito-ser-magico.mp4")
MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Carefree.mp3")
CURTIR_DEPOIS = 3
FASE_COR = {1: ((255, 170, 215), (230, 110, 180)), 2: ((200, 170, 255), (140, 100, 230)),
            3: ((150, 225, 200), (70, 180, 150)), 4: ((170, 205, 255), (100, 140, 235))}
SER = {"unicornio": ("UNICÓRNIO", "1f984", "1f496", (255, 90, 170), "ALEGRE, COLORIDA E CHEIA DE ENERGIA"),
       "sereia": ("SEREIA", "1f9dc-200d-2640", "1f4a7", (40, 150, 230), "CALMA, AVENTUREIRA E AMA O MAR"),
       "fada": ("FADA", "1f9da-200d-2640", "1f340", (50, 170, 80), "CARINHOSA E AMA A NATUREZA"),
       "princesa": ("PRINCESA", "1f478", "2b50", (235, 170, 0), "ELEGANTE, GENTIL E SONHADORA")}
CX = (250, 640, 1030, 1420)          # centro das 4 cartinhas
CY, CW, CH = 500, 360, 560           # centro y, largura e altura da cartinha
BAR = (100, 900, 1570, 960)          # barra do tempo (embaixo das cartinhas)
PAL = (480, 1755, 1050)
eg.TXT["pergunta"] = "RODADA"
eg.TXT["ultima"] = ("ÚLTIMA", "ESCOLHA", "CAPRICHA!")
_cache = {}
_rnd = random.Random(67)
BRILHO = [(_rnd.uniform(0, W), _rnd.uniform(0, H), _rnd.uniform(8, 20), _rnd.uniform(0, 6)) for _ in range(40)]


def emoji(nome, tam):
    k = ("e", nome, tam)
    if k not in _cache:
        im = Image.open(A(os.path.join("emoji", nome + ".png"))).convert("RGBA")
        r = tam / max(im.size)
        _cache[k] = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    return _cache[k]


def fundo(fase, t=0.0):
    k = ("f", fase)
    if k not in _cache:
        _cache[k] = b.gradient(*FASE_COR[fase]).convert("RGBA")
    img = _cache[k].copy()
    d = ImageDraw.Draw(img)
    for x, y, s, fz in BRILHO:                                 # brilhinhos piscando
        a = 0.5 + 0.5 * math.sin(t * 3 + fz)
        r = s * (0.5 + 0.5 * a)
        yy = (y - t * 25) % H
        d.polygon([(x, yy - r), (x + r * 0.3, yy - r * 0.3), (x + r, yy), (x + r * 0.3, yy + r * 0.3), (x, yy + r),
                   (x - r * 0.3, yy + r * 0.3), (x - r, yy), (x - r * 0.3, yy - r * 0.3)], fill=(255, 255, 255, int(170 * a)))
    return img


def carta(c):
    """Cartinha branca com o emoji e o nome; o símbolo fica num círculo grudado embaixo (parte da carta)."""
    k = ("c", c["emoji"], c["nome"], c["simbolo"])
    if k not in _cache:
        m = 20
        cv = Image.new("RGBA", (CW + 2 * m, CH + 2 * m + 70), (0, 0, 0, 0))
        sh = Image.new("RGBA", cv.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([m, m + 14, m + CW, m + CH + 14], 46, fill=(60, 20, 80, 90))
        cv.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
        d = ImageDraw.Draw(cv)
        d.rounded_rectangle([m, m, m + CW, m + CH], 46, fill=b.WHITE, outline=(120, 60, 160), width=7)
        e = emoji(c["emoji"], 250)
        cv.alpha_composite(e, (m + CW // 2 - e.width // 2, m + 175 - e.height // 2))
        f = b.font(b.F_BLACK, 50)
        linhas = nd.wrap(d, c["nome"], f, CW - 40)
        while len(linhas) > 2 and f.size > 28:
            f = b.font(b.F_BLACK, f.size - 4)
            linhas = nd.wrap(d, c["nome"], f, CW - 40)
        if len(linhas) == 1:
            f = nd.fit(d, c["nome"], 54, CW - 40)
        y0 = m + 395 - (len(linhas) - 1) * f.size * 0.55
        for i, l in enumerate(linhas):
            d.text((m + CW / 2, y0 + i * f.size * 1.1), l, font=f, fill=(90, 40, 130), anchor="mm")
        _cache[k] = cv
    return _cache[k]


def simbolo(img, c, cx, cy, sc=1.0):
    k = ("s", c["simbolo"])
    if k not in _cache:
        cv = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
        d = ImageDraw.Draw(cv)
        d.ellipse([5, 5, 145, 145], fill=b.WHITE, outline=(120, 60, 160), width=7)
        e = emoji(c["simbolo"], 92)
        cv.alpha_composite(e, (75 - e.width // 2, 75 - e.height // 2))
        _cache[k] = cv
    op.colar(img, _cache[k], cx, cy, sc)


def topo(img, r, txt, t=0.0, cor=(90, 40, 130)):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([30, 25, 520, 115], 45, fill=(90, 40, 130), outline=b.WHITE, width=5)
    fn = r["fase_nome"]
    d.text((275, 71), fn, font=nd.fit(d, fn, 42, 450), fill=b.WHITE, anchor="mm")
    d.rounded_rectangle([540, 25, 1560, 115], 45, fill=b.WHITE, outline=(90, 40, 130), width=6)
    s = 1 + 0.03 * math.sin(t * 5)
    d.text((1050, 71), txt, font=nd.fit(d, txt, int(60 * s), 980), fill=cor, anchor="mm")
    d.rounded_rectangle([1590, 25, 1890, 115], 45, fill=b.YELLOW, outline=(90, 40, 130), width=6)
    d.text((1740, 71), f"{r['n']}/{TOTAL}", font=b.font(b.F_BLACK, 54), fill=(90, 40, 130), anchor="mm")


def barra(img, frac, count, t):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = BAR
    d.rounded_rectangle([x0 - 6, y0 - 6, x1 + 6, y1 + 6], 40, fill=b.WHITE)
    d.rounded_rectangle(BAR, 34, fill=(230, 220, 240))
    if frac > 0.01:
        cor = (180, 90, 230) if frac > 0.3 else (240, 60, 120)
        d.rounded_rectangle([x0, y0, x0 + (x1 - x0) * frac, y1], 34, fill=cor)
    n = math.ceil(frac * count)
    d.text(((x0 + x1) / 2, (y0 + y1) / 2 + 2), f"ESCOLHA UMA!  {n}" if n > 0 else "ANOTA O SÍMBOLO!",
           font=b.font(b.F_BLACK, 42), fill=(60, 20, 90), anchor="mm")


def cartas(img, r, t, entrada=True, pulo=0.0):
    for i, c in enumerate(r["cartas"]):
        s = eg.pula((t - i * 0.12) / 0.4) if entrada else 1.0
        y = CY + 6 * math.sin(t * 2 + i)
        op.colar(img, carta(c), CX[i], y + 35, s)
        if s > 0.5:
            simbolo(img, c, CX[i], y + CH / 2 + 20, s * (1 + 0.3 * pulo * abs(math.sin(t * 6 + i))))


def pergunta_frames(r, fala, count):
    d_total = fala + count
    for i in range(int(d_total * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / count
        img = fundo(r["fase"], t)
        topo(img, r, r["tela"] + "!", t)
        cartas(img, r, t)
        barra(img, frac, count, t)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("apontando", 8)
        b.put_palito(img, pose, PAL[0], PAL[1], PAL[2], int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(r, d):
    for i in range(int(d * FPS)):
        tt = i / FPS
        img = fundo(r["fase"], tt + 20)
        topo(img, r, "ANOTA O SÍMBOLO DA SUA!", tt, (230, 50, 140))
        cartas(img, r, tt + 9, entrada=False, pulo=min(1, tt / 0.3))
        barra(img, 0.0, 1, tt)
        b.put_palito(img, "comemorando", PAL[0], PAL[1], PAL[2], -int(abs(20 * math.sin(tt * 7))))
        yield img.convert("RGB")


def fase_frames(r, d):
    c1, c2 = FASE_COR[r["fase"]]
    fn = r["fase_nome"]
    for i in range(int(d * FPS)):
        t = i / FPS
        img = nd.burst(c2, c1, t * 10).convert("RGBA")
        dd = ImageDraw.Draw(img)
        s = max(0.1, min(1.0, eg.pula(t / 0.4)))
        b.text_outline(dd, (720, 300), f"PARTE {r['fase']}", b.font(b.F_BLACK, int(120 * s)), b.WHITE, outline=(90, 40, 130), w=12)
        b.text_outline(dd, (720, 500), fn, nd.fit(dd, fn, int(130 * s), 1300), b.YELLOW, outline=(90, 40, 130), w=14)
        for j, k in enumerate(SER):
            op.colar(img, emoji(SER[k][2], 100), 480 + j * 160, 700, s * (1 + 0.1 * math.sin(t * 6 + j)))
        b.selo(img, 720, 900, 1.0)
        b.put_palito(img, "maos_na_cintura", 600, 1620, 1060 + int((1 - s) * 500), int(5 * math.sin(t * 6)))
        yield img.convert("RGB")


def contar_frames(d):
    for i in range(int(d * FPS)):
        t = i / FPS
        img = nd.burst((255, 140, 200), (200, 80, 170), t * 8).convert("RGBA")
        dd = ImageDraw.Draw(img)
        s = max(0.1, eg.pula(t / 0.4))
        b.text_outline(dd, (800, 200), "QUAL SÍMBOLO VOCÊ", b.font(b.F_BLACK, int(100 * s)), b.WHITE, outline=(90, 40, 130), w=11)
        b.text_outline(dd, (800, 330), "MAIS ANOTOU?", b.font(b.F_BLACK, int(130 * s)), b.YELLOW, outline=(90, 40, 130), w=13)
        for j, k in enumerate(SER):
            x = 290 + j * 340
            sj = eg.pula((t - 0.3 - j * 0.2) / 0.4)
            op.colar(img, emoji(SER[k][2], 150), x, 610, sj * (1 + 0.08 * math.sin(t * 6 + j)))
            b.text_outline(dd, (x, 760), "?", b.font(b.F_BLACK, int(110 * max(0.1, sj))), b.WHITE, outline=(90, 40, 130), w=9)
        b.put_palito(img, "pensando", 560, 1700, 1060, int(5 * math.sin(t * 4)))
        yield img.convert("RGB")


def resultado_frames(k, d):
    nome, emo, sim, cor, frase = SER[k]
    escura = tuple(max(0, int(c * 0.55)) for c in cor)
    for i in range(int(d * FPS)):
        t = i / FPS
        img = nd.burst(cor, escura, t * 8).convert("RGBA")
        dd = ImageDraw.Draw(img)
        s = max(0.1, eg.pula(t / 0.4))
        op.colar(img, emoji(sim, 130), 330, 200, s * (1 + 0.1 * math.sin(t * 6)))
        b.text_outline(dd, (500, 200), "=", b.font(b.F_BLACK, int(120 * s)), b.WHITE, w=10)
        b.text_outline(dd, (820, 200), "VOCÊ É", b.font(b.F_BLACK, int(110 * s)), b.WHITE, w=11)
        op.colar(img, emoji(emo, 360), 400, 610, eg.pula((t - 0.2) / 0.5) * (1 + 0.04 * math.sin(t * 4)))
        b.text_outline(dd, (1050, 520), nome, nd.fit(dd, nome, int(150 * s), 700), b.YELLOW, w=15)
        f = b.font(b.F_BLACK, 52)
        for j, l in enumerate(nd.wrap(dd, frase, f, 680)):
            b.text_outline(dd, (1050, 680 + j * 70), l, f, b.WHITE, w=6)
        b.put_palito(img, "comemorando", 480, 1720, 1060, -int(abs(18 * math.sin(t * 6))))
        yield img.convert("RGB")


def intro_frames(d):
    fotos = []
    for k in SER:
        im = Image.new("RGBA", (300, 300), b.WHITE)
        e = emoji(SER[k][1], 230)
        im.alpha_composite(e, ((300 - e.width) // 2, (300 - e.height) // 2))
        fotos.append(im)
    return op.intro_rapida("QUAL SER MÁGICO", "VOCÊ É?", d, fotos=fotos, cor=1,
                           abertura=os.path.join(HERE, "abertura.jpg"))


dur = lambda p: b.duration(p) if os.path.exists(p) else 1.5


def duracao():
    t = dur(A("intro.mp3")) + 0.4
    for r in R:
        n = r["n"]
        if n > 1 and r["fase"] != R[n - 2]["fase"]:
            t += dur(A(f"fase{r['fase']}.mp3")) + 0.9 + 1.0
        t += 1.0 + dur(A(f"q{n}.mp3")) + 0.3 + r["count"] + dur(A(f"p{n}.mp3")) + 1.6
    t += dur(A("curtir.mp3")) + 0.3 + 1.6 + dur(A("espero.mp3")) + 0.6
    t += dur(A("ultima.mp3")) + 0.8 + 1.0 + dur(A("contar.mp3")) + 1.5
    t += sum(dur(A(f"res_{k}.mp3")) + 1.2 + 1.0 for k in SER)
    return t + dur(A("outro.mp3")) + 1.8


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    fr = [list(intro_frames(2.5))[40]]
    for k in (0, 8, 20, 35):
        r = R[k]
        fala = dur(A(f"q{r['n']}.mp3")) + 0.3
        if k in (8, 20):
            fr.append(list(fase_frames(r, 1.0))[-1])
        pf = list(pergunta_frames(r, fala, r["count"]))
        fr.append(pf[int((fala + 2) * FPS)])
        fr.append(list(resposta_frames(r, 1.0))[20])
    fr.append(list(contar_frames(2.0))[-1])
    for k in SER:
        fr.append(list(resultado_frames(k, 1.5))[-1])
    fr.append(list(motion.transicao(fr[-1], fr[2], "splash", n=10, total=TOTAL))[12])
    fr.append(list(hu.ultima_frames(1.0))[-1])
    cols = 3
    th = [f.resize((640, 360), Image.LANCZOS) for f in fr]
    pr = Image.new("RGB", (cols * 650, math.ceil(len(th) / cols) * 370), "black")
    for i, f in enumerate(th):
        pr.paste(f, ((i % cols) * 650, (i // cols) * 370))
    pr.save(os.path.join(out, "prancha.jpg"), quality=88)
    # todas as cartinhas (conferir nomes cortados)
    fo = Image.new("RGB", (4 * 200, TOTAL * 290), "white")
    for i, r in enumerate(R):
        for j, c in enumerate(r["cartas"]):
            cv = carta(c).copy()
            simbolo(cv, c, cv.width / 2, CH + 40)
            cv.thumbnail((190, 290))
            fo.paste(cv, (j * 200, i * 290), cv)
    fo.resize((400, TOTAL * 145)).save(os.path.join(out, "cartas.jpg"), quality=80)
    print(out, f"duração estimada {duracao():.0f}s")


def main():
    tmp = tempfile.mkdtemp(prefix="quiz_magico_")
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
        if n == 1 or r["fase"] != R[n - 2]["fase"]:
            marcas[str(n)] = tl.t
        if n > 1 and r["fase"] != R[n - 2]["fase"]:
            v = A(f"fase{r['fase']}.mp3")
            fr = list(fase_frames(r, dur(v) + 0.9))
            motion.sons(tl, sfx, "splash")
            for f in motion.transicao(ultimo, fr[0], "splash"):
                tl.frame(f)
            tl.sound(sfx["acerto"], at=tl.t + 0.1, vol=0.5)
            tl.sound(v, at=tl.t + 0.3)
            for f in fr:
                tl.frame(f)
                ultimo = f
            print(f"fase {r['fase']} ({tl.t / 60:.1f} min)", flush=True)
        if r.get("final"):
            for f in hu.ultima(tl, sfx, A("ultima.mp3")):
                tl.frame(f)
                ultimo = f
        fala = dur(A(f"q{n}.mp3")) + 0.3
        count = r["count"]
        primeiro = next(pergunta_frames(r, fala, count))
        motion.sons(tl, sfx, "splash")
        for f in motion.transicao(ultimo, primeiro, "splash", n=n, total=TOTAL):
            tl.frame(f)
        t0 = tl.t
        tl.sound(A(f"q{n}.mp3"), at=t0 + 0.1)
        op.sons_pergunta(tl, sfx, t0, fala=fala, count=count, entrada=False)
        for f in pergunta_frames(r, fala, count):
            tl.frame(f)
        tl.sound(sfx["pop"], at=tl.t, vol=0.8)
        tl.sound(A(f"p{n}.mp3"), at=tl.t + 0.2)
        for f in resposta_frames(r, dur(A(f"p{n}.mp3")) + 1.6):
            tl.frame(f)
            ultimo = f
        if n == CURTIR_DEPOIS:
            for f in hu.curtir(tl, sfx, A("curtir.mp3"), A("espero.mp3")):
                tl.frame(f)
                ultimo = f
    # resultado
    marcas["final"] = tl.t
    fr = list(contar_frames(dur(A("contar.mp3")) + 1.5))
    motion.sons(tl, sfx, "splash")
    for f in motion.transicao(ultimo, fr[0], "splash"):
        tl.frame(f)
    tl.sound(A("contar.mp3"), at=tl.t + 0.2)
    for f in fr:
        tl.frame(f)
        ultimo = f
    for k in SER:
        marcas["res_" + k] = tl.t
        fr = list(resultado_frames(k, dur(A(f"res_{k}.mp3")) + 1.2))
        motion.sons(tl, sfx, "splash")
        for f in motion.transicao(ultimo, fr[0], "splash"):
            tl.frame(f)
        tl.sound(sfx["acerto"], at=tl.t, vol=0.6)
        tl.sound(A(f"res_{k}.mp3"), at=tl.t + 0.2)
        for f in fr:
            tl.frame(f)
            ultimo = f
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
