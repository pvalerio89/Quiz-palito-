"""Gera itens.json do vídeo 61 "ESCOLHA SEU PRESENTE DE NATAL" (jogo das ESCOLHAS, sem resposta certa).

6 fases de 6 rodadas (presente, ceia, roupa, bichinho, viagem de férias, superpoder) = 36 rodadas.
Em cada rodada aparecem 3 caixas de presente de cores diferentes; a pessoa escolhe uma na contagem e depois as
3 abrem, uma de cada vez: em uma tem o PRESENTÃO (estrela), em outra algo LEGAL e na outra um MICO.
O espectador conta quantos presentões pegou e comenta no fim. Só emojis (sem marcas, sem personagens com dono).
Uso: py -3 itens.py
"""
import json, os, random

HERE = os.path.dirname(os.path.abspath(__file__))

# cor: (nome na tela, como se fala "na caixa ...", RGB)
COR = {
    "rosa": ("ROSA", "rosa", (240, 90, 165)), "dourada": ("DOURADA", "dourada", (235, 180, 30)),
    "verde": ("VERDE", "verde", (40, 170, 80)), "vermelha": ("VERMELHA", "vermelha", (220, 35, 50)),
    "azul": ("AZUL", "azul", (40, 110, 225)), "prata": ("PRATEADA", "prateada", (175, 185, 200)),
    "roxa": ("ROXA", "roxa", (140, 70, 205)), "laranja": ("LARANJA", "laranja", (250, 135, 25)),
    "branca": ("BRANCA", "branca", (245, 245, 250)), "preta": ("PRETA", "preta", (45, 45, 60)),
    "turquesa": ("TURQUESA", "turquesa", (0, 185, 195)), "marrom": ("MARROM", "marrom", (140, 85, 45)),
}
TRIOS = [("rosa", "dourada", "verde"), ("vermelha", "azul", "prata"), ("roxa", "laranja", "branca"),
         ("preta", "dourada", "turquesa"), ("verde", "vermelha", "rosa"), ("azul", "marrom", "dourada"),
         ("prata", "roxa", "laranja"), ("turquesa", "rosa", "preta"), ("branca", "vermelha", "azul")]

# fase: título, emoji, fala de abertura da fase, rodadas [(presentão, legal, mico)], cada um (emoji, nome falado/tela)
FASES = [
    ("O PRESENTE", "\U0001F381", "Fase um: o presente! Qual caixa você abre?", [
        (("\U0001F3AE", "um videogame"), ("⚽", "uma bola"), ("\U0001F9E6", "uma meia")),
        (("\U0001F6B2", "uma bicicleta"), ("\U0001F9F8", "um ursinho"), ("\U0001F9FC", "um sabonete")),
        (("\U0001F4F1", "um celular novo"), ("\U0001F3A7", "um fone de ouvido"), ("\U0001F4E6", "uma caixa vazia")),
        (("\U0001F6F9", "um skate"), ("\U0001F3B2", "um jogo de tabuleiro"), ("\U0001F4D8", "um livro de tabuada")),
        (("\U0001F3CE️", "um carrinho de controle remoto"), ("\U0001F3B8", "um violão"), ("☂️", "um guarda-chuva")),
        (("\U0001F4BB", "um notebook"), ("⌚", "um relógio"), ("\U0001F9FB", "papel higiênico")),
    ]),
    ("A CEIA", "\U0001F357", "Fase dois: a ceia de Natal! O que vai pro seu prato?", [
        (("\U0001F357", "um frango assado"), ("\U0001F35A", "arroz branquinho"), ("\U0001F347", "uva-passa no arroz")),
        (("\U0001F355", "uma pizza"), ("\U0001F957", "salada"), ("\U0001F963", "sopa de chuchu")),
        (("\U0001F382", "bolo de chocolate"), ("\U0001F36E", "pudim"), ("\U0001F966", "brócolis")),
        (("\U0001F368", "sorvete"), ("\U0001F349", "melancia"), ("\U0001F336️", "pimenta")),
        (("\U0001F354", "um hambúrguer"), ("\U0001F96A", "um sanduíche"), ("\U0001F35E", "pão velho")),
        (("\U0001F36B", "uma barra de chocolate"), ("\U0001F36A", "biscoito"), ("\U0001F95A", "ovo cozido")),
    ]),
    ("A ROUPA", "\U0001F455", "Fase três: a roupa da noite de Natal!", [
        (("\U0001F385", "fantasia de Papai Noel"), ("\U0001F455", "camiseta nova"), ("\U0001F9E5", "um casaco que pinica")),
        (("\U0001F45F", "um tênis novo"), ("\U0001F9E2", "um boné"), ("\U0001F45E", "um sapato apertado")),
        (("\U0001F451", "uma coroa de rei"), ("\U0001F576️", "óculos escuros"), ("\U0001F452", "chapéu de vovó")),
        (("\U0001F9B8", "capa de super-herói"), ("\U0001F9E3", "um cachecol"), ("\U0001F462", "uma bota de chuva")),
        (("\U0001F996", "fantasia de dinossauro"), ("\U0001F457", "roupa de festa"), ("\U0001F921", "roupa de palhaço")),
        (("\U0001F94A", "luvas de boxe"), ("\U0001F392", "uma mochila"), ("\U0001F45C", "bolsa da vovó")),
    ]),
    ("O BICHINHO", "\U0001F436", "Fase quatro: o Papai Noel te deu um bichinho!", [
        (("\U0001F436", "um cachorrinho"), ("\U0001F41F", "um peixinho"), ("\U0001F99F", "um mosquito")),
        (("\U0001F431", "um gatinho"), ("\U0001F422", "uma tartaruga"), ("\U0001F41B", "uma lagarta")),
        (("\U0001F984", "um unicórnio"), ("\U0001F430", "um coelho"), ("\U0001F40C", "uma lesma")),
        (("\U0001F427", "um pinguim"), ("\U0001F99C", "um papagaio"), ("\U0001F577️", "uma aranha")),
        (("\U0001F409", "um dragão"), ("\U0001F439", "um hamster"), ("\U0001F400", "um rato")),
        (("\U0001F434", "um cavalo"), ("\U0001F986", "um pato"), ("\U0001F982", "um escorpião")),
    ]),
    ("AS FÉRIAS", "\U0001F3D6️", "Fase cinco: pra onde você vai nas férias?", [
        (("\U0001F3D6️", "praia"), ("⛺", "acampamento"), ("\U0001F9F9", "arrumar o quarto")),
        (("\U0001F680", "viagem ao espaço"), ("\U0001F3A2", "parque de diversões"), ("\U0001F3E6", "fila do banco")),
        (("\U0001F3DD️", "uma ilha só sua"), ("\U0001F404", "fazenda"), ("\U0001F9B7", "dentista")),
        (("\U0001F6A2", "um cruzeiro"), ("\U0001F3CA", "piscina"), ("\U0001F527", "consertar o carro")),
        (("⛄", "ver neve"), ("\U0001F981", "zoológico"), ("\U0001F4DD", "aula de reforço")),
        (("\U0001F3F0", "um castelo"), ("\U0001F3AC", "cinema"), ("\U0001F9FA", "lavar roupa")),
    ]),
    ("O SUPERPODER", "⚡", "Fase seis: o Papai Noel te deu um superpoder!", [
        (("\U0001F985", "voar"), ("\U0001F440", "ver no escuro"), ("\U0001F635", "soluço sem fim")),
        (("\U0001F47B", "ficar invisível"), ("\u26A1", "correr muito rápido"), ("\U0001F927", "espirrar purpurina")),
        (("\U0001F300", "teletransporte"), ("\U0001F4AA", "superforça"), ("\U0001F438", "virar sapo")),
        (("\U0001F43E", "falar com os bichos"), ("\U0001F420", "respirar debaixo d'água"), ("\U0001F9B6", "chulé poderoso")),
        (("⏰", "parar o tempo"), ("\U0001F9E0", "ler pensamentos"), ("\U0001F4A8", "arroto trovão")),
        (("\U0001F36C", "fazer chover doce"), ("\U0001F30B", "soltar fogo pela mão"), ("\U0001F3A4", "falar só cantando")),
    ]),
]
# entradas faladas (variar), sem contar a cor
ENTRADAS = ["Escolhe!", "Qual você abre?", "E agora?", "Pensa bem!", "Vai na intuição!", "Qual delas?",
            "Essa é difícil!", "Rápido, escolhe!", "Confia no coração!", "Hum... qual?", "Escolhe uma!", "E essa?"]
REACAO_MICO = ["Quem pegou, chorou!", "Que mico!", "Ai, que azar!", "Vixe!", "Ninguém merece!", "Coitado de quem pegou!",
               "Hahaha, que fria!", "Tá de brincadeira!", "Socorro!"]
REACAO_TOP = ["Presentão!", "Que sorte!", "Esse é o bom!", "Uhuul!", "Tirou a sorte grande!", "Olha que demais!"]


def main():
    rnd = random.Random(61)
    itens, n = [], 0
    for fi, (titulo, emo, fala_f, rodadas) in enumerate(FASES, 1):
        for ri, (top, legal, mico) in enumerate(rodadas):
            n += 1
            cores = TRIOS[(n - 1) % len(TRIOS)]
            caixas = [(top, "top"), (legal, "legal"), (mico, "mico")]
            rnd.shuffle(caixas)
            ult = n == 36
            nomes = [COR[c][1] for c in cores]
            fala_q = f"{nomes[0].capitalize()}, {nomes[1]} ou {nomes[2]}? {ENTRADAS[(n - 1) % len(ENTRADAS)]}"
            if ult:
                fala_q = f"A última escolha do Natal! {nomes[0].capitalize()}, {nomes[1]} ou {nomes[2]}?"
            falas_a = []
            for k, ((e, nome), tipo) in enumerate(caixas):
                pre = "E na" if k == 2 else "Na"
                f = f"{pre} {nomes[k]}... {nome}!"
                if tipo == "mico":
                    f += " " + REACAO_MICO[n % len(REACAO_MICO)]
                elif tipo == "top":
                    f += " " + REACAO_TOP[n % len(REACAO_TOP)]
                falas_a.append(f)
            itens.append({
                "n": n, "fase": fi, "fase_titulo": titulo, "fase_emoji": emo, "fase_fala": fala_f if ri == 0 else None,
                "cores": list(cores),
                "caixas": [{"emoji": e, "nome": nome, "tipo": tipo} for (e, nome), tipo in caixas],
                "fala_q": fala_q, "falas_a": falas_a, "count": 4.0 if n <= 2 else 5.0, "final": ult,
            })
    json.dump(itens, open(os.path.join(HERE, "itens.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(itens), "rodadas")


if __name__ == "__main__":
    main()
