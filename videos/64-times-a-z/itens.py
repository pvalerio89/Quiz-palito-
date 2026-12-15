"""Itens do vídeo 64 "Fale um TIME para cada LETRA de A a Z" (formato pedido pelo Patrick em 2026-12-15).

Formato: aparece a LETRA gigante, 10 segundos para a pessoa FALAR um time com essa letra; depois o vídeo mostra
3 times que valiam (escudo + nome). Não tem alternativa certa/errada: as 3 são exemplos de resposta.
Escudos dos vídeos 16 e 54 + novos (novos/escudos, Wikipédia). Gera itens.json, copia os escudos para escudos/ e
junta os créditos só dos usados em creditos.json.
Uso: py -3 itens.py
"""
import json, os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
VIDEOS = os.path.dirname(HERE)
ORIGENS = [os.path.join(VIDEOS, "16-alfabeto-times"), os.path.join(VIDEOS, "54-alfabeto-times-2"),
           os.path.join(HERE, "novos")]
COUNT = 10.0

# letra, [(nome na tela, arquivo do escudo, como falar)], fala da letra, fala depois dos 3 nomes
ITENS = [
    ("A", [("ATLÉTICO-MG", "atletico-mineiro.png", "Atlético Mineiro"), ("ARSENAL", "arsenal.png", "Arsenal"),
           ("AJAX", "ajax.png", "Ájax")],
     "Começando! Letra A: fala um time com A!", "Você falou qual? Começou bem!"),
    ("B", [("BOTAFOGO", "botafogo.png", "Botafogo"), ("BARCELONA", "barcelona.png", "Barcelona"),
           ("BAHIA", "bahia.png", "Bahia")],
     "Letra B!", "Essa foi fácil, né?"),
    ("C", [("CORINTHIANS", "corinthians.png", "Corinthians"), ("CRUZEIRO", "cruzeiro.png", "Cruzeiro"),
           ("CHELSEA", "chelsea.png", "Tchélsi")],
     "Agora a letra C!", "Falou outro? Também vale!"),
    ("D", [("DÍNAMO ZAGREB", "dinamo-de-zagreb.png", "Dínamo Zágreb"),
           ("DEPORTIVO LA CORUÑA", "deportivo-la-coruna.png", "Deportivo La Corunha"),
           ("DEFENSA Y JUSTICIA", "defensa-y-justicia.png", "Defensa i Rustícia")],
     "Letra D... essa já complica!", "A letra D derruba muita gente!"),
    ("E", [("EVERTON", "everton.png", "Éverton"), ("ESTUDIANTES", "estudiantes.png", "Estudiantes"),
           ("EINTRACHT FRANKFURT", "eintracht-frankfurt.png", "Áintrart Frânkfurt")],
     "Letra E!", "Pensou em algum desses?"),
    ("F", [("FLAMENGO", "flamengo.png", "Flamengo"), ("FLUMINENSE", "fluminense.png", "Fluminense"),
           ("FORTALEZA", "fortaleza.png", "Fortaleza")],
     "Letra F, essa é moleza!", "Aposto que você acertou!"),
    ("G", [("GRÊMIO", "gremio.png", "Grêmio"), ("GOIÁS", "goias.png", "Goiás"),
           ("GALATASARAY", "galatasaray.png", "Galatassarái")],
     "Letra G!", "Qual foi o seu?"),
    ("H", [("HAMBURGO", "hamburgo.png", "Ramburgo"), ("HERTHA BERLIM", "hertha-berlim.png", "Rérta Berlim"),
           ("HURACÁN", "huracan.png", "Uracán")],
     "Letra H! Pensa rápido!", "Essa é difícil, hein?"),
    ("I", [("INTERNACIONAL", "internacional.png", "Internacional"),
           ("INTER DE MILÃO", "inter-de-milao.png", "Inter de Milão"),
           ("INDEPENDIENTE", "independiente.png", "Independiente")],
     "Letra I!", "Tem Inter pra todo lado!"),
    ("J", [("JUVENTUS", "juventus.png", "Juventus"), ("JUVENTUDE", "juventude.png", "Juventude"),
           ("JUNIOR BARRANQUILLA", "junior.png", "Júnior Barranquilha")],
     "Letra J!", "Falou Juventus? Quase todo mundo fala!"),
    ("K", [("KAISERSLAUTERN", "kaiserslautern.png", "Káiserslautern"),
           ("KASHIMA ANTLERS", "kashima-antlers.png", "Kachíma Ântlers"),
           ("KAWASAKI FRONTALE", "kawasaki-frontale.png", "Kauasáki Frontále")],
     "Agora complicou... letra K!", "Se você lembrou de algum, parabéns!"),
    ("L", [("LIVERPOOL", "liverpool.png", "Liverpool"), ("LAZIO", "lazio.png", "Lázio"),
           ("LEEDS", "leeds.png", "Líds")],
     "Letra L!", "Mais fácil essa, né?"),
    ("M", [("MANCHESTER UNITED", "manchester-united.png", "Mánchester Iunáited"), ("MILAN", "milan.png", "Milan"),
           ("MIRASSOL", "mirassol.png", "Mirassol")],
     "Letra M!", "Falou outro? Comenta aí!"),
    ("N", [("NAPOLI", "napoli.png", "Nápoli"), ("NÁUTICO", "nautico.png", "Náutico"),
           ("NEWCASTLE", "newcastle.png", "Niucássol")],
     "Letra N!", "Qual desses você falou?"),
    ("O", [("OLIMPIA", "olimpia.png", "Olímpia"),
           ("OLYMPIQUE DE MARSELHA", "olympique-de-marselha.png", "Olimpíque de Marselha"),
           ("OLYMPIACOS", "olympiacos.png", "Olimpiacós")],
     "Letra O!", "Muito parecidos esses três!"),
    ("P", [("PALMEIRAS", "palmeiras.png", "Palmeiras"), ("PSG", "psg.png", "Pê Ésse Gê"),
           ("PORTO", "porto.png", "Porto")],
     "Letra P!", "Essa todo mundo acerta!"),
    ("Q", [("QUEENS PARK RANGERS", "queens-park-rangers.png", "Quíns Park Rêinjers"),
           ("QUERÉTARO", "queretaro.png", "Querétaro"), ("QUILMES", "quilmes.png", "Quilmes")],
     "Letra Q! Essa é muito difícil!", "Conseguiu? Então você entende de futebol!"),
    ("R", [("REAL MADRID", "real-madrid.png", "Real Madrid"), ("RIVER PLATE", "river-plate.png", "Ríver Pléit"),
           ("RACING", "racing.png", "Rácin")],
     "Letra R!", "Essa foi tranquila!"),
    ("S", [("SANTOS", "santos.png", "Santos"), ("SÃO PAULO", "sao-paulo.png", "São Paulo"),
           ("SPORTING", "sporting.png", "Spórtin")],
     "Letra S!", "Tem um monte com S!"),
    ("T", [("TOTTENHAM", "tottenham.png", "Tótenram"), ("TORINO", "torino.png", "Torino"),
           ("TIGRE", "tigre.png", "Tigre")],
     "Letra T!", "Qual você falou?"),
    ("U", [("UDINESE", "udinese.png", "Udinéze"), ("UNION BERLIN", "union-berlin.png", "Iúnion Berlim"),
           ("UNIVERSIDAD DE CHILE", "universidad-de-chile.png", "Universidad de Tchíle")],
     "Letra U!", "Essa pegou muita gente!"),
    ("V", [("VASCO", "vasco.png", "Vasco"), ("VALENCIA", "valencia.png", "Valência"),
           ("VITÓRIA", "vitoria.png", "Vitória")],
     "Letra V!", "Falou Vasco? Quase todo mundo fala!"),
    ("W", [("WEST HAM", "west-ham.png", "Uést Rém"), ("WOLVERHAMPTON", "wolverhampton.png", "Uôlverrâmpton"),
           ("WERDER BREMEN", "werder-bremen.png", "Vérder Brêmen")],
     "Letra W! Agora é sério!", "Se acertou essa, você é fera!"),
    ("X", [("XEREZ", "xerez.png", "Rérez"), ("XV DE PIRACICABA", "xv-de-piracicaba.png", "Quinze de Piracicaba"),
           ("XANTHI", "xanthi.png", "Ksânti")],
     "Letra X! Pensa bem...", "E olha a pegadinha: o Quinze de Piracicaba se escreve com X!"),
    ("Y", [("YOUNG BOYS", "young-boys.png", "Iâng Bóis"), ("YOKOHAMA MARINOS", "yokohama-marinos.png",
            "Iocorrâma Marínos"), ("YPIRANGA", "ypiranga.png", "Ipiranga")],
     "Letra Y! Quase ninguém sabe!", "Acertou? Comenta aí!"),
    ("Z", [("ZENIT", "zenit.png", "Zenít"), ("ZARAGOZA", "zaragoza.png", "Zaragoza"),
           ("ZULTE WAREGEM", "zulte-waregem.png", "Zúlte Uáreguem")],
     "A última! Letra Z!", "E fechamos o alfabeto!"),
]


def achar(arq):
    for o in ORIGENS:
        p = os.path.join(o, "escudos", arq)
        if os.path.exists(p):
            return o, p
    return None, None


def main():
    os.makedirs(os.path.join(HERE, "escudos"), exist_ok=True)
    cred_ori = {}
    for o in ORIGENS:
        c = os.path.join(o, "creditos.json")
        if os.path.exists(c):
            for k, v in json.load(open(c, encoding="utf-8")).items():
                cred_ori.setdefault((o, v.get("arquivo", "")), (k, v))
    R, cred, falta = [], {}, []
    for n, (letra, times, fq, fr) in enumerate(ITENS, 1):
        for nome, arq, _ in times:
            o, p = achar(arq)
            if not p:
                falta.append(arq)
                continue
            shutil.copy(p, os.path.join(HERE, "escudos", arq))
            k, v = cred_ori.get((o, arq), (nome.title(), {"file": arq, "arquivo": arq, "autor": "", "lic": "logo do clube"}))
            cred[k] = v
        falados = [t[2] for t in times]
        R.append({"n": n, "letra": letra, "times": [t[0] for t in times], "escudos": [t[1] for t in times],
                  "fala_q": fq, "fala_r": f"Podia ser {falados[0]}, {falados[1]} ou {falados[2]}! {fr}",
                  "count": COUNT, **({"final": True} if n == len(ITENS) else {})})
    json.dump(R, open(os.path.join(HERE, "itens.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(cred, open(os.path.join(HERE, "creditos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(R), "letras;", "FALTAM:", falta if falta else "nenhum")


if __name__ == "__main__":
    main()
