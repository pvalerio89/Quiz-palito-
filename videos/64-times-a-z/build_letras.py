"""Quiz Palito — vídeo 64 "Fale um TIME para cada LETRA de A a Z" (pedido do Patrick, 2026-12-15).

Formato (palavras do Patrick): aparece a LETRA grande, 10 segundos para a pessoa falar um time com essa letra, e
depois o vídeo mostra 3 respostas que valiam (escudo + nome), ex.: B -> Botafogo, Barcelona, Bahia.
Sem alternativas A/B/C: as 3 são exemplos. Letras de A a Z em ordem (X, Y, Z no fim são as mais difíceis).
Fundo azul/roxo (diferente do 63). Transição SPLASH, pedido de inscrição + like, tela da última, fim curto.
Uso: py -3 build_letras.py            (monta quiz-palito-times-a-z.mp4)
     py -3 build_letras.py --previa   (prancha em previa/)
     py -3 build_letras.py --duracao  (só calcula a duração pelo tamanho das falas)
"""
import json, math, os, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
VIDEOS = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(VIDEOS, "modelo-opcoes"))
import opcoes as op
import humano as hu
import engaja as eg
from opcoes import b, nd, W, H, FPS

eg.TXT["pergunta"] = "LETRA"                       # transição mostra "LETRA F" (não "PERGUNTA 6")
eg.TXT["ultima"] = ("ÚLTIMA", "LETRA", "A MAIS DIFÍCIL!")

op.CORES = [((40, 110, 230), (20, 40, 140)), ((120, 60, 210), (50, 20, 120)), ((0, 140, 200), (0, 60, 120))]
CRED = json.load(open(os.path.join(HERE, "creditos.json"), encoding="utf-8"))
R = json.load(open(os.path.join(HERE, "itens.json"), encoding="utf-8"))
TOTAL = len(R)
A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "quiz-palito-times-a-z.mp4")
MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Fluffing a Duck.mp3")
GANCHO = "FALE UM TIME COM CADA LETRA!"
CURTIR_DEPOIS = 3
METADE = 13
CORES_LETRA = [(255, 140, 0), (230, 50, 80), (40, 170, 90), (255, 190, 0), (0, 170, 200), (160, 70, 220)]
CARTAO_C, CARTAO = (700, 520), 560
CARD_W, CARD_H = 440, 540                 # cartão de cada time na revelação
CARD_X = (330, 820, 1310)
PAL = (1710, 1010, 520)                   # cx, base, altura do Palito
_cache = {}


def cor_letra(n):
    return CORES_LETRA[(n - 1) % len(CORES_LETRA)]


def letra_sprite(r):
    """Cartão branco com a LETRA gigante colorida."""
    k = ("letra", r["n"])
    if k not in _cache:
        m = 30
        sp = Image.new("RGBA", (CARTAO + 2 * m, CARTAO + 2 * m), (0, 0, 0, 0))
        sh = Image.new("RGBA", sp.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([m, m + 16, m + CARTAO, m + CARTAO + 16], 60, fill=(0, 0, 40, 120))
        sp.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
        d = ImageDraw.Draw(sp)
        d.rounded_rectangle([m, m, m + CARTAO, m + CARTAO], 60, fill=b.WHITE, outline=b.NAVY, width=10)
        d.text((m + CARTAO / 2, m + CARTAO / 2 + 10), r["letra"], font=b.font(b.F_BLACK, 470), fill=cor_letra(r["n"]),
               anchor="mm", stroke_width=14, stroke_fill=b.NAVY)
        _cache.clear() if len(_cache) > 40 else None
        _cache[k] = sp
    return _cache[k]


def escudo(arq, lado):
    im = Image.open(os.path.join(HERE, "escudos", arq)).convert("RGBA")
    im.thumbnail((lado, lado), Image.LANCZOS)
    return im


def time_sprite(nome, arq, cor):
    """Cartão de um time: escudo grande + nome embaixo numa faixa colorida."""
    k = ("time", nome)
    if k not in _cache:
        m = 20
        sp = Image.new("RGBA", (CARD_W + 2 * m, CARD_H + 2 * m), (0, 0, 0, 0))
        sh = Image.new("RGBA", sp.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([m, m + 12, m + CARD_W, m + CARD_H + 12], 44, fill=(0, 0, 40, 120))
        sp.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
        d = ImageDraw.Draw(sp)
        d.rounded_rectangle([m, m, m + CARD_W, m + CARD_H], 44, fill=b.WHITE, outline=b.NAVY, width=8)
        e = escudo(arq, 340)
        sp.alpha_composite(e, (int(m + CARD_W / 2 - e.width / 2), int(m + 30 + 170 - e.height / 2)))
        d.rounded_rectangle([m + 14, m + CARD_H - 140, m + CARD_W - 14, m + CARD_H - 14], 34, fill=cor)
        fo = b.font(b.F_BLACK, 52)
        linhas = [nome]
        if d.textlength(nome, font=fo) > CARD_W - 60 and " " in nome:
            ps = nome.split(" ")
            melhor = min(range(1, len(ps)), key=lambda i: abs(len(" ".join(ps[:i])) - len(" ".join(ps[i:]))))
            linhas = [" ".join(ps[:melhor]), " ".join(ps[melhor:])]
        while max(d.textlength(l, font=fo) for l in linhas) > CARD_W - 60 and fo.size > 26:
            fo = b.font(b.F_BLACK, fo.size - 2)
        cy = m + CARD_H - 77
        for i, l in enumerate(linhas):
            y = cy + (i - (len(linhas) - 1) / 2) * fo.size * 1.05
            d.text((m + CARD_W / 2, y), l, font=fo, fill=b.WHITE, anchor="mm", stroke_width=4, stroke_fill=b.NAVY)
        _cache[k] = sp
    return _cache[k]


def topo(img, r, txt):
    d = ImageDraw.Draw(img)
    d.ellipse([40, 28, 190, 178], fill=b.ORANGE, outline=b.WHITE, width=8)
    d.text((115, 101), r["letra"], font=b.font(b.F_BLACK, 90), fill=b.WHITE, anchor="mm", stroke_width=3,
           stroke_fill=b.NAVY)
    b.text_outline(d, (850, 92), txt, nd.fit(d, txt, 92, 1150), b.YELLOW, w=10)
    d.text((850, 168), f"LETRA {r['n']} DE {TOTAL}", font=b.font(b.F_BLACK, 34), fill=b.WHITE, anchor="mm",
           stroke_width=4, stroke_fill=b.NAVY)
    b.selo(img, 1730, 100, 0.7)


def alfabeto(img, r, y=1040):
    """Fileira A..Z embaixo: as já feitas em amarelo, a atual grande."""
    d = ImageDraw.Draw(img)
    x0, passo = 130, (1480 - 130) / 25
    for i in range(26):
        c = chr(65 + i)
        atual = c == r["letra"]
        feita = c < r["letra"]
        fo = b.font(b.F_BLACK, 46 if atual else 32)
        cor = b.YELLOW if atual else (b.WHITE if feita else (150, 170, 220))
        d.text((x0 + i * passo, y), c, font=fo, fill=cor, anchor="mm", stroke_width=4 if atual else 2,
               stroke_fill=b.NAVY)


def base_letra(r, t):
    img = op.fundo(r["n"], t)
    topo(img, r, "FALE UM TIME COM A LETRA...")
    return img


def letra_frames(r, fala, count, gancho=None):
    sp = letra_sprite(r)
    d_total = fala + count
    for i in range(int(d_total * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / count
        img = base_letra(r, t)
        bate = 1 + 0.025 * math.sin(t * 4)
        op.colar(img, sp, CARTAO_C[0], CARTAO_C[1] + 6 * math.sin(t * 2.2), op.pula(t / 0.45) * bate)
        op.barra(img, frac, count)
        alfabeto(img, r)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("assustado", 18)
        b.put_palito(img, pose, PAL[2] + 40, PAL[0] - 60, PAL[1] - 10, int(7 * math.sin(t * mexe)))
        if t >= fala:
            dd = ImageDraw.Draw(img)
            s = eg.pula((t - fala) / 0.3)
            if s > 0.05:
                b.text_outline(dd, (1300, 330), "FALA AÍ!", b.font(b.F_BLACK, max(8, int(78 * s))), b.WHITE, w=8)
        if gancho:
            eg.faixa_gancho(img, 850, 122, gancho, t, max(fala, 2.5), larg=1350, size=78)
        yield op.zoom(img, 1.0 + 0.03 * t / d_total).convert("RGB")


def primeiro_quadro(r):
    img = base_letra(r, 0.0)
    op.barra(img, 1.0, r["count"])
    alfabeto(img, r)
    b.put_palito(img, "pensando", PAL[2] + 40, PAL[0] - 60, PAL[1] - 10, 0)
    return img.convert("RGB")


def revela_frames(r, d, tempos):
    """Os 3 times entram um a um (tempos = segundos de entrada de cada cartão)."""
    cor = cor_letra(r["n"])
    sps = [time_sprite(n, e, cor) for n, e in zip(r["times"], r["escudos"])]
    for i in range(int(d * FPS)):
        t = i / FPS
        img = op.fundo(r["n"], 3 + t)
        topo(img, r, f"PODIA SER... (LETRA {r['letra']})")
        for k, sp in enumerate(sps):
            s = op.pula((t - tempos[k]) / 0.35)
            if s > 0.02:
                op.colar(img, sp, CARD_X[k], 560 + 6 * math.sin(t * 2.5 + k), s)
        if t > tempos[2] + 0.6:
            dd = ImageDraw.Draw(img)
            s = eg.pula((t - tempos[2] - 0.6) / 0.3)
            b.text_outline(dd, (820, 905), "FALOU OUTRO? COMENTA!", b.font(b.F_BLACK, max(8, int(60 * s))),
                           b.YELLOW, w=7)
        alfabeto(img, r)
        b.put_palito(img, "comemorando", PAL[2], PAL[0], PAL[1], -int(abs(22 * math.sin(t * 7))))
        if t < 0.2:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(130 * (1 - t / 0.2)))))
        yield op.zoom(img, 1.0 + 0.02 * t / d).convert("RGB")


def tempos_revela(r):
    """Cada cartão entra quando o nome dele é falado (estimativa pelo tamanho do texto da fala)."""
    fr = r["fala_r"]
    corpo = fr.split("!")[0]
    nomes = corpo.replace("Podia ser ", "").replace(" ou ", ", ").split(", ")
    total = max(1, len(fr))
    dvoz = dur(A(f"p{r['n']}.mp3"))
    pos, t = 0, []
    for nm in nomes[:3]:
        pos = fr.find(nm, pos)
        t.append(0.3 + dvoz * pos / total)
        pos += len(nm)
    while len(t) < 3:
        t.append(t[-1] + 0.8 if t else 0.3)
    return t


def placar_frames(dur_, titulo, sub):
    c1, c2 = (120, 60, 210), (50, 20, 120)
    for i in range(int(dur_ * FPS)):
        t = i / FPS
        img = nd.burst(c1, c2, t * 12).convert("RGBA")
        d = ImageDraw.Draw(img)
        s = min(1.0, t / 0.3)
        b.text_outline(d, (800, 300), titulo, b.font(b.F_BLACK, int(150 * (0.5 + 0.5 * s))), b.YELLOW, w=14)
        b.text_outline(d, (800, 500), sub, b.font(b.F_BLACK, int(90 * (0.5 + 0.5 * s))), b.WHITE, w=10)
        b.selo(img, 800, 800, 1.1)
        b.put_palito(img, "apontando", 620, 1620 + int((1 - s) * 700), 1060, int(6 * math.sin(t * 5)))
        yield img.convert("RGB")


def creditos_base():
    img = Image.new("RGBA", (W, H), (20, 28, 60, 255))
    d = ImageDraw.Draw(img)
    d.text((W / 2, 46), "CRÉDITOS DAS IMAGENS", font=b.font(b.F_BLACK, 40), fill=b.YELLOW, anchor="mm")
    d.text((W / 2, 92), "Escudos: Wikipédia/Wikimedia Commons (autor, licença e arquivo). Marcas dos clubes.",
           font=b.font(b.F_BOLD, 22), fill=b.WHITE, anchor="mm")
    f = b.font(b.F_BOLD, 16)
    itens = [f"{k}: {c['autor'] or '-'} ({c['lic']}), {c['file'].replace('_', ' ')}" for k, c in CRED.items()]
    meio = (len(itens) + 1) // 2
    for col, parte in enumerate((itens[:meio], itens[meio:])):
        for i, t in enumerate(parte):
            while d.textlength(t, font=f) > W / 2 - 60:
                t = t[:-2]
            d.text((30 + col * W / 2, 125 + i * 23), t, font=f, fill=b.WHITE)
    d.text((W / 2, H - 28), "Quiz Palito.", font=b.font(b.F_BOLD, 22), fill=(180, 190, 220), anchor="mm")
    return img


dur = lambda p: b.duration(p) if os.path.exists(p) else 1.5


def duracao():
    t = dur(A("intro.mp3")) + 0.4
    for r in R:
        n = r["n"]
        t += 0.6 + dur(A(f"q{n}.mp3")) + 0.3 + r["count"] + dur(A(f"p{n}.mp3")) + 1.2
        if n == METADE:
            t += dur(A("metade.mp3")) + 0.8
    t += dur(A("curtir.mp3")) + 0.3 + 1.6 + dur(A("espero.mp3")) + 0.6
    t += dur(A("ultima.mp3")) + 0.8
    return t + dur(A("outro.mp3")) + 1.8 + 5


def intro_frames(d):
    fotos = []
    for arq in ("flamengo.png", "real-madrid.png", "palmeiras.png", "barcelona.png"):
        q = Image.new("RGBA", (170, 170), (255, 255, 255, 255))
        e = escudo(arq, 150)
        q.alpha_composite(e, ((170 - e.width) // 2, (170 - e.height) // 2))
        fotos.append(q)
    return op.intro_rapida("TIMES DE A a Z", "1 POR LETRA!", d, fotos=fotos, cor=1,
                          abertura=os.path.join(HERE, "abertura.jpg"))


def bloco(tl, sfx, r, ultimo, gancho=None):
    """Transição + letra falada + 10 s + revelação dos 3 times. Agenda os sons e devolve os quadros."""
    n = r["n"]
    import motion
    motion.sons(tl, sfx, op.TRANSICAO)
    yield from motion.transicao(ultimo, primeiro_quadro(r), op.TRANSICAO, n=r["letra"], total=TOTAL)
    vq, vr = A(f"q{n}.mp3"), A(f"p{n}.mp3")
    fala = dur(vq) + 0.3
    t0 = tl.t
    tl.sound(vq, at=t0 + 0.1)
    tl.sound(sfx["pop"], at=t0 + 0.3, vol=0.8)
    count = r["count"]
    for s_ in range(int(count)):
        tl.sound(sfx["tick"], at=t0 + fala + s_, vol=0.7)
        if s_ >= count - 3:
            tl.sound(sfx["tique"], at=t0 + fala + s_ + 0.5, vol=0.6)
    if r.get("final"):
        for k in range(int((fala + count) / 0.8)):
            tl.sound(sfx["coracao"], at=t0 + k * 0.8, vol=0.6)
    yield from letra_frames(r, fala, count, gancho)
    t1 = tl.t
    tempos = tempos_revela(r)
    tl.sound(sfx["acerto"], at=t1, vol=0.7)
    tl.sound(vr, at=t1 + 0.3)
    for k in range(3):
        tl.sound(sfx["pop"], at=t1 + tempos[k], vol=0.8)
    yield from revela_frames(r, dur(vr) + 1.2, tempos)


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    fr = [list(intro_frames(2.5))[40]]
    for k in (0, 1, 10, 23):
        r = R[k]
        f = dur(A(f"q{r['n']}.mp3")) + 0.3
        lf = letra_frames(r, f, r["count"], GANCHO if k == 0 else None)
        for i, q in enumerate(lf):
            if i in (15, int((f + 6) * FPS)):
                fr.append(q)
        fr.append(list(revela_frames(r, 4.5, tempos_revela(r)))[-1])
    fr.append(list(motion_tr(fr[-1], R[5]))[9])
    fr.append(list(placar_frames(0.5, "METADE!", "13 LETRAS, FALTAM 13"))[-1])
    fr.append(list(hu.curtir_frames(3.0, 1.0))[-1])
    fr.append(list(hu.ultima_frames(1.0))[-1])
    fr.append(list(hu.inscreva_frames(1.0))[-1])
    fr.append(creditos_base().convert("RGB"))
    cols = 3
    th = [f.resize((640, 360), Image.LANCZOS) for f in fr]
    pr = Image.new("RGB", (cols * 650, math.ceil(len(th) / cols) * 370), "black")
    for i, f in enumerate(th):
        pr.paste(f, ((i % cols) * 650, (i // cols) * 370))
    pr.save(os.path.join(out, "prancha.jpg"), quality=88)
    # todas as letras com os 3 times, para conferir
    fo = Image.new("RGB", (4 * 480, math.ceil(TOTAL / 4) * 190), "white")
    dd = ImageDraw.Draw(fo)
    for i, r in enumerate(R):
        x, y = (i % 4) * 480, (i // 4) * 190
        dd.text((x + 30, y + 80), r["letra"], font=b.font(b.F_BLACK, 80), fill=cor_letra(r["n"]), anchor="mm")
        for k, (nm, e) in enumerate(zip(r["times"], r["escudos"])):
            im = escudo(e, 110)
            fo.paste(im, (x + 70 + k * 135 + (110 - im.width) // 2, y + 10 + (110 - im.height) // 2), im)
            dd.text((x + 125 + k * 135, y + 140), nm[:16], font=b.font(b.F_BOLD, 13), fill="black", anchor="mm")
    fo.save(os.path.join(out, "letras.jpg"), quality=85)
    print(out, f"duração estimada {duracao():.0f}s")


def motion_tr(antes, r):
    import motion
    return motion.transicao(antes, primeiro_quadro(r), op.TRANSICAO, n=r["letra"], total=TOTAL)


def main():
    tmp = tempfile.mkdtemp(prefix="quiz_letras_")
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
        if n in (1, 9, 18, 24):
            marcas[r["letra"]] = tl.t
        if r.get("final"):
            for f in hu.ultima(tl, sfx, A("ultima.mp3")):
                tl.frame(f)
                ultimo = f
        for f in bloco(tl, sfx, r, ultimo, GANCHO if n == 1 else None):
            tl.frame(f)
            ultimo = f
        if n == CURTIR_DEPOIS:
            for f in hu.curtir(tl, sfx, A("curtir.mp3"), A("espero.mp3")):
                tl.frame(f)
                ultimo = f
        if n == METADE:
            v = A("metade.mp3")
            tl.sound(sfx["whoosh"])
            tl.sound(v, at=tl.t + 0.3)
            for f in placar_frames(dur(v) + 0.8, "METADE!", "13 LETRAS, FALTAM 13"):
                tl.frame(f)
                ultimo = f
        print(f"{r['letra']} ({tl.t / 60:.1f} min)", flush=True)
    marcas["final"] = tl.t
    for f in hu.inscreva(tl, sfx, A("outro.mp3")):
        tl.frame(f)
    cr = creditos_base().convert("RGB")
    for _ in range(int(5 * FPS)):
        tl.frame(cr)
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
