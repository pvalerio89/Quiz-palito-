"""Vídeo 63 "ENIGMAS VISUAIS" (referência: "15 Enigmas Visuais para Mentes Afiadas!", Mistérios Quiz,
https://youtu.be/OMmuPy723gM). Formato da referência: uma CENA ILUSTRADA com 4 personagens numerados (1 a 4, da
esquerda para a direita), a pergunta grande no topo ("QUEM ESTÁ COLANDO?"), tempo para procurar a pista e a resposta
com o número certo destacado e a pista circulada. Sem fonte, sem explicação longa: só a pista em uma linha.

Estilo do vídeo: "DETETIVE" (novo, diferente do 62 que foi palco/emojis): lupa, faixa vermelha com a pergunta,
cronômetro, Palito de detetive.

Cada enigma: (nível, pergunta, resposta 1-4, pista curta, prompt da cena para gerar a imagem).
Os números 1-4 são postos por código em cima da imagem (posições fixas da esquerda para a direita).
Uso: py -3 enigmas.py  (gera enigmas.json)
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
NIVEIS = {1: "FÁCIL", 2: "MÉDIO", 3: "DIFÍCIL"}

ESTILO = ("Colorful cartoon illustration, clean outlines, bright friendly colors, 16:9, "
          "exactly four characters standing or sitting side by side from left to right, evenly spaced, "
          "full bodies visible, no text, no letters, no numbers. ")

E = [
    # ---------- FÁCIL ----------
    (1, "QUEM COMEU O BOLO?", 2, "Chocolate na boca",
     "Kitchen with a half-eaten chocolate cake on the table. Four kids. Kid 2 (second from left) has chocolate "
     "smeared on the corner of the mouth. The others are clean."),
    (1, "QUEM CHEGOU DA CHUVA?", 4, "Guarda-chuva pingando",
     "Living room, sunny window. Four adults. Person 4 (far right) holds a closed umbrella dripping water and "
     "there is a small puddle under their shoes. The others are dry."),
    (1, "QUAL PLANTA NINGUÉM REGOU?", 3, "Folhas murchas",
     "Four flower pots on a shelf in a row. Pot 3 has a wilted droopy brown plant with dry cracked soil. The "
     "others are green and healthy with wet dark soil."),
    (1, "QUEM ESTOUROU O BALÃO?", 1, "Alfinete na mão",
     "Birthday party, a popped balloon on the floor. Four kids with party hats. Kid 1 (far left) hides a pin "
     "behind the back, visible to the viewer."),
    (1, "QUAL CAFÉ ACABOU DE SER SERVIDO?", 2, "Só ele solta fumaça",
     "Four identical coffee cups on a wooden table in a row. Only cup 2 has steam rising from it."),
    (1, "QUEM É O DONO DO CACHORRO?", 3, "Segura a guia",
     "Park. Four people standing. A small dog sits in front. The dog's leash goes up into the hand of person 3."),
    (1, "QUEM ACABOU DE ACORDAR?", 4, "Cabelo bagunçado e pijama",
     "Breakfast table. Four family members. Person 4 wears pajamas, messy hair, yawning, pillow mark on the "
     "cheek. The others are dressed for the day."),
    (1, "QUEM PINTOU A PAREDE?", 1, "Tinta azul nas mãos",
     "White wall with a big blue scribble drawing. Four kids in front. Kid 1 has blue paint on both hands. "
     "The others have clean hands."),
    (1, "QUEM VOLTOU DA PRAIA?", 2, "Pele vermelha e areia no chinelo",
     "Hotel lobby. Four tourists. Person 2 has sunburned red skin, sunglasses on the head, flip-flops with "
     "sand. The others wear coats."),
    (1, "QUEM É O CHEF?", 3, "Farinha no avental",
     "Restaurant kitchen. Four people in white clothes. Person 3 has flour on the apron, cheeks and hands, "
     "holding a rolling pin."),
    # ---------- MÉDIO ----------
    (2, "QUEM ESTÁ COLANDO?", 3, "Cola escondida na manga",
     "Classroom during an exam, teacher in the back. Four students at desks writing. Student 3 has a small "
     "cheat note sticking out of the sleeve, looking at it."),
    (2, "QUEM PEGOU O BISCOITO DO POTE?", 4, "Farelos na camisa",
     "Kitchen with an open empty cookie jar. Four kids standing innocently. Kid 4 has cookie crumbs on the "
     "shirt. The others are clean."),
    (2, "QUEM TOCOU A CAMPAINHA E FUGIU?", 2, "Tênis com lama",
     "Front door of a house. Muddy footprints on the porch. Four kids on the sidewalk. Kid 2 has muddy "
     "sneakers that match the footprints. The others have clean shoes."),
    (2, "QUEM FEZ O BONECO DE NEVE?", 1, "O cachecol é dele",
     "Snowy yard with a snowman wearing a red striped scarf. Four kids in winter clothes. Kid 1 wears a red "
     "striped hat matching the scarf and has no scarf on the neck. The others wear scarves."),
    (2, "QUAL CARRO CHEGOU POR ÚLTIMO?", 3, "Sem neve em cima",
     "Snowy parking lot. Four cars side by side. Cars 1, 2 and 4 are covered with thick snow on the roof. Car 3 "
     "has no snow at all."),
    (2, "QUEM É O JARDINEIRO?", 4, "Terra nos joelhos",
     "Garden with fresh planted flowers. Four people. Person 4 has dirt stains on the knees of the pants and "
     "dirty gloves in the back pocket."),
    (2, "QUAL VELA FOI ACESA PRIMEIRO?", 2, "A mais derretida",
     "Four candles of the same color lit on a table in a row. Candle 2 is the shortest and most melted. "
     "Candles 1, 3 and 4 are taller."),
    (2, "QUEM É CANHOTO?", 3, "Escreve com a esquerda",
     "Four students writing at desks. Student 3 writes with the left hand. The others write with the right."),
    (2, "QUEM COMEU A MELANCIA?", 1, "Sementes na roupa",
     "Picnic with watermelon rinds on a plate. Four kids. Kid 1 has black watermelon seeds stuck on the "
     "shirt and pink juice on the chin."),
    (2, "QUEM É O DONO DA MOCHILA?", 2, "Mesma estampa de dinossauro",
     "School hallway with a lost green backpack with a dinosaur print on the floor. Four kids. Kid 2 wears a "
     "t-shirt with the same green dinosaur print."),
    # ---------- DIFÍCIL ----------
    (3, "QUEM QUEBROU A JANELA?", 4, "Luva de beisebol",
     "Broken window, a baseball on the floor inside the room. Four kids outside. Kid 4 wears a baseball glove "
     "hidden behind the back."),
    (3, "QUEM MEXEU NA MAQUIAGEM?", 1, "Batom borrado",
     "Bedroom with an open makeup box on a dresser. Four kids. Kid 1 has red lipstick smudged around the lips."),
    (3, "QUEM ESTAVA PESCANDO?", 3, "Anzol no chapéu",
     "Lake shore. Four people in hats. Person 3 has a small fishing hook and lure stuck on the hat and wet "
     "boots."),
    (3, "QUEM PEGOU O CELULAR DA PROFESSORA?", 2, "Celular na mochila",
     "Classroom, teacher looking for her phone. Four students. Student 2's backpack is half open with a pink "
     "phone peeking out."),
    (3, "QUEM ESTAVA NO CINEMA?", 4, "Pipoca no cabelo",
     "Street at night. Four friends. Person 4 has a few popcorn pieces stuck in the hair and holds a ticket."),
    (3, "QUEM ANDOU DE BICICLETA?", 1, "Barra da calça presa na meia",
     "Office entrance. Four people in suits. Person 1 has one pant leg tucked into the sock and a bike "
     "helmet in hand."),
    (3, "QUEM ESTÁ MENTINDO QUE DORMIU CEDO?", 3, "Olheiras e café",
     "Morning at school. Four students. Student 3 has dark circles under the eyes, a big coffee cup and a game "
     "controller sticking out of the bag."),
    (3, "QUEM ESTAVA NA FESTA DE ANIVERSÁRIO?", 2, "Confete no cabelo",
     "Office in the morning. Four coworkers. Person 2 has colorful confetti in the hair and a party wristband."),
    (3, "QUEM DEIXOU O GATO ENTRAR?", 4, "Pelos na roupa",
     "Living room, an orange cat on the sofa. Four people in dark clothes. Person 4 has orange cat hair all "
     "over the black sweater."),
    (3, "QUEM ESTAVA NO SOL?", 2, "Marca dos óculos",
     "Classroom. Four kids. Kid 2 has a tan line in the shape of sunglasses around the eyes."),
]


def main():
    itens = [{"n": i + 1, "nivel": NIVEIS[n], "pergunta": p, "resposta": r, "pista": pista,
              "prompt": ESTILO + cena} for i, (n, p, r, pista, cena) in enumerate(E)]
    with open(os.path.join(HERE, "enigmas.json"), "w", encoding="utf-8") as f:
        json.dump(itens, f, ensure_ascii=False, indent=1)
    print(len(itens), "enigmas")


if __name__ == "__main__":
    main()
