"""Quiz Palito — vídeo 68 "VERDADE OU MENTIRA?" (40 afirmações, estilo CADERNO, ~12 min).

Estilo NOVO (2026-12-05: cada vídeo diferente do anterior; 66 foi grade de emojis, 67 jogo de personalidade):
a frase aparece escrita numa FOLHA DE CADERNO (linhas azuis, margem vermelha, espiral), com o emoji do assunto em
cima. À direita: cronômetro redondo, os botões VERDADE (verde) e MENTIRA (vermelho) e o Palito embaixo.
REGRA (Patrick, 2026-12-20): nada de tarja/faixa por cima da folha. Gancho, aviso "TEM PEGADINHA!" e o resultado
ficam na barra do topo; na resposta o botão certo acende, o errado apaga, e a explicação curta é escrita de caneta
vermelha no espaço livre EMBAIXO da frase.
4 partes de 10 (Animais, Corpo humano, Mundo e Brasil, Espaço e ciência) com tela de parte. Transição SPLASH,
inscreva+like depois da 3ª, suspense com rufar em 4 perguntas, última com coração, fim com "inscreva-se".
Uso: py -3 build_verdade.py            (monta quiz-palito-verdade-ou-mentira.mp4)
     py -3 build_verdade.py --previa   (prancha em previa/)
     py -3 build_verdade.py --duracao  (só calcula a duração pelo tamanho das falas)
"""
import json, math, os, sys, tempfile
from PIL import Image, ImageDraw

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
SAIDA = os.path.join(HERE, "quiz-palito-verdade-ou-mentira.mp4")
MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Fluffing a Duck.mp3")
GANCHO = "40 FRASES: NO FIM FICA DIFÍCIL!"
CURTIR_DEPOIS = 3
PARTE_COR = {1: ((255, 150, 40), (200, 70, 0)), 2: ((230, 70, 120), (130, 20, 70)),
             3: ((30, 160, 170), (10, 70, 90)), 4: ((70, 60, 200), (20, 15, 90))}
CAD = (70, 150, 1470, 1050)          # folha do caderno (nada por cima dela)
MARGEM = CAD[0] + 150
CX = (MARGEM + CAD[2]) // 2           # centro do texto, à direita da margem
TIMER = (1710, 245, 100)
BOT_V = (1530, 395, 1890, 515)
BOT_M = (1530, 545, 1890, 665)
PAL = (330, 1710, 1065)
VERDE, VERMELHO, CANETA, TINTA = (40, 180, 80), (225, 55, 55), (210, 30, 40), (25, 35, 90)
eg.TXT["pergunta"] = "FRASE"
eg.TXT["ultima"] = ("ÚLTIMA", "FRASE", "A MAIS DIFÍCIL!")
_cache = {}                           # só coisas de tamanho fixo (fundos, folha, botões, emojis)


def emoji(nome, tam):
    k = ("e", nome, tam)
    if k not in _cache:
        im = Image.open(A(os.path.join("emoji", nome + ".png"))).convert("RGBA")
        r = tam / max(im.size)
        _cache[k] = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    return _cache[k]


def fundo(parte, t=0.0):
    k = ("f", parte)
    if k not in _cache:
        img = b.gradient(*PARTE_COR[parte]).convert("RGBA")
        d = ImageDraw.Draw(img)
        for x in range(0, W, 60):                         # quadriculado leve, como papel milimetrado
            d.line([(x, 0), (x, H)], fill=(255, 255, 255, 18), width=2)
        for y in range(0, H, 60):
            d.line([(0, y), (W, y)], fill=(255, 255, 255, 18), width=2)
        _cache[k] = img
    img = _cache[k].copy()
    d = ImageDraw.Draw(img)
    for j in range(6):                                   # bolinhas subindo na coluna da direita
        y = H - (t * 45 + j * 190) % (H + 100)
        x = 1500 + (j % 3) * 150 + 25 * math.sin(t + j)
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(255, 255, 255, 55))
    return img


def folha():
    k = ("folha",)
    if k not in _cache:
        cv = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(cv)
        x0, y0, x1, y1 = CAD
        d.rounded_rectangle([x0 + 10, y0 + 14, x1 + 10, y1 + 14], 30, fill=(0, 0, 0, 80))
        d.rounded_rectangle(CAD, 30, fill=(255, 253, 244), outline=b.NAVY, width=6)
        for y in range(y0 + 120, y1 - 20, 72):
            d.line([(x0 + 6, y), (x1 - 6, y)], fill=(150, 190, 235), width=3)
        d.line([(MARGEM, y0 + 6), (MARGEM, y1 - 6)], fill=(235, 110, 110), width=4)
        for y in range(y0 + 55, y1 - 20, 80):            # furos + espiral
            d.ellipse([x0 + 38, y - 14, x0 + 66, y + 14], fill=(60, 60, 80))
            d.arc([x0 - 30, y - 26, x0 + 56, y + 22], 150, 330, fill=(170, 170, 185), width=9)
        _cache[k] = cv
    return _cache[k]


def linhas_frase(d, txt):
    for tam in (84, 76, 68, 60):
        f = b.font(b.F_BLACK, tam)
        ls = nd.wrap(d, txt, f, 1100)
        if len(ls) <= 3:
            return f, ls
    return f, ls


def pagina(r):
    """Folha com o emoji e a frase (uma imagem por pergunta; limpa a anterior para não encher a RAM)."""
    k = ("p", r["n"])
    if k not in _cache:
        for kk in [kk for kk in _cache if kk[0] == "p"]:
            del _cache[kk]
        cv = folha().copy()
        d = ImageDraw.Draw(cv)
        op.colar(cv, emoji(r["emoji"], 210), CX, 320)
        f, ls = linhas_frase(d, r["frase"])
        lh = int(f.size * 1.18)
        y = 590 - lh * (len(ls) - 1) / 2
        for ln in ls:
            d.text((CX, y), ln, font=f, fill=TINTA, anchor="mm")
            y += lh
        _cache[k] = cv
    return _cache[k]


def escrever(img, r, tt):
    """Explicação de caneta vermelha embaixo da frase, aparecendo letra por letra."""
    d = ImageDraw.Draw(img)
    txt = r["expl"]
    f = nd.fit(d, txt, 60, 1120)
    m = max(0, min(len(txt), int((tt - 0.3) * 40)))
    if m <= 0:
        return
    full = d.textlength(txt, font=f)
    x = CX - full / 2
    d.text((x, 905), txt[:m], font=f, fill=CANETA, anchor="lm")
    if m == len(txt):
        d.line([(x, 950), (x + full, 950)], fill=CANETA, width=5)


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
    d.text((cx, cy + 3), txt, font=nd.fit(d, txt, int(64 * sc), int(2 * w - 40)),
           fill=(220, 220, 225) if apagado else b.WHITE, anchor="mm")


def topo(img, r, txt, cor=b.WHITE, t=0.0):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([30, 25, 400, 115], 45, fill=b.WHITE, outline=b.NAVY, width=6)
    nn = r["parte_nome"]
    d.text((215, 71), nn, font=nd.fit(d, nn, 46, 330), fill=PARTE_COR[r["parte"]][1], anchor="mm")
    d.rounded_rectangle([420, 25, 1470, 115], 45, fill=(20, 20, 50), outline=b.WHITE, width=5)
    s = 1 + 0.03 * math.sin(t * 5)
    d.text((945, 71), txt, font=nd.fit(d, txt, int(56 * s), 1000), fill=cor, anchor="mm")
    d.rounded_rectangle([1560, 25, 1890, 115], 45, fill=b.YELLOW, outline=b.NAVY, width=6)
    d.text((1725, 71), f"{r['n']}/{TOTAL}", font=b.font(b.F_BLACK, 56), fill=b.NAVY, anchor="mm")


def timer(img, frac, count, t):
    cx, cy, rr = TIMER
    d = ImageDraw.Draw(img)
    d.ellipse([cx - rr - 12, cy - rr - 12, cx + rr + 12, cy + rr + 12], fill=b.WHITE)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(30, 30, 60))
    if frac > 0.002:
        cor = (40, 200, 100) if frac > 0.3 else b.RED
        d.pieslice([cx - rr, cy - rr, cx + rr, cy + rr], -90, -90 + 360 * frac, fill=cor)
    d.ellipse([cx - rr + 24, cy - rr + 24, cx + rr - 24, cy + rr - 24], fill=(18, 16, 40))
    n = math.ceil(frac * count)
    sc = 1 + (0.15 * abs(math.sin(t * math.pi)) if frac < 0.3 else 0)
    d.text((cx, cy + 4), str(n) if n > 0 else "!", font=b.font(b.F_BLACK, int(95 * sc)), fill=b.WHITE, anchor="mm")


def entrada(img, r, t):
    """Folha desliza de baixo (0,35 s) e o emoji pula."""
    if t >= 0.45:
        img.alpha_composite(pagina(r))
        return
    u = eg.pula(t / 0.35)
    dy = int((1 - min(1.0, u)) * 700)
    img.alpha_composite(pagina(r), (0, dy))


def pergunta_frames(r, fala, count, gancho=None, suspense=0.0):
    d_total = fala + count + suspense
    for i in range(int(d_total * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else max(0.0, 1 - (t - fala) / count)
        img = fundo(r["parte"], t)
        entrada(img, r, t)
        if t >= fala + count:
            topo(img, r, "E A RESPOSTA É...", b.YELLOW, t)
        elif gancho and t < max(fala, 3.0):
            topo(img, r, gancho, b.YELLOW, t)
        elif r.get("aviso"):
            topo(img, r, r["aviso"], b.YELLOW, t)
        else:
            topo(img, r, "VERDADE OU MENTIRA?", b.WHITE, t)
        timer(img, frac, count, t)
        pv = 1 + 0.04 * max(0, math.sin(t * 4))
        pm = 1 + 0.04 * max(0, math.sin(t * 4 + math.pi))
        botao(img, BOT_V, "VERDADE", VERDE, pv)
        botao(img, BOT_M, "MENTIRA", VERMELHO, pm)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("assustado", 18)
        b.put_palito(img, pose, PAL[0], PAL[1], PAL[2], int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(r, d):
    v = r["verdade"]
    for i in range(int(d * FPS)):
        tt = i / FPS
        img = fundo(r["parte"], tt + 20)
        img.alpha_composite(pagina(r))
        escrever(img, r, tt)
        topo(img, r, ("É VERDADE!" if v else "É MENTIRA!") + "  +1 SE ACERTOU", (90, 255, 140) if v else (255, 120, 120), tt)
        timer(img, 0.0, 1, tt)
        sc = 1 + 0.12 * op.pula(tt / 0.35) * (1 + 0.3 * math.sin(tt * 6)) / 1.3
        botao(img, BOT_V, "VERDADE", VERDE, sc if v else 0.92, apagado=not v, brilho=v)
        botao(img, BOT_M, "MENTIRA", VERMELHO, 0.92 if v else sc, apagado=v, brilho=not v)
        b.put_palito(img, "comemorando", PAL[0], PAL[1], PAL[2], -int(abs(20 * math.sin(tt * 7))))
        if tt < 0.15:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(110 * (1 - tt / 0.15)))))
        yield img.convert("RGB")


def parte_frames(r, d):
    c1, c2 = PARTE_COR[r["parte"]]
    nn = r["parte_nome"]
    for i in range(int(d * FPS)):
        t = i / FPS
        img = nd.burst(c1, c2, t * 10).convert("RGBA")
        dd = ImageDraw.Draw(img)
        s = max(0.1, min(1.0, eg.pula(t / 0.4)))
        b.text_outline(dd, (720, 280), f"PARTE {r['parte']}", b.font(b.F_BLACK, int(130 * s)), b.WHITE, w=12)
        b.text_outline(dd, (720, 480), nn, nd.fit(dd, nn, int(170 * s), 1250), b.YELLOW, w=16)
        b.text_outline(dd, (720, 680), "10 FRASES: VERDADE OU MENTIRA?", nd.fit(dd, "10 FRASES: VERDADE OU MENTIRA?", 64, 1200), b.WHITE, w=7)
        b.selo(img, 720, 900, 1.0)
        b.put_palito(img, "maos_na_cintura", 600, 1620, 1060 + int((1 - s) * 500), int(5 * math.sin(t * 6)))
        yield img.convert("RGB")


def card(ch):
    import itens
    p = A(os.path.join("emoji", itens.nome(ch) + ".png"))
    if not os.path.exists(p):
        itens.desenhar_emoji(ch, p)
    im = Image.new("RGBA", (300, 300), (255, 253, 244))
    e = emoji(itens.nome(ch), 220)
    im.alpha_composite(e, ((300 - e.width) // 2, (300 - e.height) // 2))
    return im


def intro_frames(d):
    sys.path.insert(0, HERE)
    fotos = [card(c) for c in ("\u2705", "\u274C", "\U0001F914", "\U0001F4D2")]
    return op.intro_rapida("VERDADE", "OU MENTIRA?", d, fotos=fotos, cor=2,
                           abertura=os.path.join(HERE, "abertura.jpg"))


dur = lambda p: b.duration(p) if os.path.exists(p) else 1.5
SUSP = lambda: dur(A("suspense.mp3")) + 0.6


def duracao():
    t = dur(A("intro.mp3")) + 0.4
    for r in R:
        n = r["n"]
        if n > 1 and r["parte"] != R[n - 2]["parte"]:
            t += dur(A(f"parte{r['parte']}.mp3")) + 0.9 + 1.0
        t += 1.0 + dur(A(f"q{n}.mp3")) + 0.3 + r["count"] + dur(A(f"p{n}.mp3")) + 1.0
        if r.get("suspense"):
            t += SUSP()
    t += dur(A("curtir.mp3")) + 0.3 + 1.6 + dur(A("espero.mp3")) + 0.6
    t += dur(A("ultima.mp3")) + 0.8
    return t + dur(A("outro.mp3")) + 1.8


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    fr = [list(intro_frames(2.5))[40]]
    for k in (0, 6, 10, 27, 32, 39):
        r = R[k]
        fala = dur(A(f"q{r['n']}.mp3")) + 0.3
        if k in (10, 32):
            fr.append(list(parte_frames(R[k if k == 10 else 30], 1.0))[-1])
        pf = list(pergunta_frames(r, fala, r["count"], GANCHO if k == 0 else None))
        fr.append(pf[15 if k == 0 else int((fala + 2) * FPS)])
        fr.append(list(resposta_frames(r, 2.5))[-1])
    fr.append(list(motion.transicao(fr[-1], fr[2], "splash", n=10, total=TOTAL))[12])
    fr.append(list(hu.curtir_frames(3.0, 1.0))[-1])
    fr.append(list(hu.ultima_frames(1.0))[-1])
    fr.append(list(hu.inscreva_frames(1.0))[-1])
    cols = 3
    th = [f.resize((640, 360), Image.LANCZOS) for f in fr]
    pr = Image.new("RGB", (cols * 650, math.ceil(len(th) / cols) * 370), "black")
    for i, f in enumerate(th):
        pr.paste(f, ((i % cols) * 650, (i // cols) * 370))
    pr.save(os.path.join(out, "prancha.jpg"), quality=88)
    # todas as folhas com a explicação (conferir texto cortado e respostas)
    fo = Image.new("RGB", (5 * 390, math.ceil(TOTAL / 5) * 225), "black")
    for i, r in enumerate(R):
        im = list(resposta_frames(r, 2.5))[-1].resize((384, 216), Image.LANCZOS)
        fo.paste(im, ((i % 5) * 390, (i // 5) * 225))
    fo.save(os.path.join(out, "todas.jpg"), quality=85)
    print(out, f"duração estimada {duracao():.0f}s")


def main():
    tmp = tempfile.mkdtemp(prefix="quiz_verdade_")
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
        if n == 1 or r["parte"] != R[n - 2]["parte"]:
            marcas[str(n)] = tl.t
        if n > 1 and r["parte"] != R[n - 2]["parte"]:
            v = A(f"parte{r['parte']}.mp3")
            fr = list(parte_frames(r, dur(v) + 0.9))
            motion.sons(tl, sfx, "splash")
            for f in motion.transicao(ultimo, fr[0], "splash"):
                tl.frame(f)
            tl.sound(sfx["acerto"], at=tl.t + 0.1, vol=0.5)
            tl.sound(v, at=tl.t + 0.3)
            for f in fr:
                tl.frame(f)
                ultimo = f
            print(f"parte {r['parte']} ({tl.t / 60:.1f} min)", flush=True)
        if r.get("final"):
            for f in hu.ultima(tl, sfx, A("ultima.mp3")):
                tl.frame(f)
                ultimo = f
        fala = dur(A(f"q{n}.mp3")) + 0.3
        count = r["count"]
        susp = SUSP() if r.get("suspense") else 0.0
        gancho = GANCHO if n == 1 else None
        primeiro = next(pergunta_frames(r, fala, count, gancho))
        motion.sons(tl, sfx, "splash")
        for f in motion.transicao(ultimo, primeiro, "splash", n=n, total=TOTAL):
            tl.frame(f)
        t0 = tl.t
        tl.sound(A(f"q{n}.mp3"), at=t0 + 0.1)
        op.sons_pergunta(tl, sfx, t0, fala=fala, count=count, entrada=False)
        if susp:
            tl.sound(A("suspense.mp3"), at=t0 + fala + count + 0.15)
            tl.sound(sfx["rufar"], at=t0 + fala + count + 0.1, vol=0.6)
        if r.get("final"):
            for k in range(int((fala + count) / 0.8)):
                tl.sound(sfx["coracao"], at=t0 + k * 0.8, vol=0.6)
        for f in pergunta_frames(r, fala, count, gancho, susp):
            tl.frame(f)
        tl.sound(sfx["acerto"], at=tl.t, vol=0.8)
        tl.sound(A(f"p{n}.mp3"), at=tl.t + 0.3)
        for f in resposta_frames(r, dur(A(f"p{n}.mp3")) + 1.0):
            tl.frame(f)
            ultimo = f
        if n == CURTIR_DEPOIS:
            for f in hu.curtir(tl, sfx, A("curtir.mp3"), A("espero.mp3")):
                tl.frame(f)
                ultimo = f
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
