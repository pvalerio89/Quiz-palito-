"""Short "Escolha seu presente de Natal" (natal-1), do vídeo 61 (videos/61-escolha-presente-natal).

Sem abertura (NOVO RITMO, 2026-11-17): a 1ª imagem já é a rodada, com a chamada na faixa vermelha.
4 rodadas do próprio longo (uma do presente, da ceia, do bichinho e a última), mesmas caixas e itens:
3 caixas coloridas, contagem curta para escolher e as 3 abrem (PRESENTÃO / LEGAL / MICO). Neve caindo,
fundo vermelho -> verde -> roxo -> laranja. Transição SPLASH. 30 a 50 s, fala final curta.
Descrição com o link do longo (LINK_DO_VIDEO_LONGO).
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
LONGO = os.path.join(QP, "videos", "61-escolha-presente-natal")
sys.path.insert(0, LONGO)
import build_natal as bd          # sprites das caixas, etiquetas e itens do longo
from build_natal import op, nd, eg

A = lambda n: os.path.join(HERE, "assets", n)
SAIDA = os.path.join(HERE, "short-natal-1.mp4")
CHAMADA = "QUAL CAIXA VOCÊ ABRE?"   # frase própria do jogo das escolhas (diferente dos últimos Shorts)
MUSICA = os.path.join(QP, "musicas", "Sneaky Snitch.mp3")
COUNT = 3.0
RODADAS = [1, 8, 23, 36]           # números das rodadas do longo
R = {r["n"]: r for r in json.load(open(os.path.join(LONGO, "itens.json"), encoding="utf-8"))}
PERG = [R[n] for n in RODADAS]
FALAS = {
    "q1": "Escolha seu presente de Natal! Rosa, dourada ou verde?",
    "final": "As trinta e seis escolhas tão no canal!",   # fala final curta (retenção) + chama para o longo
}
BOX_X = (200, 540, 880)
BOX_Y = 820
SC = 0.86
_cache = {}


def textos():
    t = {}
    for k, r in enumerate(PERG, 1):
        t[f"q{k}"] = r["fala_q"]
        for j, f in enumerate(r["falas_a"], 1):
            t[f"a{k}_{j}"] = f
    t.update(FALAS)
    return t


def vozes():
    import edge_tts
    if os.path.exists("/root/.ccr/ca-bundle.crt"):  # só na nuvem do Claude (proxy)
        import ssl, edge_tts.communicate as _c
        _c._SSL_CTX = _c.SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
    os.makedirs(os.path.join(HERE, "assets"), exist_ok=True)
    for k, txt in textos().items():
        if not os.path.exists(A(f"{k}.mp3")):
            asyncio.run(edge_tts.Communicate(txt, "pt-BR-AntonioNeural", rate="+20%", pitch="+2Hz").save(A(f"{k}.mp3")))
            print("voz", k, "-", txt, flush=True)


def fundo(r, t):
    k = ("grad", r["fase"])
    if k not in _cache:
        _cache[k] = s.gradient(*bd.FASE_COR[r["fase"]]).convert("RGBA")
    img = _cache[k].copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for x0, y0, rr, v, fx in bd.NEVE:
        y = (y0 * 1.8 + t * v) % (H + 20) - 10
        x = (x0 * 0.56 + 18 * math.sin(t * 0.9 + fx)) % W
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, 150))
    img.alpha_composite(lay)
    return img


def topo(img, k, r):
    d = ImageDraw.Draw(img)
    s.pilula(d, 540, 215, "ESCOLHA SEU PRESENTE!", b.RED, size=56, pad=40, h=96)
    d.rounded_rectangle([330, 280, 750, 350], 35, fill=(20, 30, 70), outline=b.WHITE, width=5)
    d.text((540, 316), f"RODADA {k}/{len(PERG)}", font=b.font(b.F_BLACK, 44), fill=b.WHITE, anchor="mm")


def barra(img, frac):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = 110, 1130, 970, 1180
    d.rounded_rectangle([x0 - 7, y0 - 7, x1 + 7, y1 + 7], 32, fill=b.WHITE)
    d.rounded_rectangle([x0, y0, x1, y1], 25, fill=(60, 70, 110))
    if frac > 0.002:
        d.rounded_rectangle([x0, y0, max(x0 + (x1 - x0) * frac, x0 + 50), y1], 25,
                            fill=(40, 190, 90) if frac > 0.3 else b.RED)
    n = math.ceil(frac * COUNT)
    if n > 0:
        d.text(((x0 + x1) // 2, (y0 + y1) // 2), f"ESCOLHA!  {n}", font=b.font(b.F_BLACK, 42), fill=b.WHITE,
               anchor="mm", stroke_width=4, stroke_fill=b.NAVY)


def placar(img):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([110, 1125, 970, 1190], 33, fill=(20, 30, 70), outline=b.WHITE, width=5)
    bd.estrela(d, 160, 1157, 22, bd.DOURADO)
    bd.estrela(d, 920, 1157, 22, bd.DOURADO)
    d.text((540, 1158), "CONTA SEUS PRESENTÕES!", font=b.font(b.F_BLACK, 44), fill=b.WHITE, anchor="mm")


def caixa(img, k, c, t, sc=1.0, treme=0.0):
    x = BOX_X[k] + treme * math.sin(t * 38 + k * 2)
    y = BOX_Y + 6 * math.sin(t * 2.4 + k * 1.7)
    op.colar(img, bd.corpo_sprite(c), x, y, sc * SC)
    op.colar(img, bd.tampa_sprite(c), x, y - (bd.BH / 2 + 55) * sc * SC, sc * SC)
    op.colar(img, bd.rotulo_sprite(c), BOX_X[k], 1015, sc * 0.82)


def pergunta_frames(k, r, fala):
    total = fala + COUNT
    for n in range(int(total * FPS)):
        t = n / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / COUNT
        img = fundo(r, t)
        topo(img, k, r)
        te = t + (1.0 if k == 1 else 0.0)   # 1ª rodada já inteira no 1º quadro (sem abertura)
        for j, c in enumerate(r["cores"]):
            caixa(img, j, c, t, op.pula((te - 0.15 - 0.12 * j) / 0.35), 6 if frac < 0.3 else 0)
        barra(img, frac)
        pose = "pensando" if frac > 0.3 else "assustado"
        b.put_palito(img, pose, 340, 300, 1560, int(6 * math.sin(t * (5 if pose == "pensando" else 16))))
        if k == 1:  # chamada por cima da 1ª rodada enquanto o gancho é falado
            eg.faixa_gancho(img, 540, 470, CHAMADA + "\nVALENDO!", t, max(2.5, fala), larg=900, size=66)
        yield s_zoom(img, 1.0 + 0.02 * t / total).convert("RGB")


def s_zoom(img, z):
    if abs(z - 1) < 1e-3:
        return img
    w, h = img.size
    cw, ch = w / z, h / z
    x0, y0 = (w - cw) / 2, (h - ch) / 2
    return img.resize((w, h), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))


def tempos(k):
    falas = [s.duracao(A(f"a{k}_{j}.mp3")) for j in (1, 2, 3)]
    ini, t = [], 0.15
    for f in falas:
        ini.append(t)
        t += f + 0.15
    return ini, t + 0.4


def resposta_frames(k, r, inicios, d_total):
    for n in range(int(d_total * FPS)):
        t = n / FPS
        img = fundo(r, t + 5)
        topo(img, k, r)
        ultimo = None
        for j, c in enumerate(r["cores"]):
            cx = r["caixas"][j]
            tk = t - inicios[j]
            if tk < 0:
                caixa(img, j, c, t, 1.0, 3)
                continue
            ultimo = cx["tipo"]
            op.colar(img, bd.corpo_sprite(c), BOX_X[j], BOX_Y, SC)
            op.colar(img, bd.rotulo_sprite(c), BOX_X[j], 1015, 0.82)
            if tk < 0.5:
                u = tk / 0.5
                op.colar(img, bd.tampa_sprite(c), BOX_X[j], BOX_Y - 155 - 500 * u + 300 * u * u, SC * (1 - 0.4 * u))
            sc = op.pula((tk - 0.08) / 0.35)
            y = BOX_Y - 150 - 140 * min(1, tk / 0.3)
            if cx["tipo"] == "top" and sc > 0.05:
                op.colar(img, bd.brilho_sprite(), BOX_X[j], y, 0.8 * sc)
            op.colar(img, nd.emoji(cx["emoji"], 190), BOX_X[j], y, sc)
            op.colar(img, bd.tag_sprite(cx["tipo"]), BOX_X[j], 420, 0.74 * op.pula((tk - 0.2) / 0.3))
            op.colar(img, bd.nome_sprite(cx["nome"]), BOX_X[j], BOX_Y + 30, 0.78 * op.pula((tk - 0.15) / 0.3))
        placar(img)
        pose = {"top": "comemorando", "mico": "assustado", "legal": "apontando", None: "pensando"}[ultimo]
        b.put_palito(img, pose, 340, 300, 1560, -int(abs(12 * math.sin(t * 7))) if pose == "comemorando" else 0)
        yield img.convert("RGB")


def final_base():
    img = s.fundo((200, 30, 45), (110, 10, 25), seed=3).convert("RGBA")
    d = ImageDraw.Draw(img)
    s.texto(d, (540, 330), "QUANTOS", 120, b.WHITE)
    s.texto(d, (540, 460), "PRESENTÕES?", 120, b.YELLOW)
    d.rounded_rectangle([300, 545, 780, 655], 50, fill=b.WHITE, outline=b.NAVY, width=7)
    d.text((540, 600), f"__ / {len(PERG)}", font=b.font(b.F_BLACK, 80), fill=b.NAVY, anchor="mm")
    d.rounded_rectangle([110, 690, 970, 830], 50, fill=b.RED, outline=b.WHITE, width=8)
    s.texto(d, (540, 760), "COMENTA SEU NÚMERO!", 66, b.WHITE, max_w=820)
    s.texto(d, (540, 900), "AS 36 ESCOLHAS NO CANAL:", 58, b.WHITE, max_w=900)
    b.selo(img, 540, 1000, 1.3)
    b.put_palito(img, "apontando", 380, 540, 1520)
    return img


def final_frames(dur):
    bs = final_base()
    for n in range(int(dur * FPS)):
        yield s_zoom(bs, 1.0 + 0.05 * n / FPS / dur).convert("RGB")


def previa():
    out = os.path.join(HERE, "previa")
    os.makedirs(out, exist_ok=True)
    fr = list(pergunta_frames(1, PERG[0], 3.0))
    ini, dt = tempos(1)
    rv = list(resposta_frames(1, PERG[0], ini, dt))
    ini4, dt4 = tempos(4)
    ims = [fr[0], fr[40], fr[-5], rv[int((ini[1] + 0.5) * FPS)], rv[-1],
           list(resposta_frames(4, PERG[3], ini4, dt4))[-1], list(final_frames(1.0))[10]]
    sheet = Image.new("RGB", (len(ims) * 370, 640), (25, 25, 25))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((360, 640)), (i * 370, 0))
    sheet.save(os.path.join(out, "prancha.jpg"), quality=85)
    print(out)


def main():
    vozes()
    tmp = tempfile.mkdtemp(prefix="short_natal1_")
    sfx = b.make_sfx(tmp)
    sfx.update({k: v for k, v in op.make_sfx(tmp).items() if k not in sfx})
    sfx["mico"] = bd.mico_som(tmp)
    video = os.path.join(tmp, "video.mp4")
    tl = s.Timeline(video)
    ultimo = None
    for k, r in enumerate(PERG, 1):
        q = A(f"q{k}.mp3")
        fala = s.duracao(q) + 0.2
        if ultimo is None:
            tl.sound(sfx["whoosh"], vol=0.6)
        else:   # transição SPLASH entre as rodadas (motion graphics, 2026-11-21)
            s.transicao(tl, sfx, ultimo, next(pergunta_frames(k, r, fala)), n=k, total=len(PERG))
        tl.sound(q, at=tl.t + 0.1, voz=True)
        for n in range(int(COUNT)):
            tl.sound(sfx["tick"], at=tl.t + fala + n, vol=0.8)
        for f in pergunta_frames(k, r, fala):
            tl.frame(f)
        ini, dt = tempos(k)
        t0 = tl.t
        for j, i0 in enumerate(ini):
            tipo = r["caixas"][j]["tipo"]
            tl.sound(sfx["pop"], at=t0 + i0)
            tl.sound({"top": sfx["acerto"], "mico": sfx["mico"], "legal": sfx["ding"]}[tipo], at=t0 + i0 + 0.15, vol=0.6)
            tl.sound(A(f"a{k}_{j + 1}.mp3"), at=t0 + i0 + 0.1, voz=True)
        for f in resposta_frames(k, r, ini, dt):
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
