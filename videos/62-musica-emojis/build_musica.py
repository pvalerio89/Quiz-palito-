"""Quiz Palito — vídeo 62 "ADIVINHE A MÚSICA DO TIKTOK PELOS EMOJIS" (estilo PALCO, sem alternativas, ~10 min).

Estilo NOVO (2026-12-05: cada vídeo diferente do anterior; quiz "só com tempo", sem A/B/C): um TELÃO no meio do
palco com os emojis do nome da música, holofotes balançando, cronômetro REDONDO à esquerda e o Palito à direita.
No meio da contagem entra a DICA (o artista). Na resposta o telão mostra o NOME da música e do artista escritos,
com confete. 36 músicas em 4 níveis (fácil, médio, difícil, impossível) com tela de nível.
NUNCA tocar o áudio de nenhuma música nem mostrar letra: o fundo é Kevin MacLeod, como sempre.
Transição SPLASH, inscreva+like depois da 3ª, última música com coração, fim com "inscreva-se".
Uso: py -3 build_musica.py            (monta quiz-palito-musica-emojis.mp4)
     py -3 build_musica.py --previa   (prancha em previa/)
     py -3 build_musica.py --duracao  (só calcula a duração pelo tamanho das falas)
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
SAIDA = os.path.join(HERE, "quiz-palito-musica-emojis.mp4")
MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Carefree.mp3")
GANCHO = "SÓ COM EMOJIS!\nAS ÚLTIMAS SÃO IMPOSSÍVEIS!"
CURTIR_DEPOIS = 3
DICA_EM = 3.5                       # segundos de contagem antes da dica
NIVEL_COR = {1: ((120, 40, 200), (25, 8, 60)), 2: ((220, 40, 140), (60, 5, 45)),
             3: ((30, 110, 230), (8, 20, 70)), 4: ((200, 30, 40), (40, 5, 10))}
NEON = [(0, 230, 255), (255, 60, 200), (255, 230, 60), (90, 255, 120)]
TELA = (420, 170, 1340, 700)        # telão
TIMER = (205, 430, 125)             # cronômetro redondo: centro e raio
PAL = (560, 1680, 1010)
eg.TXT["pergunta"] = "MÚSICA"
eg.TXT["ultima"] = ("ÚLTIMA", "MÚSICA", "A MAIS DIFÍCIL!")
_cache = {}                         # só sprites de tamanho fixo
_rnd = random.Random(62)
CONFETE = [(_rnd.uniform(-1, 1), _rnd.uniform(0.3, 1.2), _rnd.choice(NEON + [(255, 255, 255)]), _rnd.uniform(0, 6))
           for _ in range(60)]


# ---------- palco ----------
def fundo(nivel, t=0.0):
    k = ("grad", nivel)
    if k not in _cache:
        g = b.gradient(*NIVEL_COR[nivel]).convert("RGBA")
        d = ImageDraw.Draw(g)
        d.rectangle([0, 900, W, H], fill=(15, 10, 30))                       # chão do palco
        for x in range(0, W, 120):
            d.line([(x, 900), (W / 2 + (x - W / 2) * 2.2, H)], fill=(45, 35, 80), width=3)
        d.line([(0, 900), (W, 900)], fill=(255, 255, 255), width=4)
        _cache[k] = g
    img = _cache[k].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for j, x0 in enumerate((260, 960, 1660)):                                  # holofotes balançando
        a = math.sin(t * 0.8 + j * 2.1) * 0.35
        cx, cy = x0 + 600 * math.sin(a), 1000
        c = NEON[(j + nivel) % len(NEON)]
        d.polygon([(x0 - 25, -10), (x0 + 25, -10), (cx + 230, cy), (cx - 230, cy)], fill=c + (38,))
        d.ellipse([cx - 240, cy - 50, cx + 240, cy + 50], fill=c + (55,))
    img.alpha_composite(lay)
    for j in range(5):                                                         # notinhas subindo
        y = (1000 - (t * 70 + j * 210) % 1100)
        x = 80 + j * 440 + 30 * math.sin(t * 1.5 + j)
        op.colar(img, nd.emoji("\U0001F3B5", 60), x, y, 0.8)
    return img


def tela_base(img, t, nivel):
    """Telão escuro com borda neon que troca de cor."""
    x0, y0, x1, y1 = TELA
    d = ImageDraw.Draw(img)
    c = NEON[int(t * 2) % len(NEON)]
    d.rounded_rectangle([x0 - 16, y0 - 16, x1 + 16, y1 + 16], 50, fill=c)
    d.rounded_rectangle([x0, y0, x1, y1], 40, fill=(18, 16, 40), outline=b.WHITE, width=6)
    for k in range(14):                                                        # lampadinhas
        xx = x0 + 30 + k * (x1 - x0 - 60) / 13
        on = (k + int(t * 6)) % 2 == 0
        d.ellipse([xx - 8, y1 + 22, xx + 8, y1 + 38], fill=b.YELLOW if on else (90, 80, 40))


def topo(img, r):
    d = ImageDraw.Draw(img)
    txt = f"NÍVEL {r['nivel_nome']}"
    d.rounded_rectangle([40, 40, 470, 120], 40, fill=b.WHITE, outline=b.NAVY, width=6)
    d.text((255, 81), txt, font=nd.fit(d, txt, 46, 390), fill=NIVEL_COR[r["nivel"]][0], anchor="mm")
    d.rounded_rectangle([1500, 40, 1880, 120], 40, fill=(20, 20, 50), outline=b.WHITE, width=5)
    d.text((1690, 81), f"MÚSICA {r['n']}/{TOTAL}", font=b.font(b.F_BLACK, 44), fill=b.WHITE, anchor="mm")


def emojis_sprite(r, tam):
    k = ("emo", r["n"], tam)
    if k not in _cache:
        txt = r["emojis"]
        # separa em "letras" de emoji (junta seletor de variação e bandeiras)
        partes, i = [], 0
        while i < len(txt):
            ch = txt[i]
            if 0x1F1E6 <= ord(ch) <= 0x1F1FF and i + 1 < len(txt):
                partes.append(txt[i:i + 2]); i += 2; continue
            if i + 1 < len(txt) and txt[i + 1] in "️\U0001F3FB\U0001F3FC\U0001F3FD\U0001F3FE\U0001F3FF":
                partes.append(txt[i:i + 2]); i += 2; continue
            partes.append(ch); i += 1
        ims = [nd.emoji(p, tam) for p in partes]
        gap = int(tam * 0.18)
        w = sum(im.width for im in ims) + gap * (len(ims) - 1)
        cv = Image.new("RGBA", (w, tam), (0, 0, 0, 0))
        x = 0
        for im in ims:
            cv.alpha_composite(im, (x, (tam - im.height) // 2))
            x += im.width + gap
        _cache[k] = cv
    return _cache[k]


def tam_emoji(r):
    n = len([c for c in r["emojis"] if c not in "️" and not (0x1F3FB <= ord(c) <= 0x1F3FF)])
    n -= sum(1 for c in r["emojis"] if 0x1F1E6 <= ord(c) <= 0x1F1FF) // 2
    return {1: 300, 2: 250, 3: 220}.get(n, 180)


def timer(img, frac, count, t):
    cx, cy, rr = TIMER
    d = ImageDraw.Draw(img)
    d.ellipse([cx - rr - 12, cy - rr - 12, cx + rr + 12, cy + rr + 12], fill=b.WHITE)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(30, 30, 60))
    if frac > 0.002:
        cor = (40, 200, 100) if frac > 0.3 else b.RED
        d.pieslice([cx - rr, cy - rr, cx + rr, cy + rr], -90, -90 + 360 * frac, fill=cor)
    d.ellipse([cx - rr + 28, cy - rr + 28, cx + rr - 28, cy + rr - 28], fill=(18, 16, 40))
    n = math.ceil(frac * count)
    sc = 1 + (0.15 * abs(math.sin(t * math.pi)) if frac < 0.3 else 0)
    d.text((cx, cy + 4), str(n) if n > 0 else "!", font=b.font(b.F_BLACK, int(110 * sc)), fill=b.WHITE, anchor="mm")


def dica(img, r, tt):
    s = eg.pula(tt / 0.3)
    if s <= 0.02:
        return
    txt = "DICA: " + r["artista"].upper()
    lay = Image.new("RGBA", (1300, 120), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([5, 5, 1295, 115], 55, fill=(170, 230, 255), outline=b.NAVY, width=7)
    d.text((650, 60), txt, font=nd.fit(d, txt, 56, 1220), fill=b.NAVY, anchor="mm")
    op.colar(img, lay, 880, 800, s)


def pontos(img):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([460, 950, 1300, 1030], 40, fill=(20, 20, 50), outline=b.WHITE, width=5)
    d.text((880, 991), "CONTA SEUS PONTOS!", font=b.font(b.F_BLACK, 50), fill=b.YELLOW, anchor="mm")


def pergunta_frames(r, fala, count, gancho=None):
    d_total = fala + count
    tam = tam_emoji(r)
    for i in range(int(d_total * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / count
        img = fundo(r["nivel"], t)
        tela_base(img, t, r["nivel"])
        topo(img, r)
        sp = emojis_sprite(r, tam)
        op.colar(img, sp, (TELA[0] + TELA[2]) / 2, (TELA[1] + TELA[3]) / 2 + 8 * math.sin(t * 2.5),
                 op.pula(t / 0.45) * (1 + 0.03 * math.sin(t * 4)))
        dd = ImageDraw.Draw(img)
        if t < fala + DICA_EM:
            b.text_outline(dd, (880, 800), "QUE MÚSICA É ESSA?", b.font(b.F_BLACK, 76), b.YELLOW, w=8)
        else:
            dica(img, r, t - fala - DICA_EM)
        timer(img, frac, count, t)
        pontos(img)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("assustado", 18)
        b.put_palito(img, pose, PAL[0], PAL[1], PAL[2], int(7 * math.sin(t * mexe)))
        if gancho:
            eg.faixa_gancho(img, 880, 140, gancho, t, max(fala, 3.0), larg=1350, size=66)
        yield op.zoom(img, 1.0 + 0.02 * t / d_total).convert("RGB")


def titulo_sprite(r):
    k = ("tit", r["n"])
    if k not in _cache:
        w, h = TELA[2] - TELA[0] - 60, 320
        cv = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(cv)
        f = b.font(b.F_BLACK, 110)
        linhas = nd.wrap(d, r["titulo"], f, w - 20)
        while len(linhas) > 2 and f.size > 40:
            f = b.font(b.F_BLACK, f.size - 6)
            linhas = nd.wrap(d, r["titulo"], f, w - 20)
        if len(linhas) == 1:
            f = nd.fit(d, r["titulo"], 120, w - 20)
        y0 = 125 - (len(linhas) - 1) * f.size * 0.5
        for i, l in enumerate(linhas):
            d.text((w / 2, y0 + i * f.size * 1.08), l, font=f, fill=b.WHITE, anchor="mm", stroke_width=6,
                   stroke_fill=b.NAVY)
        fa = nd.fit(d, r["artista"], 54, w - 20)
        d.text((w / 2, 285), r["artista"], font=fa, fill=b.YELLOW, anchor="mm", stroke_width=4, stroke_fill=b.NAVY)
        _cache[k] = cv
    return _cache[k]


def resposta_frames(r, d):
    tam = tam_emoji(r)
    for i in range(int(d * FPS)):
        tt = i / FPS
        img = fundo(r["nivel"], tt + 20)
        tela_base(img, tt, r["nivel"])
        topo(img, r)
        u = min(1.0, tt / 0.35)
        cx = (TELA[0] + TELA[2]) / 2
        op.colar(img, emojis_sprite(r, tam), cx, (TELA[1] + TELA[3]) / 2 - 175 * u, 1 - 0.55 * u)
        op.colar(img, titulo_sprite(r), cx, TELA[1] + 365, op.pula((tt - 0.1) / 0.35))
        dd = ImageDraw.Draw(img)
        if tt < 1.6:   # confete
            for x, v, c, fz in CONFETE:
                px = cx + x * 700 + 30 * math.sin(tt * 5 + fz)
                py = -40 + (tt * 900 * v)
                dd.rectangle([px - 9, py - 5, px + 9, py + 5], fill=c)
        eg.mais_um(img, 880, 800, tt, size=50)
        pontos(img)
        b.put_palito(img, "comemorando", PAL[0], PAL[1], PAL[2], -int(abs(24 * math.sin(tt * 7))))
        if tt < 0.2:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(150 * (1 - tt / 0.2)))))
        z = 1.08 - 0.06 * min(1, tt / 0.5) if tt < 0.5 else 1.02 + 0.02 * tt / d
        yield op.zoom(img, z).convert("RGB")


def nivel_frames(r, d):
    c1, c2 = NIVEL_COR[r["nivel"]]
    for i in range(int(d * FPS)):
        t = i / FPS
        img = nd.burst(c1, c2, t * 10).convert("RGBA")
        dd = ImageDraw.Draw(img)
        s = max(0.1, min(1.0, eg.pula(t / 0.4)))
        b.text_outline(dd, (720, 300), "NÍVEL", b.font(b.F_BLACK, int(130 * s)), b.WHITE, w=12)
        b.text_outline(dd, (720, 500), r["nivel_nome"], nd.fit(dd, r["nivel_nome"], int(200 * s), 1250), b.YELLOW, w=16)
        for j in range(4):
            on = j < r["nivel"]
            op.colar(img, nd.emoji("\U0001F525" if on else "⚪", 110), 470 + j * 165, 720,
                     s * (1 + (0.1 * math.sin(t * 8 + j) if on else 0)))
        b.selo(img, 720, 960, 1.0)
        b.put_palito(img, "maos_na_cintura", 600, 1620, 1060 + int((1 - s) * 500), int(5 * math.sin(t * 6)))
        yield img.convert("RGB")


def emoji_card(ch):
    im = Image.new("RGBA", (300, 300), b.WHITE)
    e = nd.emoji(ch, 230)
    im.alpha_composite(e, ((300 - e.width) // 2, (300 - e.height) // 2))
    return im


def intro_frames(d):
    fotos = [emoji_card(c) for c in ("\U0001F3B5", "\U0001F3A4", "\U0001F3A7", "\U0001F3B8")]
    return op.intro_rapida("ADIVINHE A MÚSICA", "PELOS EMOJIS!", d, fotos=fotos, cor=3,
                           abertura=os.path.join(HERE, "abertura.jpg"))


dur = lambda p: b.duration(p) if os.path.exists(p) else 1.5


def duracao():
    t = dur(A("intro.mp3")) + 0.4
    for r in R:
        n = r["n"]
        if n > 1 and r["nivel"] != R[n - 2]["nivel"]:
            t += dur(A(f"nivel{r['nivel']}.mp3")) + 0.9 + 1.0
        t += 1.0 + dur(A(f"q{n}.mp3")) + 0.3 + r["count"] + dur(A(f"p{n}.mp3")) + 1.0
    t += dur(A("curtir.mp3")) + 0.3 + 1.6 + dur(A("espero.mp3")) + 0.6
    t += dur(A("ultima.mp3")) + 0.8
    return t + dur(A("outro.mp3")) + 1.8


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    fr = [list(intro_frames(2.5))[40]]
    for k in (0, 9, 18, 21, 30, 35):
        r = R[k]
        fala = dur(A(f"q{r['n']}.mp3")) + 0.3
        if k in (9, 30):
            fr.append(list(nivel_frames(r, 1.0))[-1])
        pf = list(pergunta_frames(r, fala, r["count"], GANCHO if k == 0 else None))
        fr += [pf[15], pf[int((fala + DICA_EM + 1.0) * FPS)]]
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
    # todas as músicas (conferir emojis e nomes)
    fo = Image.new("RGB", (4 * 480, math.ceil(TOTAL / 4) * 170), "white")
    dd = ImageDraw.Draw(fo)
    for i, r in enumerate(R):
        x, y = (i % 4) * 480, (i // 4) * 170
        sp = emojis_sprite(r, 90)
        fo.paste(sp, (x + 240 - sp.width // 2, y + 10), sp)
        dd.text((x + 240, y + 125), f"{r['n']}. {r['titulo']}"[:34], font=b.font(b.F_BOLD, 20), fill="black", anchor="mm")
        dd.text((x + 240, y + 150), r["artista"][:40], font=b.font(b.F_BOLD, 16), fill="gray", anchor="mm")
    fo.save(os.path.join(out, "musicas.jpg"), quality=85)
    print(out, f"duração estimada {duracao():.0f}s")


def main():
    tmp = tempfile.mkdtemp(prefix="quiz_musica_")
    sfx = hu.make_sfx(tmp)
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
        if n == 1 or r["nivel"] != R[n - 2]["nivel"]:
            marcas[str(n)] = tl.t
        if n > 1 and r["nivel"] != R[n - 2]["nivel"]:
            v = A(f"nivel{r['nivel']}.mp3")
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
        if r.get("final"):
            for f in hu.ultima(tl, sfx, A("ultima.mp3")):
                tl.frame(f)
                ultimo = f
        fala = dur(A(f"q{n}.mp3")) + 0.3
        count = r["count"]
        gancho = GANCHO if n == 1 else None
        primeiro = next(pergunta_frames(r, fala, count, gancho))
        motion.sons(tl, sfx, "splash")
        for f in motion.transicao(ultimo, primeiro, "splash", n=n, total=TOTAL):
            tl.frame(f)
        t0 = tl.t
        tl.sound(A(f"q{n}.mp3"), at=t0 + 0.1)
        op.sons_pergunta(tl, sfx, t0, fala=fala, count=count, entrada=False)
        tl.sound(sfx["pop"], at=t0 + fala + DICA_EM)
        tl.sound(A(f"d{n}.mp3"), at=t0 + fala + DICA_EM + 0.1)
        if r.get("final"):
            for k in range(int((fala + count) / 0.8)):
                tl.sound(sfx["coracao"], at=t0 + k * 0.8, vol=0.6)
        for f in pergunta_frames(r, fala, count, gancho):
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
