"""Arruma a página do canal: playlists por tema (com todos os vídeos) e descrição/palavras-chave do canal.

Uso (no GitHub Actions, com os Secrets do YouTube):
  python automacao/arrumar_canal.py          # só mostra o que faria
  python automacao/arrumar_canal.py aplicar  # cria/atualiza as playlists e a descrição
Pode rodar quantas vezes quiser: não duplica playlist nem vídeo (rodar de novo põe os vídeos novos nas playlists).
"""
import os, sys, time, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comentarios_youtube import token, chamar  # noqa: E402

# (título da playlist, descrição, palavras do título do vídeo, só longos?)
PLAYLISTS = [
    ("Quiz do Brasil 🇧🇷 Estados, Capitais e Curiosidades",
     "Quizzes sobre o Brasil: estados pelo mapa, bandeiras dos estados, capitais e perguntas que todo brasileiro deveria acertar.",
     ["BRASIL", "ESTADO"], True),
    ("Quiz de Geografia 🌍 Países, Bandeiras e Capitais",
     "Adivinhe países pela bandeira, pelo mapa, pelo monumento e pela comida. Do fácil ao impossível!",
     ["PAIS", "PAISES", "BANDEIRA", "CAPITAIS", "VOGAIS", "MONUMENTO"], True),
    ("Quiz de Futebol ⚽ Craques, Times e Desafios",
     "Escudos, jogadores, seleções e times de A a Z. Você manja de futebol?",
     ["FUTEBOL", "TIMES", "JOGADOR", "CRAQUE", "SELECAO", "CLUBE", "CARREIRA", "QUEM JOGOU"], True),
    ("Revisão Escolar ✏️ Provas do 3º ao 9º Ano: Português, Matemática, Ciências e Mais",
     "Quizzes de revisão do ensino fundamental (3º ao 9º ano): português, matemática, ciências, história, geografia e inglês. "
     "Ótimo para estudar para a prova brincando.",
     ["3º ANO", "3O ANO", "3RD GRADE", "5º ANO", "6º AO 9º", "5º AO 9º"], True),
    ("Animais e Fotos Reais 🦁 Adivinhe pela Foto",
     "Adivinhe animais, frutas e legumes por fotos reais e pelo zoom.",
     ["ANIMAL", "ANIMAIS", "FRUTA"], True),
    ("Desafios e Brincadeiras 🤐 Não Diga o Mesmo, Eu Já ou Eu Nunca e Mais",
     "Jogos para fazer em família: Não diga o mesmo que o Palito, Eu já ou eu nunca, Qual você prefere, pais contra filhos.",
     ["NAO DIGA", "EU JA", "PREFERE", "PAIS CONTRA", "AMARELO", "EMOJIS", "LOGO", "CONHECIMENTOS GERAIS"], True),
    ("Desafio do Palito 🔥 Mova 1 Palito e Conserte a Conta",
     "Enigmas de palitos de fósforo: mova ou tire só 1 palito e conserte a conta. A resposta fica nos comentários!",
     ["PALITO E", "1 PALITO", "UM PALITO", "MOVA 1", "TIRE SO"], False),
    ("Quiz de Inglês e Espanhol 🇺🇸🇪🇸",
     "Teste seu inglês e seu espanhol com perguntas do fácil ao difícil.",
     ["INGLES", "ESPANHOL", "ENGLISH", "PORTUGAL"], True),
]

DESCRICAO = """Bem-vindo ao Quiz Palito! 🧠✏️ O canal de quiz em português com o Palito.

Perguntas e respostas do fácil ao impossível para jogar sozinho, com a família ou na TV da sala:
🇧🇷 Quiz do Brasil: estados, capitais e curiosidades
🌍 Quiz de geografia: adivinhe o país pela bandeira, pelo mapa e pelo monumento
⚽ Quiz de futebol: escudos, craques e seleções
🦁 Adivinhe o animal e a fruta pela foto
✏️ Revisão para a prova: quizzes do 3º ano de português, matemática, ciências e história
🔥 Desafio do Palito: mova 1 palito e conserte a conta

Conte nos comentários quantas você acertou e qual quiz você quer ver depois!
🔔 Inscreva-se e ative o sininho para não perder nenhum desafio."""

PALAVRAS = ('quiz "quiz em português" "perguntas e respostas" "quiz de geografia" "quiz de bandeiras" '
            '"quiz do brasil" "quiz de futebol" "adivinhe o país" "revisão escolar" "prova do 3º ano" '
            '"desafio de palitos" "quiz palito"')


def norm(s):
    s = unicodedata.normalize("NFD", s.upper())
    return "".join(c for c in s if unicodedata.category(c) != "Mn" or c == "º")


FORA = ["PAIS CONTRA"]  # "Pais contra filhos" não é de geografia


def chave(titulo):  # as 3 primeiras palavras identificam a playlist (o título pode mudar depois)
    return " ".join(norm(titulo).split()[:3])


def todas(tk, caminho, params):
    itens, params = [], dict(params, maxResults=50)
    while True:
        r = chamar("GET", caminho, tk, params)
        itens += r.get("items", [])
        if not r.get("nextPageToken"):
            return itens
        params["pageToken"] = r["nextPageToken"]


def inserir(tk, pid, vid):
    # O YouTube responde 409 (SERVICE_UNAVAILABLE) se inserir rápido demais: espera e tenta de novo.
    for espera in (1, 3, 6, 12, 24, 0):
        try:
            chamar("POST", "playlistItems", tk, {"part": "snippet"},
                   {"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}})
            time.sleep(1)
            return
        except SystemExit:
            if not espera:
                raise
            time.sleep(espera)


def main():
    aplicar = len(sys.argv) > 1 and sys.argv[1] == "aplicar"
    tk, _ = token()
    canal = chamar("GET", "channels", tk, {"part": "contentDetails,brandingSettings", "mine": "true"})["items"][0]
    uploads = canal["contentDetails"]["relatedPlaylists"]["uploads"]
    videos = []
    for it in todas(tk, "playlistItems", {"part": "snippet,status", "playlistId": uploads}):
        if it.get("status", {}).get("privacyStatus") != "public":
            continue
        t = it["snippet"]["title"]
        videos.append((it["snippet"]["resourceId"]["videoId"], t, "#SHORTS" in norm(t)))
    videos.reverse()  # mais antigo primeiro
    print(f"{len(videos)} vídeos públicos ({sum(v[2] for v in videos)} Shorts).")

    existentes = {chave(p["snippet"]["title"]): p for p in todas(tk, "playlists", {"part": "snippet", "mine": "true"})}
    for titulo, desc, palavras, so_longo in PLAYLISTS:
        alvo = [v for v in videos if v[2] != so_longo and any(norm(p) in norm(v[1]) for p in palavras)
                and not ("PAIS" in palavras and any(norm(x) in norm(v[1]) for x in FORA))]
        pl = existentes.get(chave(titulo))
        ja = set()
        if pl:
            ja = {i["snippet"]["resourceId"]["videoId"] for i in
                  todas(tk, "playlistItems", {"part": "snippet", "playlistId": pl["id"]})}
        novos = [v for v in alvo if v[0] not in ja]
        print(f"\n== {titulo} ({'existe' if pl else 'NOVA'}): {len(ja)} já, +{len(novos)}")
        for v in novos:
            print("   +", v[1][:90])
        if not aplicar or not (pl or novos):
            continue
        corpo = {"snippet": {"title": titulo, "description": desc}, "status": {"privacyStatus": "public"}}
        if pl:
            corpo["id"] = pl["id"]
            chamar("PUT", "playlists", tk, {"part": "snippet,status"}, corpo)
            pid = pl["id"]
        else:
            pid = chamar("POST", "playlists", tk, {"part": "snippet,status"}, corpo)["id"]
        for v in novos:
            inserir(tk, pid, v[0])

    marca = canal["brandingSettings"]
    ch = marca.setdefault("channel", {})
    if ch.get("description") != DESCRICAO or ch.get("keywords") != PALAVRAS:
        print("\nDescrição do canal: vai ser trocada.")
        if aplicar:
            ch["description"], ch["keywords"] = DESCRICAO, PALAVRAS
            chamar("PUT", "channels", tk, {"part": "brandingSettings"},
                   {"id": canal["id"], "brandingSettings": {"channel": ch}})
    print("\nOK (aplicado)." if aplicar else "\nSó simulação. Rode com 'aplicar' para valer.")


if __name__ == "__main__":
    main()
