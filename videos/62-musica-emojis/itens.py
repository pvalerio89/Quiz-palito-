"""Gera itens.json do vídeo 62 "ADIVINHE A MÚSICA DO TIKTOK PELOS EMOJIS" (estilo PALCO, sem alternativas).

36 músicas em 4 níveis de 9 (fácil, médio, difícil, impossível): só os EMOJIS do nome da música na tela, contagem com
o tempo e, no meio, a DICA com o nome do artista. Na resposta aparece o NOME da música e do artista ESCRITOS.
NUNCA tocar o áudio da música nem mostrar letra (Content ID/direitos): o fundo é a música de sempre (Kevin MacLeod).
Músicas: ranking TikTok Brasil 2026 (retrospectiva do TikTok, dez/2026), mais tocadas do Brasil 2025 e hits
virais que todo mundo conhece (os fáceis do começo).
Uso: py -3 itens.py
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
NIVEIS = {1: "FÁCIL", 2: "MÉDIO", 3: "DIFÍCIL", 4: "IMPOSSÍVEL"}

# (emojis, título, artista, artista falado, fala da pergunta (entrada), reação da resposta)
P = [
    # ---------- FÁCIL ----------
    ("\U0001F315", "LUA CHEIA", "Marina Sena", "Marina Sena", "Pra começar, só um emoji! Que música é essa?", "Começou bem?"),
    ("\U0001F988\U0001F988\U0001F988", "TUBARÕES", "Diego & Victor Hugo", "Diego e Victor Hugo", "Olha quantos bichos! Qual é a música?", "Essa tocou o ano inteiro!"),
    ("\U0001F3A8\U0001F308", "AQUARELA", "Toquinho", "Toquinho", "Essa até as crianças sabem!", "Aquarela! Clássico da infância!"),
    ("\U0001F494", "CORAÇÃO PARTIDO", "Grupo Menos É Mais", "Grupo Menos É Mais", "Essa é sofrência pura!", "Quem nunca cantou essa no churrasco?"),
    ("\U0001F490", "FLOWERS", "Miley Cyrus", "Miley Cyrus", "Agora uma gringa! Que música é?", "Em português, flores!"),
    ("☕", "ESPRESSO", "Sabrina Carpenter", "Sabrina Carpenter", "Mais uma gringa, bem curtinha!", "Um cafezinho bem famoso!"),
    ("\U0001F422\U0001F422\U0001F3B6", "DESPACITO", "Luis Fonsi & Daddy Yankee", "Luis Fonsi e Daddy Yankee", "Devagarinho... qual é?", "Despacito quer dizer devagarinho!"),
    ("\U0001F353\U0001F335☀️", "MORANGO DO NORDESTE", "Lairton e Seus Teclados", "Lairton e Seus Teclados", "Essa é um clássico que voltou no TikTok!", "Todo mundo dançou essa!"),
    ("⚽\U0001F30D\U0001F3C6", "WAKA WAKA", "Shakira", "Shakira", "Essa é de Copa do Mundo!", "Hino de Copa, e o TikTok ama!"),
    # ---------- MÉDIO ----------
    ("\U0001F37F\U0001F4A5", "PIPOCO", "Ana Castela, Melody & DJ Chris no Beat", "Ana Castela, Melody e DJ Chris no Beat", "Agora o nível médio! Que música é essa?", "A boiadeira estourou com essa!"),
    ("\U0001F402\U0001F920\U0001F467", "BOIADEIRA", "Ana Castela", "Ana Castela", "Bora pro campo! Qual música?", "Ana Castela de novo!"),
    ("\U0001F30A\U0001F3CD️\U0001F4A6", "JETSKI", "Pedro Sampaio, MC Meno K & Melody", "Pedro Sampaio, MC Meno K e Melody", "Essa bombou no TikTok esse ano!", "Uma das mais usadas do TikTok em 2026!"),
    ("\U0001F483\U0001F412", "DANCE MONKEY", "Tones and I", "Tones and I", "Uma gringa que todo mundo dançou!", "O macaco dançante!"),
    ("\U0001F608\U0001F466", "BAD GUY", "Billie Eilish", "Billie Eilish", "Cuidado, que essa tem pegadinha! Em inglês!", "Bad guy, o cara mau!"),
    ("\U0001F6F5\U0001F490", "ENTREGADOR DE FLOR", "Diego & Victor Hugo", "Diego e Victor Hugo", "Olha a moto com flores!", "Diego e Victor Hugo de novo!"),
    ("\U0001F469\U0001F318\U0001F315", "MULHER DE FASES", "Raimundos", "Raimundos", "Essa é das antigas! Repara na Lua!", "Mulher de fases, que nem a Lua!"),
    ("\U0001F426\U0001F90D\U0001F335", "ASA BRANCA", "Luiz Gonzaga", "Luiz Gonzaga", "Um passarinho e o sertão!", "Asa Branca, do Rei do Baião!"),
    ("\U0001F684\U0001F4A8", "TREM-BALA", "Ana Vilela", "Ana Vilela", "Essa emociona! Qual é?", "Trem-bala! Essa faz chorar!"),
    # ---------- DIFÍCIL ----------
    ("\U0001F920\U0001F58B️\U0001F4AA", "PEÃO TODO TATUADO", "Jeninho & Mariana Fagundes", "Jeninho e Mariana Fagundes", "Agora é difícil! A número um do TikTok em 2026!", "Foi a música mais usada do TikTok no Brasil!"),
    ("\U0001F33A➕\U0001F9B5", "CRAVO E CANELA", "Anitta & Vitin", "Anitta e Vitin", "Essa tem pegadinha: olha a perna!", "Canela de perna, hahaha!"),
    ("\U0001F440\U0001F300\U0001F92F", "ILUSÃO DE ÓTICA", "Matheus & Kauan e Ana Castela", "Matheus e Kauan com Ana Castela", "Seus olhos vão te enganar!", "Ilusão de ótica! Acertou?"),
    ("\U0001F648\U0001F947", "ESCONDENDO O OURO", "Zé Neto & Cristiano", "Zé Neto e Cristiano", "Alguém tá escondendo alguma coisa!", "Escondendo o ouro!"),
    ("\U0001F4C4\U0001F4C4\U0001F6AB", "CÓPIA PROIBIDA", "Léo Foguete", "Léo Foguete", "Essa derruba muita gente!", "Cópia proibida! Léo Foguete!"),
    ("⭐\U0001F4F8\U0001F485", "FAMOSINHA", "DJ Caio Vieira, MC Meno K & MC Rodrigo do CN", "DJ Caio Vieira, MC Meno K e MC Rodrigo do CN", "Estrela, foto e unha feita... quem é?", "Famosinha! Bombou no funk!"),
    ("\U0001F480\U0001F60A", "DIE WITH A SMILE", "Lady Gaga & Bruno Mars", "Lady Gaga e Bruno Mars", "Uma gringa bem difícil!", "Die with a smile! Lady Gaga e Bruno Mars!"),
    ("\U0001F467\U0001F3D6\uFE0F\U0001F3B6", "GAROTA DE IPANEMA", "Tom Jobim & Vinicius de Moraes", "Tom Jobim e Vinicius de Moraes", "Uma das músicas brasileiras mais famosas do mundo!", "Garota de Ipanema! Bossa nova!"),
    ("\U0001F40D\U0001F9EA", "VENENO", "Murilo Huff, Zé Neto & Cristiano", "Murilo Huff, Zé Neto e Cristiano", "Cobra e frasquinho... pensa!", "Veneno! Sertanejo raiz!"),
    # ---------- IMPOSSÍVEL ----------
    ("\U0001F449\U0001F451❤️", "TU MANDAS NO MEU CORAÇÃO", "Os Travessos", "Os Travessos", "Agora é o impossível! Essa voltou no TikTok!", "Pagode dos anos noventa que viralizou de novo!"),
    ("\U0001F51A\U0001F622", "ÚLTIMA SAUDADE", "Henrique & Juliano", "Henrique e Juliano", "Fim e choro... qual é?", "Última saudade! Henrique e Juliano!"),
    ("\U0001F17F️\U0001F608", "P DO PECADO", "Grupo Menos É Mais & Simone Mendes", "Grupo Menos É Mais e Simone Mendes", "Uma letra e um diabinho!", "P do Pecado! A mais tocada do Brasil em 2025!"),
    ("\U0001F525\U0001F9EF\U0001F9EF\U0001F9EF", "APAGA APAGA APAGA", "Danilo & Davi", "Danilo e Davi", "Fogo e três extintores!", "Apaga, apaga, apaga!"),
    ("\U0001F621➡️\U0001F60D", "HATE THAT I MADE YOU LOVE ME", "Ariana Grande", "Ariana Grande", "Essa é gringa e bem difícil!", "Do ódio ao amor! Ariana Grande!"),
    ("\U0001F3A4\U0001F4AA\U0001F451", "SHOW DAS PODEROSAS", "Anitta", "Anitta", "Microfone, força e coroa!", "Show das Poderosas! Clássico da Anitta!"),
    ("\U0001F468➕\U0001F466", "PAIS E FILHOS", "Legião Urbana", "Legião Urbana", "Essa é das antigas, pergunta pro seu pai!", "Pais e Filhos! Legião Urbana!"),
    ("\U0001F631\U0001F64B\U0001F450", "AI SE EU TE PEGO", "Michel Teló", "Michel Teló", "Essa estourou até fora do Brasil!", "O mundo inteiro dançou essa!"),
    ("\U0001F469\U0001F3FD\u2600\uFE0F\U0001F90E", "MORENA", "Luan Santana", "Luan Santana", "Última! Essa estava no topo do TikTok!", "Morena! Luan Santana!"),
]


def de(art):
    """'de Anitta', 'do Grupo Menos É Mais', 'dos Travessos', 'da Legião Urbana'."""
    if art.startswith("Grupo"):
        return "do " + art
    if art.startswith("Os "):
        return "dos " + art[3:]
    if art == "Raimundos":
        return "dos Raimundos"
    if art.startswith("Legião"):
        return "da " + art
    return "de " + art


def main():
    itens = []
    for i, (emo, tit, art, art_f, fala_q, reac) in enumerate(P, 1):
        nivel = (i - 1) // 9 + 1
        r = {"n": i, "nivel": nivel, "nivel_nome": NIVEIS[nivel], "emojis": emo, "titulo": tit, "artista": art,
             "fala_q": fala_q, "fala_d": f"Dica: é {de(art_f)}!",
             "fala_r": f"É {tit.capitalize() if tit.isupper() else tit}, {de(art_f)}! {reac}",
             "count": 6.0 if i <= 3 else 8.5}
        if i == len(P):
            r["final"] = True
        itens.append(r)
    json.dump(itens, open(os.path.join(HERE, "itens.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(itens), "músicas")


if __name__ == "__main__":
    main()
