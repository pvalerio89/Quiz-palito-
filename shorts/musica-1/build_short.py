"""Short "Adivinhe a música pelos emojis" (musica-1), do vídeo 62 (videos/62-musica-emojis).

Sem abertura (NOVO RITMO, 2026-11-17): a 1ª imagem já é a pergunta, com a chamada na faixa vermelha.
4 músicas do próprio longo, uma de cada nível (fácil, médio, difícil, impossível), no mesmo PALCO do longo:
telão com os emojis, holofotes, cronômetro redondo, DICA escrita (o artista) no meio da contagem e, na resposta,
o nome da música e do artista ESCRITOS. NUNCA tocar áudio de música nem mostrar letra. Transição SPLASH.
30 a 50 s, fala final curta. Descrição com o link do longo (LINK_DO_VIDEO_LONGO).
Uso: py -3 build_short.py            (gera vozes que faltam e monta o Short)
     py -3 build_short.py --previa   (prancha com quadros para conferir)
"""
import asyncio, json, math, os, sys, tempfile
from PIL import Image, ImageDraw

QP = next(p for p in [os.path.dirname(os.path.abspath(__file__))] + [os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * k)) for k in range(1, 6)] if os.path.basename(p) == "Quiz Palito")  # pasta raiz do projeto
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import short_base as s
from short_base import b, W, H, FPS
LONGO = os.path.join(QP, "videos", "62-musica-emojis")
sys.path.insert(0, LONGO)
import build_musica as bd         # telão, emojis, título e cores do longo
from build_musica import op, nd, eg

A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "short-musica-1.mp4")
CHAMADA = "SÓ COM EMOJIS! VOCÊ ACERTA?"   # frase própria do formato (diferente dos últimos Shorts)
MUSICA = os.path.join(QP, "musicas", "Fluffing a Duck.mp3")
COUNT = 4.0
DICA_EM = 2.0
MUSICAS = [8, 10, 19, 31]          # números no itens.json do longo (1 de cada nível)
R = {r["n"]: r for r in json.load(open(os.path.join(LONGO, "itens.json"), encoding="utf-8"))}
PERG = [R[n] for n in MUSICAS]
FALAS = {
    "q1": "Adivinhe a música do TikTok só pelos emojis! Fácil:",
    "q2": "Agora o nível médio!",
    "q3": "Nível difícil, a mais usada do TikTok!",
    "q4": "E a impossível!",
    "a1": "Morango do Nordeste!",
    "a2": "Pipoco, da Ana Castela!",
    "a3": "Peão Todo Tatuado!",
    "a4": "Apaga, apaga, apaga!",
    "final": "Tem trinta e seis no canal!",   # fala final curta (retenção) + chama para o longo
}
TELA = (70, 400, 1010, 900)
_cache = {}


def vozes():
    import edge_tts
    if os.path.exists("/root/.ccr/ca-bundle.crt"):  # só na nuvem do Claude (proxy)
        import ssl, edge_tts.communicate as _c
        _c._SSL_CTX = _c.SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
    os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
    for k, txt in FALAS.items():
        if not os.path.exists(A(f"{k}.mp3")):
            asyncio.run(edge_tts.Communicate(txt, "pt-BR-AntonioNeural", rate="+20%", pitch="+2Hz").save(A(f"{k}.mp3")))
            print("voz", k, "-", txt, flush=True)


def fundo(r, t):
    k = ("grad", r["nivel"])
    if k not in _cache:
        g = s.gradient(*bd.NIVEL_COR[r["nivel"]]).convert("RGBA")
        d = ImageDraw.Draw(g)
        d.rectangle([0, 1500, W, H], fill=(15, 10, 30))
        d.line([(0, 1500), (W, 1500)], fill=(255, 255, 255), width=4)
        _cache[k] = g
    img = _cache[k].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for j, x0 in enumerate((150, 540, 930)):
        a = math.sin(t * 0.8 + j * 2.1) * 0.35
        cx, cy = x0 + 400 * math.sin(a), 1560
        c = bd.NEON[(j + r["nivel"]) % len(bd.NEON)]
        d.polygon([(x0 - 20, -10), (x0 + 20, -10), (cx + 170, cy), (cx - 170, cy)], fill=c + (38,))
        d.ellipse([cx - 180, cy - 40, cx + 180, cy + 40], fill=c + (55,))
    img.alpha_composite(lay)
    return img


def telao(img, t):
    x0, y0, x1, y1 = TELA
    d = ImageDraw.Draw(img)
    c = bd.NEON[int(t * 2) % len(bd.NEON)]
    d.rounded_rectangle([x0 - 14, y0 - 14, x1 + 14, y1 + 14], 46, fill=c)
    d.rounded_rectangle([x0, y0, x1, y1], 38, fill=(18, 16, 40), outline=b.WHITE, width=6)


def topo(img, k, r):
    d = ImageDraw.Draw(img)
    s.pilula(d, 540, 215, f"NÍVEL {r['nivel_nome']}", b.RED, size=56, pad=40, h=96)
    d.rounded_rectangle([360, 285, 720, 350], 32, fill=(20, 20, 50), outline=b.WHITE, width=5)
    d.text((540, 318), f"MÚSICA {k}/{len(PERG)}", font=b.font(b.F_BLACK, 42), fill=b.WHITE, anchor="mm")


def timer(img, frac, t):
    cx, cy, rr = 540, 1080, 95
    d = ImageDraw.Draw(img)
    d.ellipse([cx - rr - 10, cy - rr - 10, cx + rr + 10, cy + rr + 10], fill=b.WHITE)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(30, 30, 60))
    if frac > 0.002:
        d.pieslice([cx - rr, cy - rr, cx + rr, cy + rr], -90, -90 + 360 * frac,
                   fill=(40, 200, 100) if frac > 0.3 else b.RED)
    d.ellipse([cx - rr + 22, cy - rr + 22, cx + rr - 22, cy + rr - 22], fill=(18, 16, 40))
    n = math.ceil(frac * COUNT)
    d.text((cx, cy + 3), str(n) if n > 0 else "!", font=b.font(b.F_BLACK, 84), fill=b.WHITE, anchor="mm")


def dica(img, r, tt):
    sc = eg.pula(tt / 0.3)
    if sc <= 0.02:
        return
    txt = r["artista"].upper()
    lay = Image.new("RGBA", (900, 170), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([5, 5, 895, 165], 50, fill=(170, 230, 255), outline=b.NAVY, width=7)
    d.text((450, 45), "DICA:", font=b.font(b.F_BLACK, 44), fill=b.RED, anchor="mm")
    d.text((450, 112), txt, font=nd.fit(d, txt, 54, 840), fill=b.NAVY, anchor="mm")
    op.colar(img, lay, 540, 1240, sc)


def zoom(img, z):
    if abs(z - 1) < 1e-3:
        return img
    w, h = img.size
    cw, ch = w / z, h / z
    x0, y0 = (w - cw) / 2, (h - ch) / 2
    return img.resize((w, h), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))


def pergunta_frames(k, r, fala):
    total = fala + COUNT
    tam = min(230, bd.tam_emoji(r))
    for n in range(int(total * FPS)):
        t = n / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / COUNT
        img = fundo(r, t)
        topo(img, k, r)
        telao(img, t)
        te = t + (1.0 if k == 1 else 0.0)   # 1ª pergunta já inteira no 1º quadro (sem abertura)
        sp = bd.emojis_sprite(r, tam)
        sc = min(1.0, 860 / sp.width)
        op.colar(img, sp, 540, 650 + 8 * math.sin(t * 2.5), sc * op.pula(te / 0.45))
        timer(img, frac, t)
        if t >= fala + DICA_EM:
            dica(img, r, t - fala - DICA_EM)
        pose = "pensando" if frac > 0.3 else "assustado"
        b.put_palito(img, pose, 250, 200, 1600, int(6 * math.sin(t * (5 if pose == "pensando" else 16))))
        if k == 1:  # chamada por cima da 1ª pergunta enquanto o gancho é falado
            eg.faixa_gancho(img, 540, 470, CHAMADA + "\nVALENDO!", t, max(2.5, fala), larg=900, size=62)
        yield zoom(img, 1.0 + 0.02 * t / total).convert("RGB")


def titulo_sprite(r):
    k = ("tit", r["n"])
    if k not in _cache:
        w = TELA[2] - TELA[0] - 50
        cv = Image.new("RGBA", (w, 300), (0, 0, 0, 0))
        d = ImageDraw.Draw(cv)
        f = b.font(b.F_BLACK, 96)
        linhas = nd.wrap(d, r["titulo"], f, w - 20)
        while len(linhas) > 2 and f.size > 40:
            f = b.font(b.F_BLACK, f.size - 6)
            linhas = nd.wrap(d, r["titulo"], f, w - 20)
        y0 = 115 - (len(linhas) - 1) * f.size * 0.5
        for i, l in enumerate(linhas):
            d.text((w / 2, y0 + i * f.size * 1.08), l, font=f, fill=b.WHITE, anchor="mm", stroke_width=6,
                   stroke_fill=b.NAVY)
        d.text((w / 2, 265), r["artista"], font=nd.fit(d, r["artista"], 48, w - 20), fill=b.YELLOW, anchor="mm",
               stroke_width=4, stroke_fill=b.NAVY)
        _cache[k] = cv
    return _cache[k]


def resposta_frames(k, r, dur):
    tam = min(230, bd.tam_emoji(r))
    for n in range(int(dur * FPS)):
        t = n / FPS
        img = fundo(r, t + 20)
        topo(img, k, r)
        telao(img, t)
        u = min(1.0, t / 0.35)
        sp = bd.emojis_sprite(r, tam)
        op.colar(img, sp, 540, 650 - 170 * u, min(1.0, 860 / sp.width) * (1 - 0.55 * u))
        op.colar(img, titulo_sprite(r), 540, 720, op.pula((t - 0.1) / 0.35))
        dd = ImageDraw.Draw(img)
        if t < 1.6:
            for x, v, c, fz in bd.CONFETE:
                px = 540 + x * 480 + 25 * math.sin(t * 5 + fz)
                py = 380 + t * 1100 * v
                dd.rectangle([px - 9, py - 5, px + 9, py + 5], fill=c)
        sc = eg.pula((t - 0.35) / 0.3)
        if sc > 0.02:
            op.colar(img, eg._faixa_sprite("+1 SE ACERTOU!", 700, 66, (40, 170, 70)), 540, 1080, sc)
        b.put_palito(img, "comemorando", 250, 200, 1600, -int(abs(14 * math.sin(t * 7))))
        yield zoom(img, 1.03 + 0.02 * t / dur).convert("RGB")


def final_base():
    img = s.fundo((120, 40, 200), (25, 8, 60), seed=5).convert("RGBA")
    d = ImageDraw.Draw(img)
    s.texto(d, (540, 330), "QUANTAS VOCÊ", 110, b.WHITE)
    s.texto(d, (540, 460), "ACERTOU?", 150, b.YELLOW)
    d.rounded_rectangle([300, 545, 780, 655], 50, fill=b.WHITE, outline=b.NAVY, width=7)
    d.text((540, 600), f"__ / {len(PERG)}", font=b.font(b.F_BLACK, 80), fill=b.NAVY, anchor="mm")
    d.rounded_rectangle([110, 690, 970, 830], 50, fill=b.RED, outline=b.WHITE, width=8)
    s.texto(d, (540, 760), "COMENTA SUA NOTA!", 66, b.WHITE, max_w=820)
    s.texto(d, (540, 900), "AS 36 MÚSICAS NO CANAL:", 58, b.WHITE, max_w=900)
    b.selo(img, 540, 1000, 1.3)
    b.put_palito(img, "apontando", 380, 540, 1520)
    return img


def final_frames(dur):
    bs = final_base()
    for n in range(int(dur * FPS)):
        yield zoom(bs, 1.0 + 0.05 * n / FPS / dur).convert("RGB")


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    fr = list(pergunta_frames(1, PERG[0], 3.0))
    ims = [fr[0], fr[40], fr[-10], list(resposta_frames(1, PERG[0], 1.5))[-1],
           list(pergunta_frames(3, PERG[2], 1.0))[-15], list(resposta_frames(4, PERG[3], 1.5))[-1],
           list(final_frames(1.0))[10]]
    sheet = Image.new("RGB", (len(ims) * 370, 640), (25, 25, 25))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((360, 640)), (i * 370, 0))
    sheet.save(os.path.join(out, "prancha.jpg"), quality=85)
    print(out)


def main():
    vozes()
    tmp = tempfile.mkdtemp(prefix="short_musica1_")
    sfx = op.make_sfx(tmp)
    video = os.path.join(tmp, "video.mp4")
    tl = s.Timeline(video)
    ultimo = None
    for k, r in enumerate(PERG, 1):
        q = A(f"q{k}.mp3")
        fala = s.duracao(q) + 0.2
        if ultimo is None:
            tl.sound(sfx["whoosh"], vol=0.6)
        else:   # transição SPLASH entre as perguntas (motion graphics, 2026-11-21)
            s.transicao(tl, sfx, ultimo, next(pergunta_frames(k, r, fala)), n=k, total=len(PERG))
        tl.sound(q, at=tl.t + 0.1, voz=True)
        for n in range(int(COUNT)):
            tl.sound(sfx["tick"], at=tl.t + fala + n, vol=0.8)
        tl.sound(sfx["pop"], at=tl.t + fala + DICA_EM)
        for f in pergunta_frames(k, r, fala):
            tl.frame(f)
        a = A(f"a{k}.mp3")
        tl.sound(sfx["ding"], vol=0.8)
        tl.sound(a, at=tl.t + 0.15, voz=True)
        for f in resposta_frames(k, r, s.duracao(a) + 0.8):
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
