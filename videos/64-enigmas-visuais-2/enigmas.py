"""Vídeo 64 "ENIGMAS VISUAIS 2" — um degrau MAIS DIFÍCIL que o 63 (Patrick, 2026-12-15: "achei muito óbvias as
respostas, tem que fazer um nível um pouco mais difícil, não muito").

Como ficou mais difícil (sem exagerar):
- não tem nível fácil: começa no ATENTO (médio), depois ESPERTO e MESTRE;
- a pista é PEQUENA (um detalhe, não o personagem inteiro) e quase sempre exige 1 passo de raciocínio
  (ex.: "quem NÃO saiu na chuva?" = o único guarda-chuva seco);
- cada cena tem uma PEGADINHA: outro personagem com algo parecido que engana (camisa da mesma cor, objeto do tema).
Imagens melhores: cenas em estilo de filme de animação 3D, luz de cinema, capturadas na resolução nativa do Flow
(1376x768, em 4 pedaços) em vez de 800x450 ampliado.

Cada enigma: (nível, pergunta, resposta 1-4, pista curta, pegadinha (só para o prompt), prompt da cena).
Posições medidas nas imagens: POS[n] = (x dos 4 personagens, topo das cabeças, (x, y, raio) da pista para a LUPA).
Uso: py -3 enigmas.py  (gera enigmas.json)
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
NIVEIS = {1: "ATENTO", 2: "ESPERTO", 3: "MESTRE"}

ESTILO = ("High quality 3D animated movie style render, soft cinematic lighting, rich detail, sharp focus, "
          "16:9 wide shot. Exactly four characters standing side by side in a row facing the camera, evenly "
          "spaced, full bodies visible from head to shoes, clear space above their heads. No text, no letters, "
          "no numbers anywhere. The clue is small but clearly visible when you look closely; only the character "
          "described has it. ")

E = [
    # ---------- ATENTO (médio) ----------
    (1, "QUEM ACABOU DE CHEGAR DO FRIO?", 3, "Óculos embaçados",
     "Cozy warm living room with a fireplace. Four adults all wearing winter coats and scarves. Persons 1 and 3 "
     "wear eyeglasses. Person 3's eyeglasses are completely fogged up white with condensation. Person 1's glasses "
     "are perfectly clear. Person 2 holds a mug of hot chocolate."),
    (1, "QUEM COMEU O SORVETE DE MORANGO?", 4, "Pingo rosa na camisa",
     "Kitchen. On the table in front, an empty glass bowl with traces of PINK strawberry ice cream and a spoon. "
     "Four kids in white t-shirts. Kid 4 has one small pink ice cream drip stain on the white t-shirt. Kid 1 has a "
     "brown chocolate smudge on the cheek. Kid 2 holds an orange popsicle stick. Kid 3 is clean."),
    (1, "QUEM ACABOU DE CORTAR O CABELO?", 1, "Cabelinhos no ombro",
     "Sidewalk in front of a barber shop with a red and white barber pole. Four men in dark t-shirts. Man 1 has "
     "very short fresh haircut and many tiny cut hair clippings on his shoulders. Man 3 wears a cap. Men 2 and 4 "
     "have medium hair and clean shoulders."),
    (1, "QUAL GARRAFA ACABOU DE SAIR DA GELADEIRA?", 2, "Gotinhas geladas",
     "Wooden kitchen counter, an open refrigerator in the background. Four identical glass bottles of orange juice "
     "in a row on the counter instead of people, large and centered. Bottle 2 is covered with cold condensation "
     "water droplets. Bottles 1, 3 and 4 are dry. Bottle 4 is half empty."),
    (1, "QUEM PERDEU O BOTÃO?", 3, "Falta um botão",
     "School hallway. One round yellow button lies on the floor in front. Four kids wearing identical blue "
     "cardigans with yellow buttons. Kid 3's cardigan is missing one button in the middle (a gap with loose "
     "threads). Kid 1 wears a yellow cap. The others have all buttons."),
    (1, "QUEM ESTÁ COM O CASACO DO IRMÃO MAIS VELHO?", 2, "Mangas compridas demais",
     "Front yard of a house. Four kids about 8 years old in jackets. Kid 2's jacket is far too big: the sleeves "
     "cover the hands completely and hang down. Kid 4 wears a big hat. The others' jackets fit perfectly."),
    (1, "QUEM É O DONO DO GATO BRANCO?", 4, "Pelos brancos na calça",
     "Living room, a fluffy white cat sleeps on the sofa behind them. Four adults all wearing black pants. "
     "Person 4 has white cat hair all over the black pants. Person 1 holds a cat toy with a feather. Persons 2 "
     "and 3 have clean black pants."),
    (1, "QUEM ESTÁ MEXENDO NO CELULAR ESCONDIDO?", 1, "Luz no rosto",
     "Dim classroom during a movie projection, room lights off. Four teenagers sitting at desks in a row facing the "
     "camera, hands under the desks. Teen 1 has a soft bluish glow lighting up the face from below the desk. "
     "Teen 3 holds a pencil. The others are in shadow."),
    (1, "QUAL VELA ACABOU DE SER APAGADA?", 4, "Fumacinha no pavio",
     "Dark table with four unlit white candles of the same height in a row, large and centered, instead of people. "
     "Only candle 4 has a thin wisp of smoke rising from its black wick. Candle 2 has old melted wax drips. "
     "Candles 1 and 3 are clean."),
    (1, "QUEM COMEU OS BISCOITOS DO PAPAI NOEL?", 2, "Bigode de leite",
     "Living room at Christmas night, decorated Christmas tree, a plate with only cookie crumbs and an empty milk "
     "glass on a small table. Four kids in pajamas. Kid 2 has a white milk mustache on the upper lip. Kid 3 wears "
     "a Santa hat. Kid 1 holds a teddy bear. Kid 4 is clean."),
    # ---------- ESPERTO ----------
    (2, "QUEM ABRIU O PRESENTE ANTES DO NATAL?", 3, "Fita do presente no sapato",
     "Living room with a Christmas tree and wrapped presents underneath, one present has torn red wrapping paper. "
     "Four kids. Kid 3 has a small piece of red ribbon stuck on the shoe. Kid 1 holds a wrapped green present. "
     "Kid 4 wears a red sweater."),
    (2, "QUEM BEBEU NESTE COPO?", 1, "Mesmo batom vermelho",
     "Restaurant. In front, on a small table, a glass of water with a RED lipstick mark on the rim. Four women. "
     "Woman 1 wears bright red lipstick. Woman 3 wears pink lipstick. Women 2 and 4 wear no lipstick. Woman 4 "
     "wears a red dress."),
    (2, "QUEM DORMIU NO SOFÁ?", 4, "Marca da almofada no rosto",
     "Living room, a sofa with a messy blanket and a cushion with a ribbed pattern. Four adults dressed for the day. "
     "Person 4 has a red pillow crease mark on one cheek and slightly messy hair. Person 2 is yawning. "
     "Persons 1 and 3 look fresh."),
    (2, "QUEM COLHEU AS AMORAS?", 2, "Dedos roxos",
     "Farm with blackberry bushes, a basket full of blackberries on the ground. Four kids. Kid 2 has purple "
     "stained fingertips. Kid 1 wears a purple t-shirt. Kid 4 holds an empty basket. Kid 3 has clean hands."),
    (2, "QUEM NÃO SAIU NA CHUVA?", 3, "Guarda-chuva seco",
     "Building entrance on a rainy day, wet floor. Four people each holding a closed umbrella pointing down. "
     "Umbrellas 1, 2 and 4 are wet and dripping water with small puddles under them and wet shoes. Person 3's "
     "umbrella is neatly rolled, dry, with no puddle, and dry shoes."),
    (2, "QUEM QUEBROU O VASO?", 1, "Pétala amarela no cabelo",
     "Hallway, a broken ceramic vase on the floor with a fallen sunflower. Four kids standing innocently. Kid 1 "
     "has one small yellow sunflower petal in the hair. Kid 3 wears a yellow t-shirt. Kid 2 holds a ball."),
    (2, "QUEM SENTOU NO BANCO PINTADO?", 4, "Tinta verde na roupa",
     "Park, a freshly painted green bench with an open paint can and a brush next to it. Four people. Person 4 has "
     "green paint stripes on the sleeves of a white shirt. Person 2 wears a solid green shirt. Person 1 holds a "
     "newspaper."),
    (2, "QUEM SUBIU NA ÁRVORE?", 2, "Folhinhas no cabelo",
     "Backyard with a big tree, a kite stuck high in the branches. Four kids. Kid 2 has small green leaves and a "
     "twig in the hair. Kid 1 holds one leaf in the hand. Kid 4 has a band-aid on the knee."),
    (2, "QUEM ESTAVA CORTANDO CEBOLA?", 3, "Olhos lacrimejando",
     "Restaurant kitchen, a chopping board with half-chopped onions. Four cooks in white aprons. Cook 3 has watery "
     "teary eyes with tears on the cheeks. Cook 1 holds a red tomato. Cook 4 is laughing."),
    (2, "QUEM SOLTAVA A PIPA?", 4, "Linha enrolada no dedo",
     "Open field, a colorful kite stuck in a tree behind. Four kids. Kid 4 has kite string wrapped around one "
     "finger with a loose end hanging. Kid 2 holds a paper airplane. Kid 1 points at the sky."),
    # ---------- MESTRE ----------
    (3, "QUEM DECOROU A ÁRVORE DE NATAL?", 1, "Purpurina dourada nas mãos",
     "Living room with a freshly decorated Christmas tree with gold ornaments. Four kids. Kid 1 has sparkling gold "
     "glitter on both hands. Kid 3 wears a Christmas sweater. Kid 2 holds a candy cane."),
    (3, "QUEM PASSEOU COM O CACHORRO?", 2, "Guia no bolso",
     "Front door of a house, a happy golden dog lying on the doormat. Four adults. Person 2 has a red dog leash "
     "rolled up sticking out of the jacket pocket. Person 4 wears a t-shirt with a paw print. Person 1 holds a "
     "coffee cup."),
    (3, "QUEM VEIO DE BICICLETA?", 3, "Graxa na perna da calça",
     "Office lobby. Four adults in light colored pants. Person 3 has a black bicycle chain grease mark on the "
     "lower right pant leg near the ankle. Person 1 wears sporty clothes. Person 4 holds car keys."),
    (3, "QUEM ESTAVA NA PISCINA?", 4, "Cabelo pingando",
     "Hotel corridor. Four kids in t-shirts and shorts. Kid 4 has wet hair with water drops dripping on the "
     "shoulders. Kid 2 holds a dry rolled-up towel. Kid 1 wears sunglasses on the head."),
    (3, "QUEM DESENHOU NA PAREDE?", 2, "Giz roxo no bolso",
     "Bedroom with a purple crayon drawing of a cat on the white wall. Four kids. Kid 2 has a purple crayon "
     "sticking out of the shirt pocket. Kid 4 wears a purple cap. Kid 1 holds a pencil."),
    (3, "QUEM ESCREVEU NO QUADRO?", 1, "Mão manchada de azul",
     "Classroom with a whiteboard with blue marker scribbles. Four students. Student 1 has blue ink smudge on the "
     "side of the hand. Student 3 holds a red marker. Student 4 has a blue backpack."),
    (3, "QUEM CHEGOU CORRENDO?", 3, "Suado e ofegante",
     "School gate in the morning. Four kids with backpacks. Kid 3 is sweaty with sweat drops on the forehead, "
     "red cheeks and breathing hard. Kid 1 wears a soccer uniform and looks calm. Kid 4 holds a sandwich."),
    (3, "QUEM ESTAVA NA FOGUEIRA?", 2, "Marshmallow na manga",
     "Camping site in the morning, a tent and an extinguished campfire. Four campers. Camper 2 has a small melted "
     "white marshmallow stuck on the sleeve. Camper 1 holds a flashlight. Camper 4 holds a stick."),
    (3, "QUEM SE VESTIU NO ESCURO?", 4, "Meias trocadas",
     "Bedroom in the morning. Four kids in shorts with visible socks. Kid 4 wears one red sock and one blue sock. "
     "Kid 1 wears colorful striped socks, both the same. Kids 2 and 3 wear matching white socks."),
    (3, "QUEM CHUPOU O PIRULITO AZUL?", 1, "Língua azul",
     "Candy shop. A blue lollipop wrapper on the floor in front. Four kids smiling. Kid 1 is sticking out a "
     "bright blue tongue a little. Kid 3 holds a blue balloon. Kid 2 holds a red lollipop still wrapped."),
]

# medido nas imagens: (x dos 4, topo das cabeças, (x, y, raio) da pista)
POS = {
    1: ([.22, .417, .603, .796], [.066, .126, .06, .12], (.603, .18, .075)),
    2: ([.264, .428, .577, .74], [.10, .17, .17, .11], (.755, .41, .07)),
    3: ([.27, .43, .57, .72], [.16, .145, .165, .16], (.23, .38, .08)),
    4: ([.216, .405, .595, .78], [.225, .225, .225, .225], (.405, .44, .1)),
    5: ([.23, .413, .588, .763], [.13, .13, .14, .13], (.584, .53, .08)),
    6: ([.223, .41, .61, .78], [.14, .17, .18, .12], (.41, .66, .13)),
    7: ([.238, .405, .606, .785], [.08, .125, .075, .13], (.785, .74, .1)),
    8: ([.18, .40, .614, .826], [.29, .27, .27, .30], (.186, .44, .1)),
    9: ([.214, .405, .595, .785], [.37, .37, .37, .37], (.785, .25, .1)),
    10: ([.264, .42, .573, .748], [.125, .16, .10, .15], (.42, .33, .07)),
    11: ([.28, .43, .577, .74], [.11, .19, .20, .105], (.62, .92, .07)),
    12: ([.268, .428, .573, .73], [.093, .11, .12, .10], (.279, .235, .07)),
    13: ([.227, .41, .584, .766], [.13, .08, .13, .073], (.748, .21, .06)),
    14: ([.245, .42, .584, .76], [.12, .17, .12, .13], (.33, .65, .1)),
    15: ([.254, .423, .58, .755], [.12, .15, .095, .185], (.526, .88, .09)),
    16: ([.305, .437, .565, .703], [.18, .19, .15, .17], (.28, .255, .06)),
    17: ([.285, .43, .57, .718], [.16, .15, .20, .16], (.74, .55, .08)),
    18: ([.297, .43, .565, .71], [.33, .34, .30, .32], (.41, .36, .07)),
    19: ([.197, .395, .585, .826], [.16, .16, .17, .17], (.575, .30, .06)),
    20: ([.30, .435, .575, .737], [.28, .34, .29, .33], (.70, .56, .06)),
    21: ([.253, .415, .635, .77], [.32, .28, .19, .22], (.21, .66, .08)),
    22: ([.195, .39, .625, .83], [.16, .11, .16, .12], (.435, .475, .06)),
    23: ([.22, .42, .583, .765], [.11, .165, .13, .11], (.628, .87, .07)),
    24: ([.195, .41, .615, .825], [.15, .20, .20, .19], (.825, .30, .08)),
    25: ([.20, .405, .59, .785], [.20, .21, .25, .21], (.418, .485, .05)),
    26: ([.25, .418, .585, .77], [.11, .19, .135, .185], (.238, .42, .05)),
    27: ([.175, .385, .62, .825], [.17, .21, .21, .21], (.62, .33, .07)),
    28: ([.20, .40, .60, .815], [.22, .17, .23, .19], (.455, .41, .05)),
    29: ([.23, .415, .585, .785], [.07, .10, .10, .10], (.755, .89, .07)),
    30: ([.23, .42, .61, .79], [.21, .26, .26, .245], (.23, .38, .06)),
}


def main():
    itens = [{"n": i + 1, "nivel": NIVEIS[n], "pergunta": p, "resposta": r, "pista": pista,
              "prompt": ESTILO + cena} for i, (n, p, r, pista, cena) in enumerate(E)]
    for it in itens:
        if it["n"] in POS:
            xs, ts, lupa = POS[it["n"]]
            it["nums"] = [[x, t] for x, t in zip(xs, ts)]   # x e topo da cabeça (o build põe a bolinha acima)
            meio = [(a + c) / 2 for a, c in zip(xs, xs[1:])]
            bordas = [0.0] + meio + [1.0]
            it["faixas"] = [[bordas[i], bordas[i + 1]] for i in range(4)]
            it["lupa"] = list(lupa)
    with open(os.path.join(HERE, "enigmas.json"), "w", encoding="utf-8") as f:
        json.dump(itens, f, ensure_ascii=False, indent=1)
    print(len(itens), "enigmas")


if __name__ == "__main__":
    main()
