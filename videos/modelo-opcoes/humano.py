"""Quiz Palito — ESTILO MAIS HUMANO dos vídeos longos (Patrick aprovou em 2026-11-13; amostra em
`videos/amostra-humano/`). Usa o layout de `opcoes.py` e acrescenta:

  - DICA no meio da contagem (faixa azul embaixo + fala curta);
  - AVISO na faixa vermelha do topo durante a fala ("TEM PEGADINHA!", "DERRUBA MUITA GENTE!");
  - SUSPENSE antes de revelar ("A resposta é...", rufar de tambor, tela escurecendo);
  - "VOCÊ SABIA?" (1 frase) em algumas respostas;
  - zoom de impacto na revelação;
  - PEDIDO DE INSCRIÇÃO + LIKE ANIMADO (Patrick, 2026-12-25): cartão do canal, a seta do mouse clica em
    INSCREVER-SE e no LIKE junto com a fala, explosão de joinhas e "VALEU!". Fala "...se inscreva no canal e
    deixe seu like!" + agradecimento curto (FRASES_CURTIR / FRASES_ESPERO). NUNCA "Vai lá, eu espero!" (Patrick
    achou estranho) nem "coraçãozinho"/"joinha";
  - tela "ÚLTIMA PERGUNTA, A MAIS DIFÍCIL!" com batida de coração antes da última;
  - FIM curto só com "INSCREVA-SE NO CANAL" (sem tela de nota/níveis).
O Palito NÃO fala (sem voz, sem balão): Patrick não gostou.

Uso (cada função agenda os sons no Timeline e devolve os quadros; consuma na hora com tl.frame):
    import opcoes as op, humano as hu
    sfx = hu.make_sfx(tmp)
    q = {"n": 4, "pergunta": "CAPITAL DOS EUA?", "foto": "washington.jpg",
         "opcoes": ["Nova York", "Washington", "Los Angeles"], "certa": 1,
         "aviso": "TEM PEGADINHA!",                         # opcional
         "dica": ("d4.mp3", "O NOME É DE UM PRESIDENTE", 2.5),  # opcional: voz, texto, segundos após a fala
         "suspense": "s4.mp3",                                # opcional: "A resposta é..."
         "sabia": "Washington foi planejada para ser a capital.",  # opcional
         "final": False}                                      # True só na última (batida de coração)
    for f in hu.pergunta(tl, sfx, q, TOTAL, ultimo, voz_q=A("q4.mp3"), voz_r=A("p4.mp3"), count=7):
        tl.frame(f); ultimo = f
    for f in hu.curtir(tl, sfx, A("curtir.mp3"), A("espero.mp3")): tl.frame(f); ultimo = f
    for f in hu.ultima(tl, sfx, A("ultima.mp3")): tl.frame(f); ultimo = f
    for f in hu.inscreva(tl, sfx, A("outro.mp3")): tl.frame(f)
"""
import math, os
from PIL import Image, ImageDraw

import opcoes as op
from opcoes import b, nd, eg, W, H, FPS

dur = b.duration

# Fala do pedido no meio do vídeo: SEMPRE "se inscreva no canal" + "deixe seu like", terminando no "like" (o mouse
# clica no LIKE logo depois da fala). Depois um agradecimento curto. Patrick (2026-12-25) tirou o "vai lá, eu
# espero" ("tá estranho"). NÃO falar "coraçãozinho" nem "joinha".
FRASES_CURTIR = [
    "Tá curtindo o quiz? Então se inscreva no canal e deixe seu like!",
    "Se você tá mandando bem, se inscreva no canal e deixe seu like!",
    "Uma ajudinha rápida pro Palito: se inscreva no canal e deixe seu like!",
    "Quer mais quizzes assim? Se inscreva no canal e deixe seu like!",
    "Antes da próxima, ajuda o canal: se inscreva e deixe seu like!",
]
FRASES_ESPERO = ["Valeu demais! Agora, bora pra próxima!", "Show! Agora vamos continuar!",
                 "Valeu! E a próxima é mais difícil...", "Obrigado! Bora pra próxima!"]


def frase_curtir(seed=None):
    """(pede, agradece) para o pedido de inscrição + like, variando entre vídeos."""
    import random
    r = random.Random(seed)
    return r.choice(FRASES_CURTIR), r.choice(FRASES_ESPERO)




# ---------- desenhos ----------

def faixa_baixo(img, rotulo, txt, t, cor=b.YELLOW):
    """Cartão embaixo (no lugar da barra): 'VOCÊ SABIA?' ou 'DICA'."""
    s = eg.pula(t / 0.3)
    if s <= 0.02:
        return
    lay = Image.new("RGBA", (1420, 210), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([10, 40, 1410, 200], 40, fill=cor, outline=b.NAVY, width=7)
    d.rounded_rectangle([40, 8, 420, 72], 30, fill=b.RED, outline=b.WHITE, width=5)
    d.text((230, 41), rotulo, font=b.font(b.F_BLACK, 40), fill=b.WHITE, anchor="mm")
    f = b.font(b.F_BLACK, 44)
    linhas = nd.wrap(d, txt, f, 1320)
    while len(linhas) > 2 and f.size > 24:
        f = b.font(b.F_BLACK, f.size - 3)
        linhas = nd.wrap(d, txt, f, 1320)
    y0 = 125 - (len(linhas) - 1) * f.size * 0.55
    for i, l in enumerate(linhas):
        d.text((710, y0 + i * f.size * 1.1), l, font=f, fill=b.NAVY, anchor="mm")
    op.colar(img, lay, 805, 960, s)


def pergunta_frames(q, total, fala, count, gancho=None):
    ops_ = [op.opcao_sprite(i, o) for i, o in enumerate(q["opcoes"])]
    d_total = fala + count
    dc = q.get("dica")
    faixa = gancho or q.get("aviso")
    for i in range(int(d_total * FPS)):
        t = i / FPS
        frac = 1.0 if t < fala else 1 - (t - fala) / count
        img = op.base(q, total, t)
        op.colar(img, op._cartao_agora(q, None), op.CARD_C[0], op.CARD_C[1] + 6 * math.sin(t * 2.2), op.pula(t / 0.4))
        for k, sp in enumerate(ops_):
            ent = op.pula((t - 0.3 - 0.15 * k) / 0.35)
            dx = 5 * math.sin(t * 40 + k) if frac < 0.3 else 0
            op.colar(img, sp, op.OPT_X + dx, op.OPT_Y[k] + 5 * math.sin(t * 3 + k * 1.3), ent)
        op.barra(img, frac, count)
        op.placar(img, q, total, t)
        pose, mexe = ("pensando", 5) if frac > 0.3 else ("assustado", 18)
        b.put_palito(img, pose, op.PAL_H, op.PAL_CX, op.PAL_BASE, int(7 * math.sin(t * mexe)))
        if dc and fala + dc[2] <= t:
            faixa_baixo(img, "DICA", dc[1], t - fala - dc[2], cor=(170, 230, 255))
        if faixa:
            eg.faixa_gancho(img, 850, 122, faixa, t, max(fala, 2.5), larg=1350 if gancho else 1100,
                            size=78)
        yield op.zoom(img, 1.0 + 0.03 * t / d_total).convert("RGB")


def suspense_frames(q, total, d):
    """'A resposta é...': alternativas acendendo uma a uma, tela fechando devagar."""
    for i in range(int(d * FPS)):
        t = i / FPS
        img = op.base(q, total, t)
        op.colar(img, op._cartao_agora(q, None), op.CARD_C[0], op.CARD_C[1])
        luz = int(t * 6) % 3
        for k, o in enumerate(q["opcoes"]):
            op.colar(img, op.opcao_sprite(k, o), op.OPT_X, op.OPT_Y[k], 1.06 if k == luz else 0.97)
        op.placar(img, q, total, t)
        b.put_palito(img, "assustado", op.PAL_H, op.PAL_CX, op.PAL_BASE, int(5 * math.sin(t * 25)))
        img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(110 * min(1, t / d)))))
        yield op.zoom(img, 1.03 + 0.07 * t / d).convert("RGB")


def resposta_frames(q, total, d):
    """Revela com zoom de impacto; 'VOCÊ SABIA?' se a pergunta tiver; senão '+1 SE ACERTOU!'."""
    clipe = bool(q.get("clipe"))
    for i in range(int(d * FPS)):
        tt = i / FPS
        img = op.base(q, total, tt)
        card = op._cartao_agora(q, None) if clipe else op.cartao_sprite(q, None)
        op.colar(img, card, op.CARD_C[0], op.CARD_C[1])
        for k, o in enumerate(q["opcoes"]):
            if k == q["certa"]:
                sc = 1.0 + 0.12 * math.sin(min(tt / 0.4, 1.0) * math.pi) + 0.04 * min(tt / 0.4, 1.0)
                op.colar(img, op.opcao_sprite(k, o, "sim"), op.OPT_X, op.OPT_Y[k], sc)
            else:
                op.colar(img, op.opcao_sprite(k, o, "nao"), op.OPT_X, op.OPT_Y[k], 0.94)
        op.placar(img, q, total, tt, respondida=True)
        if q.get("sabia") and tt > 1.2:
            faixa_baixo(img, eg.TXT["sabia"], q["sabia"], tt - 1.2)
        else:
            eg.mais_um(img, op.OPT_X, 840, tt, size=42)
        b.put_palito(img, "comemorando", op.PAL_H, op.PAL_CX, op.PAL_BASE, -int(abs(26 * math.sin(tt * 7))))
        if tt < 0.2:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(150 * (1 - tt / 0.2)))))
        z = 1.10 - 0.07 * min(1, tt / 0.5) if tt < 0.5 else 1.03 + 0.02 * tt / d   # "soco" de zoom
        yield op.zoom(img, z).convert("RGB")
    if "_clipe" in q:
        q.pop("_clipe").fechar()


def ultima_frames(d):
    """Tela vermelha 'ÚLTIMA PERGUNTA, A MAIS DIFÍCIL!' pulsando no ritmo do coração."""
    for i in range(int(d * FPS)):
        t = i / FPS
        bate = abs(math.sin(t * math.pi * 1.25)) ** 6
        img = nd.burst((200, 20, 30), (90, 0, 10), t * 10).convert("RGBA")
        dd = ImageDraw.Draw(img)
        s = max(0.1, min(1.0, t / 0.35)) * (1 + 0.06 * bate)
        b.text_outline(dd, (800, 330), eg.TXT["ultima"][0], b.font(b.F_BLACK, int(190 * s)), b.YELLOW, w=16)
        b.text_outline(dd, (800, 540), eg.TXT["ultima"][1], b.font(b.F_BLACK, int(200 * s)), b.WHITE, w=18)
        b.text_outline(dd, (800, 740), eg.TXT["ultima"][2], b.font(b.F_BLACK, 80), b.WHITE, w=8)
        b.selo(img, 800, 920, 1.0)
        b.put_palito(img, "assustado", 620, 1620, 1060 + int((1 - min(1, t / 0.4)) * 600), int(6 * math.sin(t * 30)))
        yield img.convert("RGB")


def _cursor_sprite(h=110):
    """Seta do mouse grande (branca com contorno escuro), ponta em (0, 0) do sprite + margem."""
    k = h / 100.0
    pts = [(0, 0), (0, 78), (19, 61), (32, 92), (46, 86), (33, 56), (58, 56)]
    m = 10
    im = Image.new("RGBA", (int(62 * k) + 2 * m, int(96 * k) + 2 * m), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(m + x * k, m + y * k) for x, y in pts], fill=b.WHITE, outline=b.NAVY, width=max(3, int(6 * k)))
    return im, m


_CURTIR = {}


def _curtir_base():
    """Fundo fixo do pedido (degradê azul-roxo + bolhas suaves), feito uma vez."""
    if "fundo" not in _CURTIR:
        import random
        g = Image.linear_gradient("L").resize((W, H))
        img = Image.composite(Image.new("RGB", (W, H), (22, 40, 120)), Image.new("RGB", (W, H), (88, 30, 140)), g)
        bol = Image.new("RGBA", (W // 4, H // 4), (0, 0, 0, 0))
        db = ImageDraw.Draw(bol)
        r = random.Random(7)
        for _ in range(14):
            x, y, rr = r.randint(0, W // 4), r.randint(0, H // 4), r.randint(15, 60)
            db.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, r.randint(14, 34)))
        from PIL import ImageFilter
        bol = bol.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
        img = img.convert("RGBA")
        img.alpha_composite(bol)
        _CURTIR["fundo"] = img
        _CURTIR["avatar"] = b.palito("comemorando", 150)
        _CURTIR["cursor"] = _cursor_sprite(120)
    return _CURTIR["fundo"]


def _mover(p0, p1, x):
    """Movimento suave (ease in-out) de p0 a p1, x de 0 a 1."""
    x = max(0.0, min(1.0, x))
    e = x * x * (3 - 2 * x)
    return p0[0] + (p1[0] - p0[0]) * e, p0[1] + (p1[1] - p0[1]) * e


def curtir_frames(d, t_clique, t_like=None):
    """Pedido ANIMADO de inscrição + like (Patrick, 2026-12-25: "faz um melhor... com animação!"): um cartão do
    canal sobe na tela, a seta do mouse entra, CLICA em INSCREVER-SE (vira INSCRITO, o sino balança), vai até o
    LIKE e clica (fica azul, explodem joinhas e estrelas), e carimba "VALEU!" com o Palito comemorando."""
    if t_like is None:
        t_like = t_clique + 1.1
    fundo = _curtir_base()
    cur, cm = _CURTIR["cursor"]
    T = eg.TXT["curtir"]
    # cartão do canal
    CX0, CY0, CX1, CY1 = 260, 360, 1360, 760
    sub_c = (1070, 470)                       # botão INSCREVER-SE
    like_c = (560, 650)                       # botão LIKE
    sino_c = (1295, 470)
    f_nome, f_sub = b.font(b.F_BLACK, 64), b.font(b.F_BOLD, 36)
    joia, estrela, sino = nd.emoji("\U0001F44D", 96), nd.emoji("\u2B50", 80), nd.emoji("\U0001F514", 78)
    for i in range(int(d * FPS)):
        t = i / FPS
        img = fundo.copy()
        dd = ImageDraw.Draw(img)
        # chacoalhada leve no clique do like
        sh = 0
        if 0 <= t - t_like < 0.25:
            sh = int(10 * math.sin((t - t_like) * 80) * (1 - (t - t_like) / 0.25))
        s = max(0.1, eg.pula(t / 0.4))
        b.text_outline(dd, (810, 130), T[0], b.font(b.F_BLACK, int(120 * s)), b.WHITE, w=12)
        b.text_outline(dd, (810, 250), T[1], b.font(b.F_BLACK, int(84 * s)), b.YELLOW, w=9)
        # cartão sobe com quique
        e = eg.pula((t - 0.1) / 0.5)
        oy = int((1 - min(1.0, e)) * 700) + sh
        if e > 0.01:
            dd.rounded_rectangle([CX0 + 10, CY0 + oy + 16, CX1 + 10, CY1 + oy + 16], 46, fill=(10, 14, 50))
            dd.rounded_rectangle([CX0, CY0 + oy, CX1, CY1 + oy], 46, fill=b.WHITE, outline=b.NAVY, width=6)
            # avatar redondo com o Palito
            ax, ay = 380, 470 + oy
            dd.ellipse([ax - 85, ay - 85, ax + 85, ay + 85], fill=b.YELLOW, outline=b.NAVY, width=6)
            av = _CURTIR["avatar"]
            img.alpha_composite(av, (int(ax - av.width / 2), int(ay - av.height / 2 + 6)))
            dd.text((500, 445 + oy), "Quiz Palito", font=f_nome, fill=b.NAVY, anchor="lm")
            dd.text((502, 505 + oy), "quizzes divertidos", font=f_sub, fill=(110, 110, 130), anchor="lm")
            # botão INSCREVER-SE -> INSCRITO
            inscrito = t >= t_clique
            k = 1.0
            if inscrito:
                k = 1 + 0.18 * math.sin(min(1, (t - t_clique) / 0.3) * math.pi)
            elif t > t_clique - 0.8:
                k = 1 + 0.04 * math.sin(t * 14)
            bw, bh = int(370 * k), int(96 * k)
            x, y = sub_c[0], sub_c[1] + oy
            dd.rounded_rectangle([x - bw // 2, y - bh // 2, x + bw // 2, y + bh // 2], bh // 2,
                                 fill=(215, 215, 222) if inscrito else b.RED)
            dd.text((x, y + 2), T[3] if inscrito else T[2], font=b.font(b.F_BLACK, int(40 * k)),
                    fill=b.NAVY if inscrito else b.WHITE, anchor="mm")
            # sino (balança depois de inscrever)
            ang = 0
            if inscrito and t - t_clique < 1.4:
                ang = 28 * math.sin((t - t_clique) * 22) * (1 - (t - t_clique) / 1.4)
            sn = sino.rotate(ang, resample=Image.BICUBIC, expand=True)
            img.alpha_composite(sn, (int(sino_c[0] - sn.width / 2), int(sino_c[1] + oy - sn.height / 2)))
            # linha + botão LIKE
            dd.line([CX0 + 40, 560 + oy, CX1 - 40, 560 + oy], fill=(225, 225, 232), width=4)
            curtiu = t >= t_like
            k2 = 1 + (0.22 * math.sin(min(1, (t - t_like) / 0.3) * math.pi) if curtiu else 0)
            lw, lh = int(380 * k2), int(110 * k2)
            x, y = like_c[0], like_c[1] + oy
            dd.rounded_rectangle([x - lw // 2, y - lh // 2, x + lw // 2, y + lh // 2], lh // 2,
                                 fill=(40, 110, 245) if curtiu else (235, 235, 242),
                                 outline=b.NAVY, width=4)
            if inscrito:
                e3 = eg.pula((t - t_clique - 0.15) / 0.4)
                if e3 > 0.05:
                    dd.text((1090, 650 + oy), "+1 INSCRITO!", font=b.font(b.F_BLACK, max(8, int(58 * e3))),
                            fill=(20, 160, 70), anchor="mm")
            jj = nd.emoji("\U0001F44D", int(64 * k2))
            img.alpha_composite(jj, (int(x - lw / 2 + 40), int(y - jj.height / 2)))
            dd.text((x + 40, y + 2), "LIKE!" if curtiu else "LIKE", font=b.font(b.F_BLACK, int(50 * k2)),
                    fill=b.WHITE if curtiu else b.NAVY, anchor="mm")
        # anel do clique
        for tc, c in ((t_clique, sub_c), (t_like, like_c)):
            u = t - tc
            if 0 <= u < 0.45:
                rr = int(40 + 220 * u)
                al = int(230 * (1 - u / 0.45))
                ov = Image.new("RGBA", (rr * 2 + 20, rr * 2 + 20), (0, 0, 0, 0))
                ImageDraw.Draw(ov).ellipse([10, 10, rr * 2 + 10, rr * 2 + 10], outline=(255, 230, 60, al), width=12)
                img.alpha_composite(ov, (int(c[0] - rr - 10), int(c[1] + oy - rr - 10)))
        # explosão de joinhas e estrelas no like
        u = t - t_like
        if 0 <= u < 1.3:
            for c in range(18):
                a = c / 18 * 2 * math.pi + 0.3
                dist = 60 + 600 * (1 - (1 - min(1, u / 0.9)) ** 3)
                px = like_c[0] + dist * math.cos(a)
                py = like_c[1] + oy + dist * math.sin(a) * 0.8 + 160 * u * u
                op.colar(img, joia if c % 2 else estrela, px, py, max(0.05, 1.1 - u / 1.3))
        # seta do mouse: entra, vai ao INSCREVER-SE, depois ao LIKE, depois sai
        if t < t_clique:
            pos = _mover((1750, 1150), (sub_c[0] + 20, sub_c[1] + 15), (t - max(0.4, t_clique - 1.3)) / 1.0)
        elif t < t_like:
            pos = _mover((sub_c[0] + 20, sub_c[1] + 15), (like_c[0] + 20, like_c[1] + 15),
                         (t - t_clique - 0.2) / max(0.3, t_like - t_clique - 0.35))
        else:
            pos = _mover((like_c[0] + 20, like_c[1] + 15), (900, 1250), (t - t_like - 0.5) / 0.8)
        aperto = any(0 <= t - tc < 0.15 for tc in (t_clique, t_like))
        cs = cur if not aperto else cur.resize((int(cur.width * 0.82), int(cur.height * 0.82)))
        img.alpha_composite(cs, (int(pos[0] - cm), int(pos[1] + (oy if t < t_like + 0.5 else 0) - cm)))
        # VALEU! carimbado + Palito comemorando
        u = t - t_like - 0.5
        if u >= 0:
            sc = 1 + 1.2 * max(0.0, 1 - u / 0.18)
            b.text_outline(dd, (810, 905), T[4], b.font(b.F_BLACK, int(150 * sc)), b.YELLOW, w=14)
            pulo = int(-60 * abs(math.sin(u * 7)) * max(0, 1 - u / 2.5))
            b.put_palito(img, "comemorando", 620, 1660, 1060 + pulo)
        else:
            b.put_palito(img, "apontando", 600, 1660, 1060, int(6 * math.sin(t * 6)))
        yield img.convert("RGB")


def inscreva_frames(d):
    """Fim curto: só 'se inscreva no canal'."""
    for i in range(int(d * FPS)):
        t = i / FPS
        img = op.fundo(3, t).copy()
        dd = ImageDraw.Draw(img)
        s = max(0.1, eg.pula(t / 0.4))
        b.text_outline(dd, (800, 260), eg.TXT["fim"][0], b.font(b.F_BLACK, int(150 * s)), b.YELLOW, w=14)
        bate = 1 + 0.05 * math.sin(t * 6)
        w2, h2 = int(900 * s * bate), int(170 * s * bate)
        dd.rounded_rectangle([800 - w2 // 2, 520 - h2 // 2, 800 + w2 // 2, 520 + h2 // 2], 60, fill=b.RED,
                             outline=b.WHITE, width=9)
        dd.text((800, 522), eg.TXT["fim"][1], font=b.font(b.F_BLACK, max(8, int(100 * s * bate))), fill=b.WHITE,
                anchor="mm", stroke_width=4, stroke_fill=b.NAVY)
        b.text_outline(dd, (800, 720), eg.TXT["fim"][2], b.font(b.F_BLACK, 80), b.WHITE, w=8)
        b.selo(img, 800, 880, 1.4)
        b.put_palito(img, "acenando", 600, 1640, 1060, int(6 * math.sin(t * 6)))
        yield img.convert("RGB")


# ---------- sons ----------

def make_sfx(tmp):
    sfx = op.make_sfx(tmp)
    novos = {
        "coracao": "aevalsrc='0.9*sin(2*PI*55*t)*exp(-18*t)+0.7*sin(2*PI*50*(t-0.22))*exp(-20*(t-0.22))*gte(t,0.22)'"
                   ":s=44100:d=0.6",
        "rufar": "aevalsrc='0.5*(t/1.8)*sin(2*PI*90*t)*(0.5+0.5*sin(2*PI*28*t))':s=44100:d=1.8",
    }
    for k, src in novos.items():
        sfx[k] = os.path.join(tmp, k + ".wav")
        b.run(["ffmpeg", "-y", "-f", "lavfi", "-i", src, sfx[k]])
    return sfx


# ---------- blocos prontos (agendam sons e devolvem quadros) ----------

def pergunta(tl, sfx, q, total, ultimo, voz_q, voz_r, count=7.0, gancho=None):
    """Transição + pergunta falada (com dica/aviso) + suspense opcional + resposta falada."""
    fala = dur(voz_q) + 0.3
    if op.TRANSICAO and "splash" in sfx:
        import motion
        motion.sons(tl, sfx, op.TRANSICAO)
    else:
        tl.sound(sfx["whoosh"], vol=0.7)
    for f in op.transicao_frames(ultimo, q, total):
        yield f
    t0 = tl.t
    tl.sound(voz_q, at=t0 + 0.1)
    op.sons_pergunta(tl, sfx, t0, fala=fala, count=count, entrada=False)
    if q.get("dica"):
        tl.sound(sfx["pop"], at=t0 + fala + q["dica"][2])
        tl.sound(q["dica"][0], at=t0 + fala + q["dica"][2] + 0.1)
    if q.get("final"):
        for k in range(int((fala + count) / 0.8)):
            tl.sound(sfx["coracao"], at=t0 + k * 0.8, vol=0.6)
    for f in pergunta_frames(q, total, fala, count, gancho):
        yield f
    if q.get("suspense"):
        ds = dur(q["suspense"]) + 0.9
        tl.sound(q["suspense"], at=tl.t + 0.05)
        tl.sound(sfx["rufar"], at=tl.t + 0.2, vol=0.8)
        for f in suspense_frames(q, total, ds):
            yield f
    tl.sound(sfx["acerto"], at=tl.t, vol=0.8)
    tl.sound(voz_r, at=tl.t + 0.3)
    dr = dur(voz_r) + 0.3
    if q.get("sabia"):
        dr = max(dr, 5.5)
    for f in resposta_frames(q, total, dr + 0.7):
        yield f


def curtir(tl, sfx, voz_pede, voz_espero, pausa=1.6):
    """Pedido animado: fala 'Se inscreva no canal e deixe seu like' (o mouse clica em INSCREVER-SE e no LIKE
    junto com a fala) e fecha com um agradecimento curto ('Valeu! Bora pra próxima!'). Frases em
    FRASES_CURTIR / FRASES_ESPERO (variar). Mesma duração de antes: c1 + pausa + fala final + 0,6 s."""
    c1 = dur(voz_pede) + 0.3
    t0 = tl.t
    t_sub = max(1.1, 0.45 * c1)
    t_like = max(t_sub + 1.0, c1 + 0.1)
    tl.sound(sfx["whoosh"])
    tl.sound(voz_pede, at=t0 + 0.2)
    tl.sound(sfx["tique"], at=t0 + t_sub, vol=0.9)
    tl.sound(sfx["pop"], at=t0 + t_sub + 0.02, vol=0.8)
    tl.sound(sfx["ding"], at=t0 + t_sub + 0.12, vol=0.5)
    tl.sound(sfx["tique"], at=t0 + t_like, vol=0.9)
    tl.sound(sfx["acerto"], at=t0 + t_like + 0.05, vol=0.6)
    tl.sound(voz_espero, at=t0 + c1 + pausa)
    for f in curtir_frames(c1 + pausa + dur(voz_espero) + 0.6, t_sub, t_like):
        yield f


def ultima(tl, sfx, voz):
    """Antes da última pergunta: 'Atenção... essa é a última pergunta! E é a mais difícil!'."""
    d = dur(voz) + 0.8
    tl.sound(sfx["whoosh"])
    tl.sound(voz, at=tl.t + 0.2)
    for k in range(int(d / 0.8) + 1):
        tl.sound(sfx["coracao"], at=tl.t + k * 0.8, vol=0.9)
    for f in ultima_frames(d):
        yield f


def inscreva(tl, sfx, voz):
    """Fim: 'Gostou? Então se inscreve no canal!' (variar a frase), sem tela de nota."""
    tl.sound(sfx["whoosh"])
    tl.sound(voz, at=tl.t + 0.3)
    for f in inscreva_frames(dur(voz) + 1.8):
        yield f
