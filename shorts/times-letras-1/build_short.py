"""Short "Fale um TIME com cada LETRA" (times-letras-1), do vídeo 65 (videos/65-times-a-z).

Mesmo formato do longo (pedido do Patrick, 2026-12-15): LETRA gigante, tempo para falar um time e depois 3 times
que valiam (escudo + nome). 4 letras, do fácil ao difícil (C, P, K, Z), sem abertura: a 1ª imagem já é a letra,
com a chamada na faixa vermelha. Transição SPLASH. Fala final curta + "o quiz completo tá no canal".
Uso: py -3 build_short.py            (gera vozes que faltam e monta o Short)
     py -3 build_short.py --previa   (prancha com quadros para conferir)
"""
import asyncio, json, math, os, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter

QP = next(p for p in [os.path.dirname(os.path.abspath(__file__))] + [os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k)) for k in range(1, 6)] if os.path.basename(p) == "Quiz Palito")  # pasta raiz do projeto
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import short_base as s
from short_base import b, W, H, FPS
sys.path.insert(0, os.path.join(QP, "videos", "modelo-opcoes"))
import engaja as eg

A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "short-times-letras-1.mp4")
V65 = os.path.join(QP, "videos", "65-times-a-z")
R = {r["letra"]: r for r in json.load(open(os.path.join(V65, "itens.json"), encoding="utf-8"))}
CRED = json.load(open(os.path.join(V65, "creditos.json"), encoding="utf-8"))
CHAMADA = "VOCÊ CHEGA ATÉ O Z?"   # s.CHAMADAS; diferente dos últimos 3 Shorts
MUSICA = os.path.join(QP, "musicas", "Fluffing a Duck.mp3")
COUNT = 4
LETRAS = ["C", "P", "K", "Z"]
CORES = [((40, 110, 230), (20, 40, 140)), ((120, 60, 210), (50, 20, 120)), ((0, 140, 200), (0, 60, 120)),
         ((200, 35, 50), (100, 10, 25))]
COR_LETRA = [(255, 140, 0), (40, 170, 90), (230, 50, 80), (160, 70, 220)]
# como falar (a tela mostra o nome certo)
FALA_Q = {"C": "Letra C! Fala um time!", "P": "Agora a letra P!", "K": "Complicou... letra K!",
          "Z": "A última! Letra Z!"}
FALA_R = {"C": "Corinthians, Cruzeiro ou Tchélsi!", "P": "Palmeiras, Pê Ésse Gê ou Porto!",
          "K": "Káiserslautern, Kachíma Ântlers ou Kauasáki Frontále!",
          "Z": "Zenít, Zaragoza ou Zúlte Uáreguem!"}
FALAS = {"gancho": "Você chega até o Z?", "final": "Comenta em qual travou! O A a Z completo tá no canal!"}
_cache = {}


def textos():
    t = {"final": FALAS["final"]}
    for k, l in enumerate(LETRAS, 1):
        t[f"q{k}"] = FALA_Q[l]
        t[f"a{k}"] = "Podia ser " + FALA_R[l]
    t["q1"] = f"{FALAS['gancho']} {FALA_Q[LETRAS[0]]}"
    return t


def vozes():
    import edge_tts
    if os.path.exists("/root/.ccr/ca-bundle.crt"):  # só na nuvem do Claude (proxy)
        import ssl, edge_tts.communicate as _c
        _c._SSL_CTX = _c.SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
    os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
    for k, txt in textos().items():
        if os.path.exists(A(f"{k}.mp3")) and os.path.getsize(A(f"{k}.mp3")) < 1024:
            os.remove(A(f"{k}.mp3"))
        if not os.path.exists(A(f"{k}.mp3")):
            asyncio.run(edge_tts.Communicate(txt, "pt-BR-AntonioNeural", rate="+20%", pitch="+2Hz").save(A(f"{k}.mp3")))
            print("voz", k, "-", txt, flush=True)


def escudo(arq, lado):
    im = Image.open(os.path.join(V65, "escudos", arq)).convert("RGBA")
    im.thumbnail((lado, lado), Image.LANCZOS)
    return im


def colar(img, spr, cx, cy, sc):
    if sc <= 0.02:
        return
    w, h = max(1, int(spr.width * sc)), max(1, int(spr.height * sc))
    im = spr if abs(sc - 1) < 1e-3 else spr.resize((w, h), Image.BILINEAR)
    img.alpha_composite(im, (int(cx - w / 2), int(cy - h / 2)))


def zoom(img, z):
    if abs(z - 1) < 1e-3:
        return img
    w, h = img.size
    cw, ch = w / z, h / z
    x0, y0 = (w - cw) / 2, (h - ch) / 2
    return img.resize((w, h), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))


def base(k, titulo):
    key = ("base", k, titulo)
    if key not in _cache:
        img = s.fundo(*CORES[k - 1], seed=k + 40).convert("RGBA")
        d = ImageDraw.Draw(img)
        s.texto(d, (540, 300), titulo, 70, b.YELLOW, max_w=960)
        s.pilula(d, 540, 395, f"LETRA {k} DE {len(LETRAS)}", b.NAVY, size=40, pad=30, h=76)
        b.selo(img, 540, 180, 1.0)
        _cache[key] = img
    return _cache[key].copy()


def letra_sprite(k, l):
    key = ("letra", l)
    if key not in _cache:
        L, m = 600, 30
        sp = Image.new("RGBA", (L + 2 * m, L + 2 * m), (0, 0, 0, 0))
        sh = Image.new("RGBA", sp.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([m, m + 16, m + L, m + L + 16], 60, fill=(0, 0, 40, 120))
        sp.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
        d = ImageDraw.Draw(sp)
        d.rounded_rectangle([m, m, m + L, m + L], 60, fill=b.WHITE, outline=b.NAVY, width=10)
        d.text((m + L / 2, m + L / 2 + 10), l, font=b.font(b.F_BLACK, 500), fill=COR_LETRA[k - 1], anchor="mm",
               stroke_width=14, stroke_fill=b.NAVY)
        _cache[key] = sp
    return _cache[key]


def time_sprite(nome, arq, cor):
    key = ("time", nome)
    if key not in _cache:
        w, h, m = 940, 250, 20
        sp = Image.new("RGBA", (w + 2 * m, h + 2 * m), (0, 0, 0, 0))
        b.shadowed_round_rect(sp, (m, m, m + w, m + h), 44, b.WHITE)
        d = ImageDraw.Draw(sp)
        d.rounded_rectangle([m, m, m + w, m + h], 44, outline=b.NAVY, width=7)
        e = escudo(arq, 210)
        sp.alpha_composite(e, (int(m + 135 - e.width / 2), int(m + h / 2 - e.height / 2)))
        d.rounded_rectangle([m + 270, m + 40, m + w - 30, m + h - 40], 36, fill=cor)
        fo = b.font(b.F_BLACK, 66)
        while d.textlength(nome, font=fo) > w - 340 and fo.size > 30:
            fo = b.font(b.F_BLACK, fo.size - 2)
        d.text((m + (270 + w - 30) / 2, m + h / 2), nome, font=fo, fill=b.WHITE, anchor="mm", stroke_width=4,
               stroke_fill=b.NAVY)
        _cache[key] = sp
    return _cache[key]


def pergunta_frames(k, l, fala):
    total = fala + COUNT
    for n in range(int(total * FPS)):
        t = n / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / COUNT
        te = t + (1.0 if k == 1 else 0.0)   # 1ª já inteira no 1º quadro (sem abertura)
        img = base(k, "FALE UM TIME COM A LETRA...")
        colar(img, letra_sprite(k, l), 540, 715 + 6 * math.sin(t * 2.2), eg.pula(te / 0.45) * (1 + 0.025 * math.sin(t * 4)))
        img = s.barra(img, frac, COUNT, t).convert("RGBA")
        if t >= fala:
            d = ImageDraw.Draw(img)
            sc = eg.pula((t - fala) / 0.3)
            if sc > 0.05:
                b.text_outline(d, (540, 1210), "FALA AÍ!", b.font(b.F_BLACK, max(8, int(90 * sc))), b.WHITE, w=9)
        if k == 1:
            eg.faixa_gancho(img, 540, 300, CHAMADA + "\nVALENDO!", t, max(2.5, fala), larg=900, size=66)
        yield zoom(img, 1.0 + 0.03 * t / total).convert("RGB")


def tempos(l, d):
    fr = FALA_R[l]
    nomes = fr.rstrip("!").replace(" ou ", ", ").split(", ")
    off = len("Podia ser ")
    tot = off + len(fr)
    pos, out = 0, []
    for nm in nomes:
        pos = fr.find(nm, pos)
        out.append(0.15 + d * (off + pos) / tot)
        pos += len(nm)
    return out


def resposta_frames(k, l, dur, tv):
    r = R[l]
    sps = [time_sprite(n, e, COR_LETRA[k - 1]) for n, e in zip(r["times"], r["escudos"])]
    for n in range(int(dur * FPS)):
        t = n / FPS
        img = base(k, f"PODIA SER... (LETRA {l})")
        for i, sp in enumerate(sps):
            colar(img, sp, 540, 620 + i * 300 + 4 * math.sin(t * 2.5 + i), eg.pula((t - tv[i]) / 0.35))
        if t > tv[2] + 0.5:
            d = ImageDraw.Draw(img)
            sc = eg.pula((t - tv[2] - 0.5) / 0.3)
            b.text_outline(d, (540, 1500), "FALOU OUTRO? COMENTA!", b.font(b.F_BLACK, max(8, int(64 * sc))), b.YELLOW, w=7)
        b.put_palito(img, "comemorando", 300, 540, 1880, -int(abs(20 * math.sin(t * 7))))
        if t < 0.2:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(130 * (1 - t / 0.2)))))
        yield zoom(img, 1.0 + 0.02 * t / dur).convert("RGB")


def final_base():
    img = s.fundo((120, 60, 210), (50, 20, 120), seed=3).convert("RGBA")
    d = ImageDraw.Draw(img)
    s.texto(d, (540, 330), "EM QUAL LETRA", 100, b.WHITE)
    s.texto(d, (540, 460), "VOCÊ TRAVOU?", 130, b.YELLOW)
    d.rounded_rectangle([110, 600, 970, 740], 50, fill=b.RED, outline=b.WHITE, width=8)
    s.texto(d, (540, 670), "COMENTA AÍ!", 80, b.WHITE, max_w=820)
    s.texto(d, (540, 860), "A a Z COMPLETO NO CANAL:", 56, b.WHITE, max_w=900)
    b.selo(img, 540, 960, 1.3)
    b.put_palito(img, "apontando", 380, 540, 1480)
    f = b.font(b.F_BOLD, 19)
    d.text((540, 1540), "Escudos: Wikipédia/Wikimedia Commons", font=f, fill=(235, 235, 245), anchor="mm")
    usados = {e for l in LETRAS for e in R[l]["escudos"]}
    linhas = [f"{k}: {c['autor'] or '-'} ({c['lic']})" for k, c in CRED.items() if c.get("arquivo") in usados]
    for i, t in enumerate(linhas):
        d.text((540, 1568 + i * 24), t[:70], font=f, fill=(235, 235, 245), anchor="mm")
    return img


def final_frames(dur):
    bs = final_base()
    for n in range(int(dur * FPS)):
        yield zoom(bs, 1.0 + 0.05 * n / FPS / dur).convert("RGB")


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    ims = []
    for k, l in ((1, "C"), (3, "K"), (4, "Z")):
        pf = list(pergunta_frames(k, l, 1.5))
        ims += [pf[0], pf[int(3.5 * FPS)], list(resposta_frames(k, l, 4.0, tempos(l, 3.0)))[-1]]
    ims.append(list(final_frames(1.0))[10])
    sheet = Image.new("RGB", (len(ims) * 370, 640), (25, 25, 25))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((360, 640)), (i * 370, 0))
    sheet.save(os.path.join(out, "prancha.jpg"), quality=85)
    print(out)


def main():
    vozes()
    tmp = tempfile.mkdtemp(prefix="short_letras_")
    sfx = b.make_sfx(tmp)
    video = os.path.join(tmp, "video.mp4")
    tl = s.Timeline(video)
    ultimo = None
    for k, l in enumerate(LETRAS, 1):
        q = A(f"q{k}.mp3")
        fala = s.duracao(q) + 0.2
        if ultimo is None:
            tl.sound(sfx["whoosh"], vol=0.6)
        else:
            s.transicao(tl, sfx, ultimo, next(pergunta_frames(k, l, fala)), n=l, total=len(LETRAS))
        tl.sound(q, at=tl.t + 0.1, voz=True)
        for n in range(COUNT):
            tl.sound(sfx["tick"], at=tl.t + fala + n, vol=0.8)
        for f in pergunta_frames(k, l, fala):
            tl.frame(f)
        a = A(f"a{k}.mp3")
        da = s.duracao(a)
        tv = tempos(l, da)
        tl.sound(sfx["ding"], vol=0.8)
        tl.sound(a, at=tl.t + 0.15, voz=True)
        for f in resposta_frames(k, l, da + 0.6, tv):
            tl.frame(f)
            ultimo = f
    tl.sound(sfx["whoosh"])
    tl.sound(A("final.mp3"), at=tl.t + 0.2, voz=True)
    for f in final_frames(s.duracao(A("final.mp3")) + 0.7):
        tl.frame(f)
    tl.close()
    s.mixar(tl, video, MUSICA, SAIDA)
    print(f"OK {SAIDA} ({tl.t:.1f}s)")


if __name__ == "__main__":
    previa() if "--previa" in sys.argv else main()
