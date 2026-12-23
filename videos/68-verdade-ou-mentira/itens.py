"""Gera itens.json do vídeo 68 "VERDADE OU MENTIRA?" (estilo CADERNO, sem alternativas A/B/C).

40 afirmações em 4 partes de 10 (Animais, Corpo humano, Mundo e Brasil, Espaço e ciência). Cada uma aparece
escrita numa folha de caderno, com um emoji do assunto; o espectador decide VERDADE ou MENTIRA antes do tempo
acabar. Na resposta o botão certo acende e a explicação curta aparece escrita de caneta vermelha EMBAIXO da frase
(nada por cima da folha, Patrick 2026-12-20). Dificuldade média (Patrick 2026-12-15): mitos famosos que muita gente
acha que são verdade e verdades que parecem mentira. Fatos conferidos (sem inventar).
Uso: py -3 itens.py   (desenha os emojis que faltam com a fonte Noto Color Emoji, licença OFL)
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PARTES = {1: ("ANIMAIS", "PARTE 1"), 2: ("CORPO HUMANO", "PARTE 2"), 3: ("MUNDO E BRASIL", "PARTE 3"),
          4: ("ESPAÇO E CIÊNCIA", "PARTE 4")}

# (emoji, frase na tela, fala da pergunta, verdade?, explicação curta na tela, fala da resposta, extras)
P = [
    # ---------- ANIMAIS ----------
    ("\U0001F419", "O polvo tem três corações.", "Pra começar: o polvo tem três corações. Verdade ou mentira?",
     True, "2 para as guelras e 1 para o corpo", "Verdade! Dois corações mandam sangue pras guelras e um pro resto do corpo.", {}),
    ("\U0001F426", "A avestruz enterra a cabeça na areia quando tem medo.",
     "Essa todo mundo já ouviu: a avestruz enterra a cabeça na areia quando tem medo.",
     False, "Ela só abaixa a cabeça para virar os ovos", "Mentira! Ela abaixa a cabeça pra cuidar dos ovos no ninho, e de longe parece enterrada.", {}),
    ("\U0001F987", "Morcego é cego.", "Agora uma rapidinha: morcego é cego.",
     False, "Morcegos enxergam, e muitos ainda usam o eco", "Mentira! Os morcegos enxergam, e muitos ainda usam o eco pra voar no escuro.", {}),
    ("\U0001F426", "O beija-flor consegue voar para trás.", "Bora pro jardim: o beija-flor consegue voar para trás.",
     True, "É uma das poucas aves que fazem isso", "Verdade! Ele é uma das poucas aves que voam de ré.", {"emoji": "\U0001F33A"}),
    ("\U0001F9A9", "Todo flamingo já nasce cor-de-rosa.", "Olha essa: todo flamingo já nasce cor-de-rosa.",
     False, "Nasce cinza; fica rosa pelo que come", "Mentira! O filhote nasce cinza e vai ficando rosa por causa da comida.", {}),
    ("\U0001F992", "A língua da girafa é escura, quase roxa.", "Cuidado com essa: a língua da girafa é escura, quase roxa.",
     True, "Ela chega a ter uns 50 centímetros", "Verdade! E ela é enorme, chega a uns cinquenta centímetros.", {}),
    ("\U0001F988", "O tubarão é um peixe.", "Essa derruba muita gente: o tubarão é um peixe.",
     True, "Sim! É um peixe de esqueleto de cartilagem", "Verdade! O tubarão é peixe, só que o esqueleto dele é de cartilagem.", {"aviso": "TEM PEGADINHA!"}),
    ("\U0001F420", "O peixinho-dourado só lembra das coisas por 3 segundos.",
     "E o peixinho-dourado? Ele só lembra das coisas por três segundos.",
     False, "Eles lembram de coisas por meses", "Mentira! Testes mostram que eles lembram de coisas por meses.", {}),
    ("\U0001F42A", "O camelo guarda água na corcova.", "Vamos pro deserto: o camelo guarda água na corcova.",
     False, "A corcova é de gordura", "Mentira! A corcova é um estoque de gordura, não de água.", {}),
    ("\U0001F9A5", "O bicho-preguiça desce da árvore mais ou menos uma vez por semana, para fazer cocô.",
     "Última dos animais: o bicho-preguiça desce da árvore mais ou menos uma vez por semana, só pra fazer cocô.",
     True, "Ele faz tudo bem devagar", "Verdade! Ele digere tudo bem devagar e desce só de vez em quando.", {}),
    # ---------- CORPO HUMANO ----------
    ("\U0001F9B4", "O maior osso do corpo fica na coxa.", "Começando pelo esqueleto: o maior osso do corpo fica na coxa.",
     True, "É o fêmur", "Verdade! É o fêmur, o osso da coxa.", {}),
    ("\U0001F9E0", "A gente só usa 10% do cérebro.", "Essa é famosa: a gente só usa dez por cento do cérebro.",
     False, "Usamos o cérebro todo, cada parte numa hora", "Mentira! A gente usa o cérebro inteiro, cada parte numa hora diferente.", {}),
    ("\U0001F476", "O bebê nasce com mais ossos que um adulto.", "Olha que curiosa: o bebê nasce com mais ossos que um adulto.",
     True, "Uns 300 ossos; vários se juntam depois", "Verdade! O bebê tem uns trezentos, e vários se juntam com o tempo.", {}),
    ("\U0001F36C", "Chiclete engolido fica 7 anos na barriga.", "Quem nunca ouviu essa? Chiclete engolido fica sete anos na barriga.",
     False, "Sai do corpo em poucos dias", "Mentira! Ele não é digerido, mas sai do corpo em poucos dias.", {"emoji": "\U0001F36D"}),
    ("\U0001F445", "Cada pedaço da língua sente um sabor: o doce só na ponta.",
     "Agora a língua: cada pedaço dela sente um sabor, e o doce só na ponta.",
     False, "A língua toda sente todos os sabores", "Mentira! Esse mapa da língua é um mito: ela toda sente todos os sabores.", {"aviso": "TEM PEGADINHA!"}),
    ("\U0001F485", "A unha da mão cresce mais rápido que a do pé.", "Essa é boa: a unha da mão cresce mais rápido que a do pé.",
     True, "Mais ou menos o dobro da velocidade", "Verdade! A da mão cresce mais ou menos duas vezes mais rápido.", {}),
    ("\U0001FA78", "O sangue dentro do corpo é azul.", "Presta atenção: o sangue dentro do corpo é azul.",
     False, "É sempre vermelho; a veia só parece azul", "Mentira! O sangue é sempre vermelho. A veia só parece azul por causa da pele.", {}),
    ("\U0001F9D1", "A pele é o maior órgão do corpo.", "Agora pensa bem: a pele é o maior órgão do corpo.",
     True, "Cobre o corpo inteiro", "Verdade! A pele é um órgão, e cobre o corpo inteirinho.", {"emoji": "\U0001F590"}),
    ("\U0001F4D6", "Ler no escuro estraga a vista para sempre.", "Sua mãe já falou essa: ler no escuro estraga a vista para sempre.",
     False, "Cansa os olhos, mas não estraga", "Mentira! Cansa os olhos, mas não estraga a vista.", {}),
    ("\U0001FAC0", "O coração bate mais de 100 mil vezes por dia.", "E o coração? Ele bate mais de cem mil vezes por dia.",
     True, "Mais ou menos 100 mil batidas", "Verdade! Mais ou menos cem mil batidas, todo santo dia.", {"suspense": True}),
    # ---------- MUNDO E BRASIL ----------
    ("\U0001F1E7\U0001F1F7", "O Brasil faz fronteira com todos os países da América do Sul.",
     "Bora pro mapa: o Brasil faz fronteira com todos os países da América do Sul.",
     False, "Chile e Equador não fazem", "Mentira! Só dois não fazem fronteira com a gente: Chile e Equador.", {}),
    ("\U0001F1F7\U0001F1FA", "A Rússia tem mais de 10 fusos horários.", "Agora a Rússia: ela tem mais de dez fusos horários.",
     True, "São 11 fusos horários", "Verdade! São onze fusos. Quando é noite de um lado, é dia do outro.", {}),
    ("\U0001F3EF", "Dá para ver a Muralha da China da Lua, a olho nu.", "Essa engana muita gente: dá pra ver a Muralha da China da Lua, a olho nu.",
     False, "De tão longe, ninguém consegue ver", "Mentira! Ela é comprida, mas fina demais pra ver de tão longe.", {"emoji": "\U0001F315", "aviso": "TEM PEGADINHA!"}),
    ("\U0001F1EF\U0001F1F5", "O Japão tem mais de 6 mil ilhas.", "Vamos pro Japão: ele tem mais de seis mil ilhas.",
     True, "E a conta nova passou de 14 mil", "Verdade! E uma contagem nova achou mais de quatorze mil.", {}),
    ("\U0001F1E6\U0001F1FA", "A capital da Austrália é Sydney.", "Agora uma de capital: a capital da Austrália é Sydney.",
     False, "A capital é Camberra", "Mentira! A capital é Camberra. Sydney é só a cidade mais famosa.", {}),
    ("\U0001F30A", "O Rio Amazonas é o rio com mais água do mundo.", "E o nosso Amazonas? É o rio com mais água do mundo.",
     True, "Nenhum outro leva tanta água", "Verdade! Nenhum rio do mundo leva tanta água quanto ele.", {}),
    ("\U0001F3D8", "O Brasil tem mais de 5 mil cidades.", "Chuta essa: o Brasil tem mais de cinco mil cidades.",
     True, "São 5.570 municípios", "Verdade! São cinco mil quinhentos e setenta municípios.", {}),
    ("\U0001F3DC", "O Saara é o maior deserto do mundo.", "Cuidado, que essa tem pegadinha: o Saara é o maior deserto do mundo.",
     False, "O maior é a Antártida, um deserto gelado", "Mentira! Contando os desertos gelados, o maior é a Antártida. O Saara é o maior deserto quente.", {"aviso": "TEM PEGADINHA!", "suspense": True}),
    ("\U0001F3D6", "O Rio de Janeiro já foi a capital do Brasil.", "Uma de história: o Rio de Janeiro já foi a capital do Brasil.",
     True, "Até 1960, quando veio Brasília", "Verdade! Foi a capital até mil novecentos e sessenta, quando chegou Brasília.", {}),
    ("\U0001F5FC", "A Torre Eiffel fica um pouco mais alta no verão.", "Última do mundo: a Torre Eiffel fica um pouco mais alta no verão.",
     True, "O ferro esquenta e estica uns 15 cm", "Verdade! O ferro esquenta e estica, uns quinze centímetros.", {}),
    # ---------- ESPAÇO E CIÊNCIA ----------
    ("\U0001F680", "No espaço não tem som.", "Agora no espaço: lá não tem som.",
     True, "Sem ar, o som não anda", "Verdade! Sem ar, o som não tem por onde andar.", {}),
    ("\U0001F320", "A estrela cadente é uma estrela caindo.", "Faz um pedido: a estrela cadente é uma estrela caindo.",
     False, "É uma pedrinha do espaço queimando no ar", "Mentira! É uma pedrinha do espaço queimando quando entra no ar da Terra.", {}),
    ("\U0001FA90", "Vênus demora mais para girar em si mesmo do que para dar a volta no Sol.", "Essa parece mentira: Vênus demora mais pra girar em si mesmo do que pra dar a volta no Sol.",
     True, "Giro: 243 dias da Terra. Volta no Sol: 225", "Verdade! Ele gira tão devagar que uma volta nele mesmo leva mais que a volta inteira no Sol.", {"suspense": True}),
    ("\U0001F329", "Um raio nunca cai duas vezes no mesmo lugar.", "Escuta essa: um raio nunca cai duas vezes no mesmo lugar.",
     False, "Prédios altos levam vários raios por ano", "Mentira! Prédio alto leva vários raios todo ano.", {}),
    ("\U0001F975", "A água sempre ferve a 100 graus, em qualquer lugar.", "Pra cozinha: a água sempre ferve a cem graus, em qualquer lugar.",
     False, "Na montanha ela ferve antes", "Mentira! Lá no alto da montanha ela ferve com menos de cem graus.", {"emoji": "\U0001F373", "aviso": "TEM PEGADINHA!"}),
    ("\U0001F468\u200D\U0001F680", "No espaço, os astronautas ficam um pouco mais baixos.",
     "E os astronautas? No espaço eles ficam um pouco mais baixos.",
     False, "Ficam MAIS ALTOS: a coluna estica", "Mentira! Eles ficam mais altos, porque a coluna estica sem a gravidade.", {}),
    ("\U0001F534", "Marte é vermelho por causa da ferrugem.", "Planeta vermelho: Marte é vermelho por causa da ferrugem.",
     True, "O chão tem muito ferro enferrujado", "Verdade! O chão de Marte tem muito ferro enferrujado.", {}),
    ("\u2600", "O Sol é a maior estrela que existe.", "E o Sol? Ele é a maior estrela que existe.",
     False, "Tem estrelas milhares de vezes maiores", "Mentira! O Sol é médio. Tem estrelas muito, muito maiores.", {}),
    ("\U0001FAB6", "Na Lua, uma pena e um martelo soltos juntos caem juntos.",
     "Penúltima: na Lua, se soltar uma pena e um martelo juntos, eles caem juntos.",
     True, "Um astronauta testou em 1971", "Verdade! Sem ar pra segurar a pena, os dois caem juntos. Um astronauta testou isso lá.", {}),
    ("\U0001F31E", "A luz do Sol leva uns 8 minutos para chegar à Terra.",
     "A luz do Sol leva uns oito minutos pra chegar até a Terra. Verdade ou mentira?",
     True, "8 minutos e 20 segundos", "Verdade! Oito minutos e vinte segundos. Você vê o Sol de oito minutos atrás!", {"suspense": True}),
]

REACAO = ["Começou bem?", "", "", "", "Essa engana!", "", "Caiu?", "", "", "",
          "", "Caiu nessa?", "", "", "", "", "", "", "", "Fechou o corpo humano!",
          "", "", "", "", "Muita gente erra!", "", "", "Pegadinha, hein!", "", "",
          "", "", "Se acertou, é fera!", "", "", "", "", "", "", ""]


def desenhar_emoji(ch, dest):
    from PIL import Image, ImageDraw, ImageFont
    fonte = next(f for f in ("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", "NotoColorEmoji.ttf",
                             "C:/Windows/Fonts/seguiemj.ttf") if os.path.exists(f))
    F = ImageFont.truetype(fonte, 109)
    im = Image.new("RGBA", (220, 180), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((110, 90), ch, font=F, embedded_color=True, anchor="mm")
    im.crop(im.getbbox()).save(dest)


def nome(ch):
    return "-".join(f"{ord(c):x}" for c in ch if ord(c) != 0xFE0F)


def main():
    os.makedirs(os.path.join(HERE, "assets", "emoji"), exist_ok=True)
    itens = []
    assert len(P) == 40 and len(REACAO) == 40
    for i, (em, frase, fq, v, expl, fr, ex) in enumerate(P, 1):
        em = ex.get("emoji", em)
        f = os.path.join(HERE, "assets", "emoji", nome(em) + ".png")
        if not os.path.exists(f):
            desenhar_emoji(em, f)
        parte = (i - 1) // 10 + 1
        r = {"n": i, "parte": parte, "parte_nome": PARTES[parte][0], "emoji": nome(em), "frase": frase,
             "verdade": v, "expl": expl, "fala_q": fq, "fala_r": (fr + " " + REACAO[i - 1]).strip(),
             "count": 7.0 if i > 3 else 5.0}
        if ex.get("aviso"):
            r["aviso"] = ex["aviso"]
        if ex.get("suspense"):
            r["suspense"] = True
        if i == len(P):
            r["final"] = True
            r["count"] = 9.0
        itens.append(r)
    json.dump(itens, open(os.path.join(HERE, "itens.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(itens), "afirmações;", sum(r["verdade"] for r in itens), "verdades")


if __name__ == "__main__":
    main()
