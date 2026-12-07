"""Quiz Palito — vídeo 61 "ESCOLHA SEU PRESENTE DE NATAL" (jogo das ESCOLHAS, ~11 min). Estilo NOVO (2026-12-05:
nenhum vídeo igual ao anterior): sem pergunta e sem alternativas A/B/C, só 3 CAIXAS DE PRESENTE na tela.

Cada rodada: 3 caixas de cores diferentes (a fala diz as cores), contagem para escolher, e as 3 abrem uma de cada
vez: PRESENTÃO (estrela dourada), LEGAL (azul) ou MICO (vermelho). O espectador conta os presentões e comenta.
6 fases de 6 rodadas (presente, ceia, roupa, bichinho, férias, superpoder) com tela de fase; neve caindo no fundo,
cor de fundo por fase. Itens só com emojis (sem marcas). Transição SPLASH, inscreva+like depois da 3ª rodada,
tela "última escolha", resultado (quantos presentões?) e "inscreva-se".
Uso: py -3 build_natal.py            (monta quiz-palito-escolha-presente-natal.mp4)
     py -3 build_natal.py --previa   (prancha em previa/)
     py -3 build_natal.py --duracao  (só calcula a duração pelo tamanho das falas)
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

sys.path.insert(0, HERE)
from itens import COR

R = json.load(open(os.path.join(HERE, "itens.json"), encoding="utf-8"))
TOTAL = len(R)
A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "quiz-palito-escolha-presente-natal.mp4")
MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Wallpaper.mp3")
GANCHO = "ESCOLHA 1 CAIXA E\nCONTA SEUS PRESENTÕES!"
CURTIR_DEPOIS = 3
VERMELHO, DOURADO, AZUL = (220, 35, 50), (245, 185, 20), (40, 110, 225)
# fundo de cada fase (topo, base)
FASE_COR = {1: ((200, 30, 45), (110, 10, 25)), 2: ((30, 150, 80), (10, 75, 40)), 3: ((40, 90, 200), (15, 30, 100)),
            4: ((150, 60, 190), (60, 20, 100)), 5: ((0, 160, 175), (0, 80, 100)), 6: ((230, 120, 20), (150, 50, 10))}
BOX_X = (330, 790, 1250)            # centro das 3 caixas
BOX_Y = 640                         # centro do corpo da caixa
BW, BH = 330, 250                   # corpo da caixa
PAL = (520, 1700, 1010)             # Palito: altura, centro x, base
eg.TXT["ultima"] = ("ÚLTIMA", "ESCOLHA", "O MAIOR PRESENTE!")
eg.TXT["fim"] = ("FELIZ NATAL!", "INSCREVA-SE", "NO CANAL")
eg.TXT["pergunta"] = "RODADA"
_cache = {}                         # só sprites de tamanho fixo
_rnd = random.Random(7)
NEVE = [(_rnd.uniform(0, W), _rnd.uniform(0, H), _rnd.uniform(3, 9), _rnd.uniform(40, 120), _rnd.uniform(0, 6))
        for _ in range(80)]


def cor(nome):
    return COR[nome][2]


def claro(c):
    return sum(c) > 560


# ---------- fundo ----------
def fundo(fase, t=0.0):
    k = ("grad", fase)
    if k not in _cache:
        _cache[k] = b.gradient(*FASE_COR[fase]).convert("RGBA")
    img = _cache[k].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for x0, y0, r, v, fase_x in NEVE:   # neve caindo devagar
        y = (y0 + t * v) % (H + 20) - 10
        x = x0 + 18 * math.sin(t * 0.9 + fase_x)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 150))
    img.alpha_composite(lay)
    return img


# ---------- caixas ----------
def _laco(c):
    return VERMELHO if c in ("dourada", "laranja", "branca", "prata") else (255, 215, 60)


def corpo_sprite(c):
    k = ("corpo", c)
    if k not in _cache:
        cv = Image.new("RGBA", (BW + 40, BH + 40), (0, 0, 0, 0))
        d = ImageDraw.Draw(cv)
        d.rounded_rectangle([26, 30, 26 + BW, 30 + BH], 18, fill=(0, 0, 0, 70))           # sombra
        d.rounded_rectangle([14, 14, 14 + BW, 14 + BH], 18, fill=cor(c), outline=b.NAVY, width=8)
        esc = tuple(int(v * 0.8) for v in cor(c))
        d.rectangle([22, 14 + BH - 60, 14 + BW - 8, 14 + BH - 10], fill=esc)               # sombra de baixo
        lc = _laco(c)
        d.rectangle([14 + BW / 2 - 28, 18, 14 + BW / 2 + 28, 14 + BH - 4], fill=lc, outline=b.NAVY, width=5)
        _cache[k] = cv
    return _cache[k]


def tampa_sprite(c):
    k = ("tampa", c)
    if k not in _cache:
        lw = BW + 40
        cv = Image.new("RGBA", (lw + 40, 200), (0, 0, 0, 0))
        d = ImageDraw.Draw(cv)
        lc = _laco(c)
        cx = (lw + 40) / 2
        # laço: duas orelhas + nó
        d.ellipse([cx - 120, 20, cx - 6, 112], fill=lc, outline=b.NAVY, width=6)
        d.ellipse([cx + 6, 20, cx + 120, 112], fill=lc, outline=b.NAVY, width=6)
        d.ellipse([cx - 30, 70, cx + 30, 122], fill=lc, outline=b.NAVY, width=6)
        d.rounded_rectangle([20, 110, 20 + lw, 190], 16, fill=cor(c), outline=b.NAVY, width=8)
        d.rectangle([cx - 30, 114, cx + 30, 186], fill=lc, outline=b.NAVY, width=5)
        _cache[k] = cv
    return _cache[k]


def rotulo_sprite(c):
    """Pílula com o nome da cor embaixo da caixa."""
    k = ("rot", c)
    if k not in _cache:
        cv = Image.new("RGBA", (380, 100), (0, 0, 0, 0))
        d = ImageDraw.Draw(cv)
        d.rounded_rectangle([10, 10, 370, 90], 40, fill=cor(c), outline=b.WHITE, width=6)
        txt = COR[c][0]
        f = nd.fit(d, txt, 56, 320)
        d.text((190, 52), txt, font=f, fill=b.NAVY if claro(cor(c)) else b.WHITE, anchor="mm",
               stroke_width=0 if claro(cor(c)) else 3, stroke_fill=b.NAVY)
        _cache[k] = cv
    return _cache[k]


def estrela(d, cx, cy, r, fill, outline=b.NAVY):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill, outline=outline, width=4)


def tag_sprite(tipo):
    """PRESENTÃO! (dourado, estrelas) / LEGAL! (azul) / MICO! (vermelho)."""
    k = ("tag", tipo)
    if k not in _cache:
        txt, fill = {"top": ("PRESENTÃO!", DOURADO), "legal": ("LEGAL!", AZUL), "mico": ("MICO!", VERMELHO)}[tipo]
        cv = Image.new("RGBA", (420, 110), (0, 0, 0, 0))
        d = ImageDraw.Draw(cv)
        d.rounded_rectangle([10, 12, 410, 98], 43, fill=fill, outline=b.WHITE, width=6)
        d.text((210, 56), txt, font=b.font(b.F_BLACK, 54 if tipo != "top" else 50), fill=b.WHITE, anchor="mm",
               stroke_width=4, stroke_fill=b.NAVY)
        if tipo == "top":
            estrela(d, 40, 30, 30, (255, 240, 120))
            estrela(d, 380, 30, 30, (255, 240, 120))
        _cache[k] = cv
    return _cache[k]


def nome_sprite(nome):
    """Cartão branco com o nome do que saiu da caixa (cola na frente da caixa)."""
    k = ("nome", nome)
    if k not in _cache:
        cv = Image.new("RGBA", (400, 150), (0, 0, 0, 0))
        d = ImageDraw.Draw(cv)
        d.rounded_rectangle([8, 8, 392, 142], 30, fill=b.WHITE, outline=b.NAVY, width=6)
        txt = nome.upper()
        f = b.font(b.F_BLACK, 46)
        linhas = nd.wrap(d, txt, f, 350)
        while len(linhas) > 2 and f.size > 26:
            f = b.font(b.F_BLACK, f.size - 3)
            linhas = nd.wrap(d, txt, f, 350)
        y0 = 75 - (len(linhas) - 1) * f.size * 0.55
        for i, l in enumerate(linhas):
            d.text((200, y0 + i * f.size * 1.1), l, font=f, fill=b.NAVY, anchor="mm")
        _cache[k] = cv
    return _cache[k]


def brilho_sprite():
    if "brilho" not in _cache:
        g = Image.new("L", (420, 420), 0)
        ImageDraw.Draw(g).ellipse([60, 60, 360, 360], fill=230)
        g = g.filter(ImageFilter.GaussianBlur(45))
        cv = Image.new("RGBA", (420, 420), (255, 235, 120, 0))
        cv.putalpha(g)
        _cache["brilho"] = cv
    return _cache["brilho"]


# ---------- partes da tela ----------
def topo(img, r):
    d = ImageDraw.Draw(img)
    txt = f"FASE {r['fase']}: {r['fase_titulo']}"
    d.rounded_rectangle([60, 40, 760, 130], 45, fill=b.WHITE, outline=b.NAVY, width=7)
    d.text((410, 86), txt, font=nd.fit(d, txt, 54, 640), fill=VERMELHO, anchor="mm")
    nd.paste_c(img, nd.emoji(r["fase_emoji"], 84), 840, 86)
    d.rounded_rectangle([1430, 40, 1860, 130], 45, fill=(20, 30, 70), outline=b.WHITE, width=6)
    d.text((1645, 86), f"RODADA {r['n']}/{TOTAL}", font=b.font(b.F_BLACK, 50), fill=b.WHITE, anchor="mm")


def barra(img, frac, count):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = 130, 940, 1480, 990
    d.rounded_rectangle([x0 - 8, y0 - 8, x1 + 8, y1 + 8], 34, fill=b.WHITE)
    d.rounded_rectangle([x0, y0, x1, y1], 26, fill=(60, 70, 110))
    if frac > 0.002:
        d.rounded_rectangle([x0, y0, max(x0 + (x1 - x0) * frac, x0 + 52), y1], 26,
                            fill=(40, 190, 90) if frac > 0.3 else VERMELHO)
    n = math.ceil(frac * count)
    if n > 0:
        d.text(((x0 + x1) / 2, (y0 + y1) / 2), f"ESCOLHA!  {n}", font=b.font(b.F_BLACK, 42), fill=b.WHITE,
               anchor="mm", stroke_width=4, stroke_fill=b.NAVY)


def placar(img):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([200, 935, 1410, 1005], 35, fill=(20, 30, 70), outline=b.WHITE, width=5)
    estrela(d, 260, 970, 26, DOURADO)
    estrela(d, 1350, 970, 26, DOURADO)
    d.text((805, 971), "CONTA SEUS PRESENTÕES!", font=b.font(b.F_BLACK, 46), fill=b.WHITE, anchor="mm")


def caixa_fechada(img, k, c, t, sc=1.0, treme=0.0):
    x = BOX_X[k] + treme * math.sin(t * 38 + k * 2)
    y = BOX_Y + 6 * math.sin(t * 2.4 + k * 1.7)
    op.colar(img, corpo_sprite(c), x, y, sc)
    op.colar(img, tampa_sprite(c), x, y - (BH / 2 + 55) * sc, sc)
    op.colar(img, rotulo_sprite(c), BOX_X[k], 850, sc)


def base_rodada(r, t):
    img = fundo(r["fase"], t)
    topo(img, r)
    return img


def pergunta_frames(r, fala, count, gancho=None):
    d_total = fala + count
    for i in range(int(d_total * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / count
        img = base_rodada(r, t)
        dd = ImageDraw.Draw(img)
        s = op.pula(t / 0.4)
        if s > 0.05:
            b.text_outline(dd, (790, 225), "QUAL CAIXA VOCÊ ESCOLHE?", b.font(b.F_BLACK, max(8, int(70 * s))),
                           b.YELLOW, w=8)
        for k, c in enumerate(r["cores"]):
            caixa_fechada(img, k, c, t, op.pula((t - 0.15 - 0.15 * k) / 0.35), 6 if frac < 0.3 else 0)
        barra(img, frac, count)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("assustado", 18)
        b.put_palito(img, pose, PAL[0], PAL[1], PAL[2], int(7 * math.sin(t * mexe)))
        if gancho:
            eg.faixa_gancho(img, 790, 225, gancho, t, max(fala, 3.0), larg=1350, size=70)
        yield op.zoom(img, 1.0 + 0.02 * t / d_total).convert("RGB")


def revela_frames(r, inicios, d_total):
    """As 3 caixas abrem, uma em cada `inicios[k]` (segundos): a tampa voa, o item pula pra fora."""
    for i in range(int(d_total * FPS)):
        t = i / FPS
        img = base_rodada(r, t + 10)
        ultimo_tipo = None
        for k, c in enumerate(r["cores"]):
            cx = r["caixas"][k]
            tk = t - inicios[k]
            if tk < 0:
                caixa_fechada(img, k, c, t, 1.0, 3)
                continue
            ultimo_tipo = cx["tipo"]
            op.colar(img, corpo_sprite(c), BOX_X[k], BOX_Y)
            op.colar(img, rotulo_sprite(c), BOX_X[k], 850)
            if tk < 0.6:   # tampa voando pra cima e pro lado
                u = tk / 0.6
                op.colar(img, tampa_sprite(c), BOX_X[k] + (1 if k != 1 else -1) * 160 * u,
                         BOX_Y - (BH / 2 + 55) - 520 * u + 300 * u * u, 1.0 - 0.4 * u)
            s = op.pula((tk - 0.08) / 0.4)
            y = BOX_Y - 150 - 170 * min(1, tk / 0.35)
            if cx["tipo"] == "top" and s > 0.05:
                op.colar(img, brilho_sprite(), BOX_X[k], y, s * (1 + 0.08 * math.sin(t * 6)))
                dd = ImageDraw.Draw(img)
                for j in range(6):   # brilhinhos girando
                    a = t * 2 + j * math.pi / 3
                    estrela(dd, BOX_X[k] + 175 * math.cos(a), y + 150 * math.sin(a), 16, (255, 245, 150), b.WHITE)
            op.colar(img, nd.emoji(cx["emoji"], 220), BOX_X[k], y, s)
            op.colar(img, tag_sprite(cx["tipo"]), BOX_X[k], 220, op.pula((tk - 0.25) / 0.3))
            op.colar(img, nome_sprite(cx["nome"]), BOX_X[k], BOX_Y + 20, op.pula((tk - 0.2) / 0.3))
        placar(img)
        pose = {"top": "comemorando", "mico": "assustado", "legal": "apontando", None: "pensando"}[ultimo_tipo]
        b.put_palito(img, pose, PAL[0], PAL[1], PAL[2], -int(abs(14 * math.sin(t * 7))) if pose == "comemorando" else 0)
        yield img.convert("RGB")


def fase_frames(r, d):
    c1, c2 = FASE_COR[r["fase"]]
    for i in range(int(d * FPS)):
        t = i / FPS
        img = nd.burst(c1, c2, t * 10).convert("RGBA")
        dd = ImageDraw.Draw(img)
        s = max(0.1, min(1.0, eg.pula(t / 0.4)))
        b.text_outline(dd, (720, 250), f"FASE {r['fase']}", b.font(b.F_BLACK, int(120 * s)), b.YELLOW, w=12)
        b.text_outline(dd, (720, 420), r["fase_titulo"], b.font(b.F_BLACK, int(170 * s)), b.WHITE, w=15)
        op.colar(img, nd.emoji(r["fase_emoji"], 300), 720, 720, s * (1 + 0.06 * math.sin(t * 5)))
        b.selo(img, 720, 990, 1.0)
        b.put_palito(img, "acenando", 600, 1600, 1060 + int((1 - s) * 500), int(6 * math.sin(t * 6)))
        yield img.convert("RGB")


def resultado_frames(d):
    for i in range(int(d * FPS)):
        t = i / FPS
        img = fundo(1, t)
        dd = ImageDraw.Draw(img)
        s = max(0.1, min(1.0, eg.pula(t / 0.4)))
        b.text_outline(dd, (760, 130), "QUANTOS PRESENTÕES", b.font(b.F_BLACK, int(100 * s)), b.WHITE, w=10)
        b.text_outline(dd, (760, 250), "VOCÊ PEGOU?", b.font(b.F_BLACK, int(120 * s)), b.YELLOW, w=12)
        linhas = [("0 A 9", "ANO QUE VEM MELHORA!", (150, 150, 170)), ("10 A 17", "NATAL DE RESPEITO!", AZUL),
                  ("18 OU MAIS", "O PAPAI NOEL TE AMA!", DOURADO)]
        for j, (a, txt, c) in enumerate(linhas):
            e = eg.pula((t - 0.4 - 0.3 * j) / 0.35)
            if e <= 0.05:
                continue
            y = 420 + j * 150
            lay = Image.new("RGBA", (1300, 130), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            ld.rounded_rectangle([5, 5, 1295, 125], 55, fill=b.WHITE, outline=b.NAVY, width=7)
            ld.rounded_rectangle([18, 18, 380, 112], 45, fill=c, outline=b.NAVY, width=5)
            ld.text((199, 66), a, font=b.font(b.F_BLACK, 54), fill=b.WHITE, anchor="mm", stroke_width=4, stroke_fill=b.NAVY)
            ld.text((840, 66), txt, font=nd.fit(ld, txt, 62, 840), fill=b.NAVY, anchor="mm")
            op.colar(img, lay, 760, y, e)
        if t > 1.4:
            eg.faixa_gancho(img, 760, 930, "COMENTA O SEU NÚMERO!", t - 1.4, 99, larg=1100, size=72)
        b.put_palito(img, "apontando", 560, 1680, 1060, int(6 * math.sin(t * 6)))
        yield img.convert("RGB")


def emoji_card(ch):
    im = Image.new("RGBA", (300, 300), b.WHITE)
    e = nd.emoji(ch, 240)
    im.alpha_composite(e, ((300 - e.width) // 2, (300 - e.height) // 2))
    return im


def intro_frames(d):
    fotos = [emoji_card(c) for c in ("\U0001F381", "\U0001F384", "\U0001F385", "⛄")]
    return op.intro_rapida("ESCOLHA SEU PRESENTE", "DE NATAL!", d, fotos=fotos, cor=1,
                           abertura=os.path.join(HERE, "abertura.jpg"))


dur = lambda p: b.duration(p) if os.path.exists(p) else 1.5


def tempos_rodada(r):
    n = r["n"]
    fala = dur(A(f"q{n}.mp3")) + 0.3
    falas = [dur(A(f"a{n}_{k}.mp3")) for k in (1, 2, 3)]
    inicios, t = [], 0.2
    for f in falas:
        inicios.append(t)
        t += f + 0.25
    return fala, inicios, t + 0.6


def duracao():
    t = dur(A("intro.mp3")) + 0.4
    for r in R:
        if r["fase_fala"]:
            t += dur(A(f"f{r['fase']}.mp3")) + 0.9 + 1.0
        fala, _, dr = tempos_rodada(r)
        t += 1.0 + fala + r["count"] + dr
    t += dur(A("curtir.mp3")) + 0.3 + 1.6 + dur(A("espero.mp3")) + 0.6
    t += dur(A("ultima.mp3")) + 0.8 + dur(A("resultado.mp3")) + 1.2
    return t + dur(A("outro.mp3")) + 1.8


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    fr = [list(intro_frames(2.5))[40]]
    for k in (0, 7, 15, 22, 29, 35):
        r = R[k]
        fala, inicios, dr = tempos_rodada(r)
        if k in (7, 22):
            fr.append(list(fase_frames(r, 1.0))[-1])
        pf = list(pergunta_frames(r, fala, r["count"], GANCHO if k == 0 else None))
        fr += [pf[20], pf[int((fala + r["count"] - 0.8) * FPS)]]
        rv = list(revela_frames(r, inicios, dr))
        fr += [rv[int((inicios[1] + 0.5) * FPS)], rv[-1]]
    fr.append(list(motion.transicao(fr[-1], fr[2], "splash", n=8, total=TOTAL))[12])
    fr.append(list(hu.curtir_frames(3.0, 1.0))[-1])
    fr.append(list(hu.ultima_frames(1.0))[-1])
    fr.append(list(resultado_frames(2.5))[-1])
    fr.append(list(hu.inscreva_frames(1.0))[-1])
    cols = 3
    th = [f.resize((640, 360), Image.LANCZOS) for f in fr]
    pr = Image.new("RGB", (cols * 650, math.ceil(len(th) / cols) * 370), "black")
    for i, f in enumerate(th):
        pr.paste(f, ((i % cols) * 650, (i // cols) * 370))
    pr.save(os.path.join(out, "prancha.jpg"), quality=88)
    # todos os itens (conferir emojis)
    ims = Image.new("RGB", (12 * 160, math.ceil(TOTAL * 3 / 12) * 190), "white")
    dd = ImageDraw.Draw(ims)
    for i, (r, cx) in enumerate([(r, c) for r in R for c in r["caixas"]]):
        x, y = (i % 12) * 160, (i // 12) * 190
        e = nd.emoji(cx["emoji"], 120)
        ims.paste(e, (x + 80 - e.width // 2, y + 70 - e.height // 2), e)
        dd.text((x + 80, y + 150), cx["nome"][:18], font=b.font(b.F_BOLD, 16), fill="black", anchor="mm")
        dd.text((x + 80, y + 172), f"{r['n']} {cx['tipo']}", font=b.font(b.F_BOLD, 14), fill="gray", anchor="mm")
    ims.save(os.path.join(out, "itens.jpg"), quality=85)
    print(out, f"duração estimada {duracao():.0f}s")


def mico_som(tmp):
    p = os.path.join(tmp, "mico.wav")
    b.run(["ffmpeg", "-y", "-f", "lavfi", "-i",
           "aevalsrc='0.3*sin(2*PI*(330-140*t)*t)*(0.6+0.4*sin(2*PI*7*t))*exp(-1.2*t)':s=44100:d=0.9", p])
    return p


def main():
    tmp = tempfile.mkdtemp(prefix="quiz_natal_")
    sfx = hu.make_sfx(tmp)
    sfx["mico"] = mico_som(tmp)
    video = os.path.join(tmp, "video.mp4")
    tl = b.Timeline(video)
    marcas = {}
    di = dur(A("intro.mp3")) + 0.4
    tl.sound(A("intro.mp3"), at=0.15)   # intro rapidinha (Patrick, 2026-11-10)
    ultimo = None
    for f in intro_frames(di):
        tl.frame(f)
        ultimo = f
    for r in R:
        n = r["n"]
        if r["fase_fala"]:
            marcas[str(r["fase"])] = tl.t
            v = A(f"f{r['fase']}.mp3")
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
        if r["final"]:
            for f in hu.ultima(tl, sfx, A("ultima.mp3")):
                tl.frame(f)
                ultimo = f
        fala, inicios, dr = tempos_rodada(r)
        count = r["count"]
        gancho = GANCHO if n == 1 else None
        primeiro = next(pergunta_frames(r, fala, count, gancho))
        motion.sons(tl, sfx, "splash")
        for f in motion.transicao(ultimo, primeiro, "splash", n=n, total=TOTAL):
            tl.frame(f)
        t0 = tl.t
        tl.sound(A(f"q{n}.mp3"), at=t0 + 0.1)
        op.sons_pergunta(tl, sfx, t0, fala=fala, count=count, entrada=False)
        if r["final"]:
            for k in range(int((fala + count) / 0.8)):
                tl.sound(sfx["coracao"], at=t0 + k * 0.8, vol=0.6)
        for f in pergunta_frames(r, fala, count, gancho):
            tl.frame(f)
        t0 = tl.t
        for k, ini in enumerate(inicios):
            tipo = r["caixas"][k]["tipo"]
            tl.sound(sfx["pop"], at=t0 + ini)
            tl.sound({"top": sfx["acerto"], "mico": sfx["mico"], "legal": sfx["ding"]}[tipo], at=t0 + ini + 0.15,
                     vol=0.6)
            tl.sound(A(f"a{n}_{k + 1}.mp3"), at=t0 + ini + 0.1)
        for f in revela_frames(r, inicios, dr):
            tl.frame(f)
            ultimo = f
        if n == CURTIR_DEPOIS:
            for f in hu.curtir(tl, sfx, A("curtir.mp3"), A("espero.mp3")):
                tl.frame(f)
                ultimo = f
    marcas["final"] = tl.t
    v = A("resultado.mp3")
    tl.sound(sfx["whoosh"])
    tl.sound(v, at=tl.t + 0.3)
    for f in resultado_frames(dur(v) + 1.2):
        tl.frame(f)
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
