"""Quiz Palito — vídeo 66 "ACHE O EMOJI DIFERENTE" (teste de visão, estilo GRADE, ~11 min).

Estilo NOVO (2026-12-05: cada vídeo diferente do anterior; 65 foi letras, 64 enigmas): uma GRADE branca grande
de emojis iguais com um diferente escondido, cronômetro redondo à direita e o Palito embaixo dele.
REGRA (Patrick, 2026-12-20): NADA de tarja/faixa por cima da imagem. Todo texto fica na barra do topo (fora da
grade); o gancho da 1ª rodada também vai na barra do topo. Na DICA (níveis difícil e gênio) a metade da grade onde
o diferente NÃO está fica cinza, e o texto da dica vai na barra do topo.
Resposta: o resto escurece, o diferente cresce dentro de um círculo verde pulsando, "+1 SE ACERTOU!" ao lado.
40 rodadas em 4 níveis (fácil, médio, difícil, gênio) com tela de nível. Transição SPLASH, inscreva+like depois
da 3ª, última rodada com coração, fim com "inscreva-se". Voz nova (automacao/voz.py).
Uso: py -3 build_emoji.py            (monta quiz-palito-emoji-diferente.mp4)
     py -3 build_emoji.py --previa   (prancha em previa/)
     py -3 build_emoji.py --duracao  (só calcula a duração pelo tamanho das falas)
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
SAIDA = os.path.join(HERE, "quiz-palito-emoji-diferente.mp4")
MUSICA = os.path.join(os.path.dirname(VIDEOS), "musicas", "Wallpaper.mp3")
GANCHO = "40 RODADAS: AS ÚLTIMAS SÃO DE GÊNIO!"
CURTIR_DEPOIS = 3
NIVEL_COR = {1: ((40, 170, 120), (10, 80, 60)), 2: ((40, 110, 230), (15, 40, 140)),
             3: ((150, 60, 210), (60, 20, 110)), 4: ((220, 60, 60), (110, 15, 30))}
GRADE = (60, 150, 1480, 1050)       # painel branco da grade (nada por cima dele)
TIMER = (1700, 290, 115)
PAL = (520, 1700, 1050)
eg.TXT["pergunta"] = "RODADA"
eg.TXT["ultima"] = ("ÚLTIMA", "RODADA", "A MAIS DIFÍCIL!")
_cache = {}                          # só coisas de tamanho fixo (fundos e emojis por tamanho)


def emoji(nome, tam):
    k = ("e", nome, tam)
    if k not in _cache:
        im = Image.open(A(os.path.join("emoji", nome + ".png"))).convert("RGBA")
        r = tam / max(im.size)
        _cache[k] = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    return _cache[k]


def fundo(nivel, t=0.0):
    k = ("f", nivel)
    if k not in _cache:
        _cache[k] = b.gradient(*NIVEL_COR[nivel]).convert("RGBA")
    img = _cache[k].copy()
    d = ImageDraw.Draw(img)
    for j in range(7):                                   # bolinhas subindo no fundo (fora da grade quase sempre)
        y = H - (t * 50 + j * 170) % (H + 100)
        x = 1560 + (j % 3) * 120 + 20 * math.sin(t + j)
        d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=(255, 255, 255, 60))
    return img


def celulas(r):
    x0, y0, x1, y1 = GRADE
    cols, rows = r["cols"], r["rows"]
    cel = min((x1 - x0 - 40) / cols, (y1 - y0 - 40) / rows)
    gx = (x0 + x1) / 2 - cel * cols / 2
    gy = (y0 + y1) / 2 - cel * rows / 2
    return cel, [[(gx + cel * (c + 0.5), gy + cel * (l + 0.5)) for l in range(rows)] for c in range(cols)]


def painel(img):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = GRADE
    d.rounded_rectangle([x0 + 8, y0 + 12, x1 + 8, y1 + 12], 40, fill=(0, 0, 0, 70))
    d.rounded_rectangle(GRADE, 40, fill=(255, 255, 255), outline=b.NAVY, width=7)


def grade_pronta(r):
    """Painel com todos os emojis parados (uma imagem por rodada; limpa a anterior para não encher a RAM)."""
    k = ("g", r["n"])
    if k not in _cache:
        for kk in [kk for kk in _cache if kk[0] == "g"]:
            del _cache[kk]
        cv = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        painel(cv)
        cel, pos = celulas(r)
        tam = int(cel * 0.8)
        for c in range(r["cols"]):
            for l in range(r["rows"]):
                nome = r["dif"] if [c, l] == list(r["pos"]) else r["base"]
                op.colar(cv, emoji(nome, tam), *pos[c][l])
        _cache[k] = cv
    return _cache[k]


def grade_entrando(img, r, t):
    """Os emojis entram em onda (0,6 s) e depois ficam parados para dar para procurar."""
    if t >= 0.75:
        img.alpha_composite(grade_pronta(r))
        return
    painel(img)
    cel, pos = celulas(r)
    tam = int(cel * 0.8)
    for c in range(r["cols"]):
        for l in range(r["rows"]):
            s = eg.pula((t - (c + l) * 0.025) / 0.3)
            if s > 0.02:
                nome = r["dif"] if [c, l] == list(r["pos"]) else r["base"]
                op.colar(img, emoji(nome, tam), *pos[c][l], s)


def apagar_metade(img, r, lado, a):
    """Cinza por cima da metade da grade onde o diferente NÃO está (lado = 'esquerda' ou 'direita')."""
    x0, y0, x1, y1 = GRADE
    mx = (x0 + x1) / 2
    box = [x0, y0, mx, y1] if lado == "esquerda" else [mx, y0, x1, y1]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).rectangle(box, fill=(70, 70, 90, int(200 * a)))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle(GRADE, 40, fill=255)
    lay.putalpha(Image.composite(lay.getchannel("A"), Image.new("L", (W, H), 0), m))
    img.alpha_composite(lay)


def topo(img, r, txt, cor=b.WHITE, t=0.0):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([30, 25, 360, 115], 45, fill=b.WHITE, outline=b.NAVY, width=6)
    nn = r["nivel_nome"]
    d.text((195, 71), nn, font=nd.fit(d, nn, 50, 290), fill=NIVEL_COR[r["nivel"]][1], anchor="mm")
    d.rounded_rectangle([380, 25, 1480, 115], 45, fill=(20, 20, 50), outline=b.WHITE, width=5)
    s = 1 + 0.03 * math.sin(t * 5)
    d.text((930, 71), txt, font=nd.fit(d, txt, int(56 * s), 1040), fill=cor, anchor="mm")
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
    d.ellipse([cx - rr + 26, cy - rr + 26, cx + rr - 26, cy + rr - 26], fill=(18, 16, 40))
    n = math.ceil(frac * count)
    sc = 1 + (0.15 * abs(math.sin(t * math.pi)) if frac < 0.3 else 0)
    d.text((cx, cy + 4), str(n) if n > 0 else "!", font=b.font(b.F_BLACK, int(105 * sc)), fill=b.WHITE, anchor="mm")


def dica_em(r, count):
    return count * 0.5


def pergunta_frames(r, fala, count, gancho=None):
    d_total = fala + count
    for i in range(int(d_total * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / count
        img = fundo(r["nivel"], t)
        grade_entrando(img, r, t)
        td = t - fala - dica_em(r, count)
        if r.get("dica") and td > 0:
            apagar_metade(img, r, "esquerda" if r["dica"] == "direita" else "direita", min(1, td / 0.4))
            topo(img, r, "DICA: " + ("TÁ NA DIREITA!" if r["dica"] == "direita" else "TÁ NA ESQUERDA!"), b.YELLOW, t)
        elif gancho and t < max(fala, 3.0):
            topo(img, r, gancho, b.YELLOW, t)
        else:
            topo(img, r, "ACHE O DIFERENTE!", b.WHITE, t)
        timer(img, frac, count, t)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("assustado", 18)
        b.put_palito(img, pose, PAL[0], PAL[1], PAL[2], int(7 * math.sin(t * mexe)))
        yield img.convert("RGB")


def resposta_frames(r, d):
    cel, pos = celulas(r)
    cx, cy = pos[r["pos"][0]][r["pos"][1]]
    tam = int(cel * 0.8)
    for i in range(int(d * FPS)):
        tt = i / FPS
        img = fundo(r["nivel"], tt + 20)
        img.alpha_composite(grade_pronta(r))
        u = min(1.0, tt / 0.3)
        # escurece tudo menos o diferente (buraco redondo)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dd = ImageDraw.Draw(lay)
        dd.rounded_rectangle(GRADE, 40, fill=(20, 20, 40, int(165 * u)))
        rr = cel * (0.62 + 0.06 * math.sin(tt * 7))
        dd.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(0, 0, 0, 0))
        img.alpha_composite(lay)
        d = ImageDraw.Draw(img)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(60, 220, 100), width=max(6, int(cel * 0.09)))
        op.colar(img, emoji(r["dif"], tam), cx, cy, 1 + 0.25 * op.pula(tt / 0.4))
        topo(img, r, "ACHOU? +1 PONTO!", (90, 255, 140), tt)
        timer(img, 0.0, 1, tt)
        eg.mais_um(img, 1700, 470, tt, size=40)
        b.put_palito(img, "comemorando", PAL[0], PAL[1], PAL[2], -int(abs(24 * math.sin(tt * 7))))
        if tt < 0.15:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(120 * (1 - tt / 0.15)))))
        yield img.convert("RGB")


def nivel_frames(r, d):
    c1, c2 = NIVEL_COR[r["nivel"]]
    nn = r["nivel_nome"]
    for i in range(int(d * FPS)):
        t = i / FPS
        img = nd.burst(c1, c2, t * 10).convert("RGBA")
        dd = ImageDraw.Draw(img)
        s = max(0.1, min(1.0, eg.pula(t / 0.4)))
        b.text_outline(dd, (720, 280), "NÍVEL", b.font(b.F_BLACK, int(130 * s)), b.WHITE, w=12)
        b.text_outline(dd, (720, 480), nn, nd.fit(dd, nn, int(200 * s), 1250), b.YELLOW, w=16)
        txt = f"GRADE {r['cols']} x {r['rows']}  •  {int(r['count'])} SEGUNDOS"
        b.text_outline(dd, (720, 680), txt, nd.fit(dd, txt, 64, 1200), b.WHITE, w=7)
        b.selo(img, 720, 900, 1.0)
        b.put_palito(img, "maos_na_cintura", 600, 1620, 1060 + int((1 - s) * 500), int(5 * math.sin(t * 6)))
        yield img.convert("RGB")


def card(nome):
    im = Image.new("RGBA", (300, 300), b.WHITE)
    e = emoji(nome, 230)
    im.alpha_composite(e, ((300 - e.width) // 2, (300 - e.height) // 2))
    return im


def intro_frames(d):
    # emojis que não aparecem como "diferente" no começo
    fotos = [card(n) for n in ("1f440", "1f50d", "1f600", "1f603")] if os.path.exists(A("emoji/1f440.png")) else \
        [card(R[k]["base"]) for k in (20, 25, 30, 33)]
    return op.intro_rapida("ACHE O EMOJI", "DIFERENTE!", d, fotos=fotos, cor=3,
                           abertura=os.path.join(HERE, "abertura.jpg"))


dur = lambda p: b.duration(p) if os.path.exists(p) else 1.5


def duracao():
    t = dur(A("intro.mp3")) + 0.4
    for r in R:
        n = r["n"]
        if n > 1 and r["nivel"] != R[n - 2]["nivel"]:
            t += dur(A(f"nivel{r['nivel']}.mp3")) + 0.9 + 1.0
        t += 1.0 + dur(A(f"q{n}.mp3")) + 0.3 + r["count"] + dur(A(f"p{n}.mp3")) + 0.9
    t += dur(A("curtir.mp3")) + 0.3 + 1.6 + dur(A("espero.mp3")) + 0.6
    t += dur(A("ultima.mp3")) + 0.8
    return t + dur(A("outro.mp3")) + 1.8


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    fr = [list(intro_frames(2.5))[40]]
    for k in (0, 10, 22, 35, 39):
        r = R[k]
        fala = dur(A(f"q{r['n']}.mp3")) + 0.3
        if k in (10, 35):
            fr.append(list(nivel_frames(r, 1.0))[-1])
        pf = list(pergunta_frames(r, fala, r["count"], GANCHO if k == 0 else None))
        fr.append(pf[15 if k == 0 else int((fala + 1) * FPS)])
        if r.get("dica"):
            fr.append(pf[int((fala + dica_em(r, r["count"]) + 1.0) * FPS)])
        fr.append(list(resposta_frames(r, 1.5))[-1])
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
    # todos os pares (conferir que o diferente dá para achar e não é óbvio)
    fo = Image.new("RGB", (8 * 240, math.ceil(TOTAL / 8) * 150), "white")
    dd = ImageDraw.Draw(fo)
    for i, r in enumerate(R):
        x, y = (i % 8) * 240, (i // 8) * 150
        fo.paste(emoji(r["base"], 90), (x + 15, y + 10), emoji(r["base"], 90))
        fo.paste(emoji(r["dif"], 90), (x + 125, y + 10), emoji(r["dif"], 90))
        dd.text((x + 120, y + 128), f"{r['n']} {r['nivel_nome']}", font=b.font(b.F_BOLD, 20), fill="black", anchor="mm")
    fo.save(os.path.join(out, "pares.jpg"), quality=85)
    print(out, f"duração estimada {duracao():.0f}s")


def main():
    tmp = tempfile.mkdtemp(prefix="quiz_emoji_")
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
        if r.get("dica"):
            lado = "esquerda" if r["dica"] == "direita" else "direita"   # metade apagada
            tl.sound(sfx["pop"], at=t0 + fala + dica_em(r, count))
            tl.sound(A(f"dica_{lado}.mp3"), at=t0 + fala + dica_em(r, count) + 0.1)
        if r.get("final"):
            for k in range(int((fala + count) / 0.8)):
                tl.sound(sfx["coracao"], at=t0 + k * 0.8, vol=0.6)
        for f in pergunta_frames(r, fala, count, gancho):
            tl.frame(f)
        tl.sound(sfx["acerto"], at=tl.t, vol=0.8)
        tl.sound(A(f"p{n}.mp3"), at=tl.t + 0.3)
        for f in resposta_frames(r, dur(A(f"p{n}.mp3")) + 0.9):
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
