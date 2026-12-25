"""Quiz Palito — vídeo 69 "QUAL É MAIOR? DUELO" (40 duelos, estilo DUELO, ~12 min).

Estilo NOVO (2026-12-05: cada vídeo diferente do anterior; o 68 foi caderno verdade/mentira): dois cartões
grandes lado a lado (emoji + nome), um VS no meio e a pergunta na barra do topo ("QUAL É MAIS PESADO?").
À direita: cronômetro redondo e o Palito. Na resposta o cartão certo cresce e brilha, o outro fica cinza, e os
números dos dois aparecem numa pílula EMBAIXO de cada cartão.
REGRA (Patrick, 2026-12-20): nada de tarja/faixa por cima dos cartões. Gancho, aviso e resultado ficam na barra
do topo; os números ficam fora dos cartões.
4 partes de 10 (Animais, Brasil e mundo, Comida e casa, Espaço e história) com tela de parte. Transição SPLASH,
inscreva+like depois da 3ª, suspense com rufar, última com coração, fim com "inscreva-se".
Uso: py -3 build_duelo.py            (monta quiz-palito-qual-e-maior.mp4)
     py -3 build_duelo.py --previa   (prancha em previa/)
     py -3 build_duelo.py --duracao  (só calcula a duração pelo tamanho das falas)
"""
import json, math, os, sys, tempfile
from PIL import Image, ImageDraw, ImageEnhance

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
SAIDA = os.path.join(HERE, "quiz-palito-qual-e-maior.mp4")
MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Sneaky Snitch.mp3")
GANCHO = "40 DUELOS: NO FIM FICA DIFÍCIL!"
CURTIR_DEPOIS = 3
PARTE_COR = {1: ((40, 170, 90), (10, 80, 40)), 2: ((240, 120, 30), (150, 40, 0)),
             3: ((200, 50, 140), (90, 15, 70)), 4: ((40, 90, 210), (10, 20, 90))}
CARD_W, CARD_H = 640, 700
CX_L, CX_R, CY = 400, 1150, 530          # centro dos cartões
PILL_Y = 965                             # pílula dos números (fora do cartão)
VS = (775, 530)
TIMER = (1720, 290, 105)
PAL = (340, 1720, 1065)
COR_L, COR_R = (40, 120, 230), (235, 90, 40)
VERDE = (40, 180, 80)
eg.TXT["pergunta"] = "DUELO"
eg.TXT["ultima"] = ("ÚLTIMO", "DUELO", "O MAIS DIFÍCIL!")
_cache = {}                              # só coisas de tamanho fixo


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
        for i in range(-H, W, 90):                       # listras diagonais leves (arena)
            d.line([(i, H), (i + H, 0)], fill=(255, 255, 255, 16), width=26)
        _cache[k] = img
    img = _cache[k].copy()
    d = ImageDraw.Draw(img)
    for j in range(6):                                   # estrelinhas subindo na coluna da direita
        y = H - (t * 50 + j * 190) % (H + 100)
        x = 1580 + (j % 3) * 120 + 25 * math.sin(t + j)
        d.regular_polygon((x, y, 14), 5, rotation=t * 40, fill=(255, 255, 255, 60))
    return img


def cartao(lado, cor):
    """Cartão branco com emoji grande e o nome embaixo (dentro do cartão)."""
    k = ("c", lado["emoji"], lado["nome"], cor)
    if k not in _cache:
        if len([kk for kk in _cache if kk[0] == "c"]) > 6:
            for kk in [kk for kk in _cache if kk[0] in ("c", "cg")]:
                del _cache[kk]
        im = Image.new("RGBA", (CARD_W + 30, CARD_H + 30), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([18, 22, CARD_W + 18, CARD_H + 22], 46, fill=(0, 0, 0, 90))
        d.rounded_rectangle([0, 0, CARD_W, CARD_H], 46, fill=(255, 253, 246), outline=cor, width=16)
        e = emoji(lado["emoji"], 330)
        im.alpha_composite(e, (CARD_W // 2 - e.width // 2, 250 - e.height // 2))
        nm = lado["nome"]
        f = b.font(b.F_BLACK, 66)
        ls = nd.wrap(d, nm, f, CARD_W - 70)
        if len(ls) > 2:
            f = b.font(b.F_BLACK, 54)
            ls = nd.wrap(d, nm, f, CARD_W - 70)
        if len(ls) == 1:
            f = nd.fit(d, nm, 80, CARD_W - 70)
        lh = int(f.size * 1.12)
        y = 555 - lh * (len(ls) - 1) / 2
        for ln in ls:
            d.text((CARD_W // 2, y), ln, font=f, fill=(25, 30, 70), anchor="mm")
            y += lh
        _cache[k] = im
    return _cache[k]


def cartao_cinza(lado, cor):
    k = ("cg", lado["emoji"], lado["nome"], cor)
    if k not in _cache:
        im = cartao(lado, cor)
        g = ImageEnhance.Color(im).enhance(0.15)
        _cache[k] = ImageEnhance.Brightness(g).enhance(0.62)
    return _cache[k]


def vs(img, t, sc=1.0):
    d = ImageDraw.Draw(img)
    x, y = VS
    r = 78 * sc * (1 + 0.05 * math.sin(t * 6))
    d.ellipse([x - r - 8, y - r - 8, x + r + 8, y + r + 8], fill=b.WHITE)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(220, 35, 50))
    d.text((x, y + 4), "VS", font=b.font(b.F_BLACK, int(78 * sc)), fill=b.WHITE, anchor="mm")


def topo(img, r, txt, cor=b.WHITE, t=0.0):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([30, 25, 420, 115], 45, fill=b.WHITE, outline=b.NAVY, width=6)
    nn = r["parte_nome"]
    d.text((225, 71), nn, font=nd.fit(d, nn, 46, 350), fill=PARTE_COR[r["parte"]][1], anchor="mm")
    d.rounded_rectangle([440, 25, 1520, 115], 45, fill=(20, 20, 50), outline=b.WHITE, width=5)
    s = 1 + 0.03 * math.sin(t * 5)
    d.text((980, 71), txt, font=nd.fit(d, txt, int(60 * s), 1030), fill=cor, anchor="mm")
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


def pilula(img, cx, txt, cor, u):
    if u <= 0:
        return
    d = ImageDraw.Draw(img)
    f = nd.fit(d, txt, 56, CARD_W - 60)
    w = min(CARD_W, d.textlength(txt, font=f) + 80) * min(1.0, u)
    d.rounded_rectangle([cx - w / 2, PILL_Y - 55, cx + w / 2, PILL_Y + 55], 55, fill=cor, outline=b.WHITE, width=6)
    if u >= 0.8:
        d.text((cx, PILL_Y + 3), txt, font=f, fill=b.WHITE, anchor="mm")


def cartoes(img, r, t):
    """Entrada: cartão da esquerda vem da esquerda, o da direita da direita (0,4 s); VS pula depois."""
    u = min(1.0, eg.pula(min(1.0, t / 0.4))) if t < 0.45 else 1.0
    dx = int((1 - u) * 900)
    op.colar(img, cartao(r["lados"][0], COR_L), CX_L - dx + 15, CY + 15)
    op.colar(img, cartao(r["lados"][1], COR_R), CX_R + dx + 15, CY + 15)
    vs(img, t, max(0.05, min(1.0, eg.pula(max(0.0, (t - 0.3) / 0.3)))) if t < 0.65 else 1.0)


def pergunta_frames(r, fala, count, gancho=None, suspense=0.0):
    d_total = fala + count + suspense
    for i in range(int(d_total * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else max(0.0, 1 - (t - fala) / count)
        img = fundo(r["parte"], t)
        cartoes(img, r, t)
        if t >= fala + count:
            topo(img, r, "E A RESPOSTA É...", b.YELLOW, t)
        elif gancho and t < max(fala, 3.0):
            topo(img, r, gancho, b.YELLOW, t)
        elif r.get("aviso") and int(t * 1.2) % 2 == 1:
            topo(img, r, r["aviso"], b.YELLOW, t)
        else:
            topo(img, r, r["pergunta"], b.WHITE, t)
        timer(img, frac, count, t)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("assustado", 18)
        b.put_palito(img, pose, PAL[0], PAL[1], PAL[2], int(6 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(r, d):
    c = r["certo"]
    for i in range(int(d * FPS)):
        tt = i / FPS
        img = fundo(r["parte"], tt + 20)
        dd = ImageDraw.Draw(img)
        for k, (cx, cor) in enumerate(((CX_L, COR_L), (CX_R, COR_R))):
            lado = r["lados"][k]
            if k == c:
                sc = 1 + 0.06 * op.pula(min(1.0, tt / 0.35)) + 0.015 * math.sin(tt * 6)
                gw, gh = CARD_W * sc / 2 + 18, CARD_H * sc / 2 + 18
                dd.rounded_rectangle([cx - gw, CY - gh, cx + gw, CY + gh], 60, fill=(255, 240, 120))
                op.colar(img, cartao(lado, VERDE), cx + 15, CY + 15, sc)
            else:
                op.colar(img, cartao_cinza(lado, cor), cx + 15, CY + 15, 0.94)
            pilula(img, cx, lado["valor"], VERDE if k == c else (110, 110, 125), (tt - 0.25 - 0.15 * k) / 0.3)
        vs(img, tt, 0.85)
        nome = r["lados"][c]["nome"]
        topo(img, r, f"{nome}!  +1 SE ACERTOU", (90, 255, 140), tt)
        timer(img, 0.0, 1, tt)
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
        b.text_outline(dd, (720, 680), "10 DUELOS: QUAL GANHA?", nd.fit(dd, "10 DUELOS: QUAL GANHA?", 70, 1200), b.WHITE, w=7)
        b.selo(img, 720, 900, 1.0)
        b.put_palito(img, "maos_na_cintura", 600, 1620, 1060 + int((1 - s) * 500), int(5 * math.sin(t * 6)))
        yield img.convert("RGB")


def card_intro(nome_emoji):
    im = Image.new("RGBA", (300, 300), (255, 253, 246))
    e = emoji(nome_emoji, 220)
    im.alpha_composite(e, ((300 - e.width) // 2, (300 - e.height) // 2))
    return im


def intro_frames(d):
    fotos = [card_intro(n) for n in ("1f40b", "1f995", "1f3ce", "1f985")]
    return op.intro_rapida("QUAL É MAIOR?", "40 DUELOS", d, fotos=fotos, cor=3,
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
    for k in (0, 7, 10, 24, 32, 39):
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
    fo = Image.new("RGB", (5 * 390, math.ceil(TOTAL / 5) * 225), "black")
    for i, r in enumerate(R):
        im = list(resposta_frames(r, 1.2))[-1].resize((384, 216), Image.LANCZOS)
        fo.paste(im, ((i % 5) * 390, (i // 5) * 225))
    fo.save(os.path.join(out, "todas.jpg"), quality=85)
    print(out, f"duração estimada {duracao():.0f}s")


def main():
    tmp = tempfile.mkdtemp(prefix="quiz_duelo_")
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
