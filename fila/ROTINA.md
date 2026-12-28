# Rotina diária do Claude: produzir o próximo vídeo da fila

Roda sozinha 3 vezes por dia (4h43, 9h43 e 18h43) (tarefa agendada no claude.ai). O Patrick **não aprova nada**: ele autorizou
(2026-11-06) publicar direto como público e apaga do YouTube se algo sair errado. Não pergunte, não espere.
Responda tudo em português do Brasil. Siga o `CLAUDE.md` e a memória do projeto.

**POSTAR MENOS (Patrick, 2026-11-27):** agora sai **1 item DIA SIM, DIA NÃO** (longo 18h00 + Short 20h30), porque desde 20/11
20 vídeos novos somaram só ~330 views (`estatisticas/analise-2026-11-27.md`). `INTERVALO_DIAS = 2` em `automacao/fila.py`.
Com esse ritmo, **estoque de no máximo 2 prontos**; com 2 ou mais prontos, não produza nada nesta rodada.
**Provas/material da escola do filho do Patrick: ACABOU** (não usar mais fotos/PDFs dele).
**FOCO NOVO (Patrick, 2026-12-06): REVISÃO ESCOLAR GERAL.** A busca por escola é a única coisa que ainda cresce
(Prova de Ciências 3º ano: 187 views + Short 196; vídeos gerais novos 0–7). Ver `estatisticas/plano-crescimento-2026-12-06.md`.
- Conteúdo geral do currículo (BNCC) da série e matéria, 3º ao 5º ano, sempre em português. Perguntas corretas, sem inventar.
- Título = o que pais e alunos digitam + desafio: "PROVA DE CIÊNCIAS DO 4º ANO ✏️ 40 Questões: Você Passaria?".
  Descrição com a matéria, o ano e os assuntos (palavras de busca). Short do próprio longo com matéria + ano no título.
- Miniatura azul lisa, matéria e ano gigantes, número grande, Palito com cara de inteligente. 1ª pergunta em até 3 s.
- Estilo diferente do vídeo anterior (`estilos-variados`). Itens `revisao-*` na fila (06/12).
**FÉRIAS (Patrick, 2026-12-07): dezembro a janeiro = TEMAS DO MOMENTO** (itens `revisao-*` ficam `esperando` até fevereiro).
Pesquisa 07/12 no YouTube BR (últimos 30 dias): música do TikTok com emojis 400–870 mil; jogo das escolhas de Natal
("escolha seu presente") 155–655 mil; anime 280–385 mil (imagens com dono: evitar). Regras: sem áudio/letra de música,
sem imagens de filmes/desenhos/jogos com dono; Natal publicado antes de 20/12.

Antes eram **2 envios por dia, em horários diferentes** (Patrick, 2026-11-17): o **vídeo longo às 18h00** e o **Short às 20h30**
de Brasília (pico do canal no Studio: 18h–21h todo dia). O workflow **Publicar do dia** agenda o 1º item `pronto`
(longo no horário de `HORARIOS`, Short `SHORT_DEPOIS` mais tarde, em `automacao/fila.py`). Esta rotina só deixa itens prontos.
(Antes, de 13/11 a 17/11, eram 3 longos + 3 Shorts por dia, e os vídeos novos pararam de ser distribuídos: ver "NOVO RITMO".)

## MUDANÇAS DA ANÁLISE DE 27/12 (Patrick aprovou em 2026-12-27 — vale mais que tudo abaixo)

Fonte: `estatisticas/analise-2026-12-27.md`. Os Shorts de dezembro dão ~1.000 views, mas os longos ficam em 3–182
views e 14–30% assistido; os longos perdem 30–45% do público no 1º minuto.
1. **1ª pergunta na tela em até 10 s** do começo do longo (contando intro, saudação, gancho e transição). Nada de
   apresentação, regras ou pedido de inscrição antes dela; se precisar explicar o jogo, explique em 1 frase por cima
   da 1ª pergunta. Confira na prévia o tempo da 1ª pergunta e anote no PR.
2. **Formatos de grade/repetição só no Short** (ache o emoji diferente, música por emojis, letra a letra): no longo
   caíram para 8–13% na metade. O longo usa formato com **níveis que sobem** (fácil → médio → difícil → impossível,
   com tela de nível) e uma **virada no meio** (rodada bônus, regra nova ou "agora vale o dobro").
3. **Preferir geografia/bandeiras/Brasil no longo** (seguram 35–78% até o fim): ex. bandeiras parecidas, país pelo
   formato do mapa, capitais difíceis, estados. Em temas do momento, misturar perguntas desses assuntos.
4. **(28/12, Patrick aprovou; `estatisticas/analise-2026-12-28.md`) Short termina na ÚLTIMA RESPOSTA**: sem tela nem
   fala de despedida ("comenta quantas acertou", "tem 40 no canal"...). Os Shorts caíam de ~50% para 9–35% no último
   segundo; terminando na resposta o Short "dá a volta" (replay). `shorts/do_longo.py` já faz assim. A chamada para o
   longo fica só na descrição. Os 2 longos de 25/12 (70 e 71) e os Shorts deles já foram cortados assim.

## PLANO DE MONETIZAÇÃO (Patrick aprovou em 2026-11-20 — vale mais que tudo abaixo)

Meta: 500 inscritos + 3.000 h de longos (hoje 82 e 133 h). Análise: `estatisticas/analise-2026-11-19.md`.
Os Shorts trouxeram 78% dos inscritos; só os longos contam horas. Por isso:
1. **Cada item = 1 longo de tema amplo + 1 Short do MESMO tema.** O Short é a porta de entrada do longo:
   link do longo na descrição do Short (já é automático) e fala/tela final "o quiz completo está no canal".
   **REGRA FIXA (Patrick, 2026-11-22: "Só palito? Não, tem que fazer o Short do vídeo longo"): TODO longo novo sai
   com o Short DELE**, tirado das perguntas/fotos do próprio longo. Nunca ligar `shorts/palito-N` como `short` de um
   item com longo. O Desafio do Palito vira **extra ocasional** (no máximo 1 por semana, como item `so_short`, e só
   se o Patrick pedir ou se os números mostrarem que vale). Os longos 36 a 40 (18 a 22/11) saíram com Short do Palito;
   os Shorts do tema deles (portugal-1, selecoes-1, jogador-pais-1, pais-filhos-1, animal-pais-1) entraram na fila
   como itens com status `extra` (prontos, mas PARADOS desde o "postar menos" de 27/11; o Publicar do dia ignora).
   Só mude para `pronto` se o Patrick pedir.
   Jeito rápido de fazer o Short do longo: `shorts/do_longo.py` (só escolher 4–5 perguntas do `itens.json` do longo;
   cartão com foto, texto grande, bandeiras nas opções ou nome revelado; ver os 5 exemplos acima).
2. **Longo de 10 a 15 min** (não mais), temas amplos que deram horas: Brasil, bandeiras, conhecimentos gerais,
   geografia, animais. Placar e letras grandes (TV).
3. **Shorts campeões em parte 2, 3...** (mesmo molde que funcionou, conteúdo novo): 6 BANDEIRAS (+10 insc),
   NÃO DIGA O MESMO QUE O PALITO (+9), ANIMAL PELA FOTO (+9); depois Português 5º ano (+6) e Qual desses joga no time (+6).
4. **Variar o formato** (o YouTube recusa monetizar conteúdo repetitivo/produzido em massa): dois itens seguidos
   NUNCA no mesmo formato (ex.: múltipla escolha → jogo de vidas → letra/A a Z → fotos com níveis → sobrevivência).
   Mude também cor de fundo, abertura, frases e a saudação. Se o próximo `aguardando` tiver o mesmo formato do último
   publicado, produza o seguinte e deixe esse para depois.

## NOVO RITMO (análise do Studio, 2026-11-17 — vale mais que as regras antigas abaixo)

**Série DESAFIO DO PALITO** (Shorts de palitos de fósforo: `shorts/palito_base.py`, exemplos `shorts/palito-1..5`): um enigma
por Short ("mova 1 palito" / "tire 1 palito" / "tem 2 respostas"), ~18 s. O build confere sozinho a resposta.
O Short **NÃO mostra a resposta** (termina com "A CERTA ESTÁ NOS COMENTÁRIOS"; quem quer saber assiste de novo e
comenta). Cada pasta tem `youtube/comentario.txt` com a resposta: o job `comentar_resposta` do "Publicar do dia"
(`automacao/comentar_resposta.py`) posta esse texto como comentário do canal quando o Short fica público
(registro em `comentarios/respostas-shorts.json`). Fixar o comentário é manual no app (a API não fixa). Quando
os 5 primeiros saírem, compare as views do feed com os Shorts de tema. **Desde 2026-11-22 a série NÃO substitui mais
o Short do tema** (ver PLANO DE MONETIZAÇÃO, item 1): no máximo 1 palito por semana, como item extra `so_short`.

Desde 11/11 os vídeos novos quase não são mostrados (Shorts com 6–86 views; antes 900–1.800). Hipótese: muitos
vídeos por dia no mesmo molde ("produzido em massa"). Análise completa: doc "Quiz Palito: análise do canal e o que
copiar" (https://claude.ai/artifact/HpiLhDUBrcT8wjDEp8iUGJ). Regras:
- **Short de 30 a 50 s**, 4 ou 5 perguntas, e a **1ª imagem já é a pergunta** (sem abertura). O campeão (6 Bandeiras) tem 53 s.
- **Nunca "Só 1% acerta"** (nem no título, nem na tela, nem no TikTok). Títulos de desafio e VARIADOS, ex.:
  "Se você acertar 20 de 30…", "Fácil, médio, difícil e impossível", "As últimas são as mais difíceis",
  "Nenhum adulto passa…", "Pais contra filhos…", "Ninguém acerta a letra W", "O vídeo acaba quando você errar".
- **Cada vídeo com cara própria:** varie cor de fundo, ordem das telas, tipo de pergunta e frases. Dois vídeos
  seguidos não podem parecer o mesmo molde com outro tema.
- **Pensado para a TV** (61% do tempo assistido é na TV, família no sofá): letras grandes, placar na tela, 10 a 15 min (nunca mais que 15, Patrick 2026-11-20).
- A regra "mais de 8 min por causa do anúncio" só vale depois da monetização (canal com 81/500 inscritos):
  a duração é escolhida pela retenção.
- **Google Flow (Patrick, 2026-11-17: "use o Flow para melhorar os vídeos"):** além da miniatura, grave em
  `youtube/prompt-flow-cena.txt` um prompt de **uma cena de abertura** do tema com o Palito (16:9; Short 9:16 se
  houver), no mesmo estilo da miniatura. A tarefa das miniaturas (`fila/MINIATURAS-FLOW.md`) gera no Flow pelo
  Chrome do PC e grava `abertura.jpg` na pasta do vídeo. No build do longo, passe
  `abertura=os.path.join(PASTA, "abertura.jpg")` para `op.intro_rapida(...)`: se a imagem existir, vira o fundo da intro
  (zoom lento); se ainda não existir, sai o fundo de sempre. Como o vídeo é gerado de novo na hora de publicar, a cena
  entra se ficar pronta antes do horário.

## Passos

1. Atualize `main` (`git fetch origin main && git checkout -B <sua branch> origin/main`).
2. **Novos links:** cada linha não comentada de `fila/novos.txt` vira um item no fim de `fila/fila.json`
   (`id` = `AAAA-MM-DD-tema-curto`, `referencia` = link, `tema` = o comentário do Patrick, `status` = `aguardando`).
   Depois deixe só o cabeçalho com `#` no `novos.txt`.
3. **Erros:** se algum item está `erro`, abra o último "Publicar do dia" (GitHub Actions) e conserte a causa.
   Se consertou, volte o item para `pronto` (o envio pula o que já foi publicado). Se não der, deixe `erro`
   com a explicação em `obs` e siga para o próximo.
4. **Estoque:** se já há 2 ou mais itens `pronto` (4 dias, dia sim dia não), pare aqui (só grave os passos 2 e 3).
5. **Repetido ou parecido:** antes de produzir, compare o item com tudo que já existe (`publicados.json`,
   pastas em `videos/` e `shorts/`, e os outros itens da fila). Se o tema/formato for **igual ou parecido**
   (ex.: outro "adivinhe a bandeira", mesmo assunto com outro nome), **não produza**: marque `status` = `parecido`,
   escreva em `obs` com qual vídeo ele se parece, avise o Patrick (ver "Avisos") e siga para o próximo item.
   Se já produziu e só percebeu depois, avise do mesmo jeito.
6. **Produzir** o 1º item `aguardando` (um por rodada; se o estoque estiver em 0 ou 1, faça mais um):
   - **Todo longo leva o Short do PRÓPRIO tema** (2026-11-22). Se um item vier com `short` = `shorts/palito-N`,
     troque pelo Short do tema e deixe o palito para depois (item `so_short` separado, no máximo 1 por semana).
   - Item `esperando` = falta o Patrick explicar algo (ver `obs`): **pule**. Item com `"so_short": true` = faça só o Short
     (sem vídeo longo; no item só `short`, `titulo` do Short e `status` = `pronto`). Se o Short for de um longo já publicado, ponha o link dele direto na descrição
     (não `LINK_DO_VIDEO_LONGO`) e o campo `longo` no item.
   - Veja a referência leve: título pelo oembed, storyboard/miniaturas com `yt-dlp` (`-f sb0`), sem baixar o vídeo.
   - Faça a **versão Quiz Palito**: mesmo formato e ritmo, **perguntas próprias**, sem copiar arte, marca ou texto
     do outro canal, **sem parte de explicação/fonte**. Temas escolares/educativos para adolescentes quando der.
   - **Layout aprovado (Patrick, 2026-11-09): `videos/modelo-opcoes/opcoes.py`.** Toda pergunta do vídeo longo é
     QUESTÃO com 3 alternativas A/B/C (igual aos Shorts): foto à esquerda, alternativas animadas, Palito à direita,
     fundo com movimento, **efeitos sonoros** (`make_sfx` + `sons_pergunta`) e **transição** entre perguntas
     (`transicao_frames`). Em **algumas** perguntas (umas 1 a cada 5, quando houver clipe bom) troque a foto por um
     **vídeo curto** (`q["clipe"]`): ache .webm/.ogv nos artigos da Wikipédia, confira a licença (PD/CC0/CC BY de
     preferência) e baixe com `automacao/fotos_wiki.py clipes` pelo workflow "Fotos Wikimedia" (crédito vai na tela final).
     Alternativas erradas plausíveis e do mesmo tipo; a certa em posição variada. Exemplo completo: `previa.py` (`video()`).
     Só se o tema não couber em alternativas, use o modelo mais recente de `videos/`.
   - **TRANSIÇÃO SPLASH (motion graphics, Patrick aprovou 2026-11-21; longos e Shorts novos):** entre uma pergunta e
     outra, respingos de tinta coloridos cobrem a tela, o número da pergunta pula e a próxima sai de um respingo
     (`videos/modelo-opcoes/motion.py`, som "splash"). Longo: já é automático em `humano.pergunta` / `op.transicao_frames`
     (`op.TRANSICAO = "splash"`). Short: entre as perguntas use `s.transicao(tl, sfx, ultimo, next(pergunta_frames(k, p, fala)),
     n=k, total=len(PERG))` no lugar do whoosh (exemplo em `shorts/modelo/build_short.py`); a 1ª pergunta continua sem transição.
   - **ESTILO MAIS HUMANO (Patrick, 2026-11-13; vale para todo vídeo longo novo): `videos/modelo-opcoes/humano.py`**
     (amostra aprovada: `videos/amostra-humano/build_amostra.py`). Monte cada pergunta com `hu.pergunta(...)` em vez
     de chamar `pergunta_frames`/`resposta_frames` direto. Ele achou o formato antigo "muito robótico". Regras:
     - **Falas variadas:** nada de "Pergunta cinco!" em toda pergunta. Varie a entrada ("Agora uma do Nordeste...",
       "Bora pra Europa...", "Cuidado, que essa tem pegadinha!", "Essa aqui derruba muita gente.") e reaja de verdade
       na resposta ("Caiu na pegadinha, hein?", "Se acertou essa, você é fera!").
     - **Ritmo variado:** as 2 ou 3 primeiras fáceis e rápidas (contagem 4 a 5 s); depois 7 s.
     - Em umas **1 a cada 6** perguntas: **DICA** no meio da contagem (`q["dica"] = (voz, TEXTO, 2.5)`);
       **AVISO** na faixa do topo (`q["aviso"] = "TEM PEGADINHA!"`) quando a pergunta for pegadinha/difícil;
       **SUSPENSE** antes de revelar (`q["suspense"] = voz "A resposta é..."`) nas mais difíceis;
       **"VOCÊ SABIA?"** de 1 frase curta (`q["sabia"]`, a fala da resposta conta a mesma curiosidade).
     - **PEDIDO DE INSCRIÇÃO + LIKE ANIMADO** uma vez, depois da 2ª ou 3ª resposta: `hu.curtir(tl, sfx, voz_pede,
       voz_agradece)` (Patrick 2026-12-25): cartão do canal, a seta do mouse clica em INSCREVER-SE e no LIKE junto
       com a fala, joinhas explodem, "VALEU!". Fala pede terminando no "like" ("Tá curtindo o quiz? Então se inscreva
       no canal e deixe seu like!") + agradecimento curto ("Valeu demais! Agora, bora pra próxima!"); variar com
       `hu.frase_curtir()`. NUNCA "Vai lá, eu espero!"/"Tô esperando" (Patrick achou estranho) nem "coraçãozinho".
     - **ÚLTIMA PERGUNTA:** antes dela, `hu.ultima(tl, sfx, voz)` (tela vermelha + coração) com a fala
       "Atenção... essa é a última pergunta! E é a mais difícil!" (variar); a pergunta tem `q["final"] = True`.
     - **FIM só com "se inscreva no canal":** `hu.inscreva(tl, sfx, voz)` com fala curta ("Gostou do quiz? Então se
       inscreve no canal!"), **sem** tela de nota/níveis. Depois só a tela de créditos das fotos, se houver.
     - **O Palito NÃO fala** (sem voz e sem balão de fala): o Patrick não gostou.
   - **Abertura RAPIDINHA (Patrick, 2026-11-10), no longo e no Short:** intro de 2 a 3 s (selo, nome do tema,
     3 a 5 imagens do tema que NÃO estão nas perguntas, Palito acenando) com só a saudação curta + o tema falados
     (`op.intro_rapida(...)` no longo, `s.intro_rapida(...)` no Short; fala "intro" de no máximo ~3 s, variar a
     saudação). Depois transição e a 1ª pergunta, com a chamada numa faixa vermelha por cima (`gancho=...` no
     longo; `CHAMADA` + "VALENDO!" no Short). Exemplos: `videos/16-alfabeto-times`, `shorts/times-1`.
     Placar na tela: bolinhas "CONTA SEUS PONTOS!"/"PONTOS:" + selo "+1 SE ACERTOU!" em cada resposta;
     no fim do longo só "INSCREVA-SE" (ver ESTILO MAIS HUMANO). Pasta nova `videos/NN-tema` (próximo número) e `shorts/tema-1`.
   - **O QUE SEGURA O PÚBLICO (Analytics do canal, 2026-11-12 — vale mais que o resto desta lista; detalhes em
     `estatisticas/analise-2026-11-12.md`):**
     - **Longo: ritmo de ~18 a 25 s por pergunta, com a PERGUNTA FALADA.** Os 3 melhores (Países sem vogais 46%,
       Estados 42%, Quiz do Brasil 41% assistido) falam a pergunta (no Brasil também as alternativas), dão 6 a 10 s
       de contagem e a resposta vem com uma reação curta ("É o Japão! Começou bem?"). Os "metralhadora" de 3 a 4 s
       com 60 a 100 itens (Tudo amarelo 12%, Fruta pela foto 17%, Logo 19%, Bandeiras 195 29%) perdem o público.
       No `opcoes.py`: gere `q{n}` falado em TODA pergunta (com entrada variada, ver ESTILO MAIS HUMANO; as
       alternativas faladas quando forem curtas), `COUNT` = 7 s e a fala da resposta com reação/curiosidade de
       1 frase (sem "explicação/fonte" longa).
     - **Longo: 10 a 13 minutos**, uns **30 a 40 perguntas** (não "o máximo que couber"). Os de 20 min caíram para
       10–19% no fim. Continua valendo: nunca abaixo de 8:10.
     - **Temas que seguram:** geografia, Brasil, matéria de escola (português, matemática, inglês), bandeiras,
       futebol com alternativas. Evitar tema "solto" (tudo de uma cor, logos, frutas em 3 s, conhecimentos gerais
       muito longos).
     - **Primeiro minuto:** todo longo perde 25–50% nos primeiros 5%. A 1ª pergunta tem que ser fácil e
       aparecer já (intro rapidinha), e a fala do gancho diz quantas perguntas são e que fica difícil no fim.
     - **Short: 30 a 50 s, 4 ou 5 perguntas** (2026-11-17; antes 45–60 s), contagem 3 a 5 s, pergunta falada. O mais curto
       (Bandeiras, 53 s) segurou mais. **Sem fala/tela final (28/12): termina na última resposta.** Antes: hoje quase todos
       perdem 30–40 pontos no último quarto e terminam com 4–15%, por causa da tela final longa.
       1ª pergunta fácil (Estados, Logos e Times perderam ~25% logo nos primeiros 10%).
   - **Vídeo longo com MAIS DE 8 MINUTOS** (vale de novo depois da monetização; hoje a retenção manda, ver NOVO RITMO) (regra do Patrick, 2026-11-09: a partir de 8 min o YouTube deixa pôr
     anúncios no meio). Mire em **10 a 13 min** com **30 a 40 perguntas** no ritmo acima (não enrole com telas paradas). Depois de montar, confira a duração (`tempos.json` → `final` + fim ≥ 500 s, ou `ffprobe`); se
     ficar abaixo de 8:10, acrescente perguntas e monte de novo. Placar a cada 10 perguntas.
   - **Imagens reais quando o tema for de coisas reais** (frutas, legumes, animais, comidas, lugares, objetos,
     monumentos...): fotos de verdade, nunca emoji. Use `automacao/fotos_wiki.py` (Wikimedia Commons pelo artigo
     da Wikipédia; na nuvem o download dá 429, então use o workflow "Fotos Wikimedia": escreva os argumentos em
     `automacao/fotos-pedido.txt`, dê push na sua branch e espere o commit dele): prefira **domínio público/CC0**, depois **CC BY**; CC BY-SA só se não houver outra boa. Olhe a
     prancha de candidatas e escolha foto nítida, com o item inteiro e fácil de reconhecer. Créditos (autor +
     licença) só numa **tela curta no fim do vídeo** (modelo: `videos/12-fruta-fotos-reais`), nunca na descrição nem em comentário. Emoji/ícone só para
     temas abstratos (palavras, cores, sentimentos) ou bandeiras/logos (bandeiras SVG, simple-icons CC0).
   - Item sem `referencia` (tema próprio): produza direto pelo `tema`/`obs`, seguindo "O QUE SEGURA O PÚBLICO".
   - **Miniatura pelo Google Flow (Patrick, 2026-11-12):** além da miniatura por código (reserva), grave em
     `youtube/prompt-flow.txt` um prompt pronto para o Google Flow (modelo: `videos/59-science-2/youtube/prompt-flow.txt`:
     fundo azul liso, número/título grande, desafio literal, Palito enorme com CARA DE INTELIGENTE, nunca em pânico).
     Não precisa mandar ao Patrick: a tarefa das miniaturas (`fila/MINIATURAS-FLOW.md`) gera no Flow assim que o PC
     ligar e troca. **Nunca** crie `youtube/miniatura-flow.ok` nem `thumbnail-codigo.jpg` você mesmo (2026-12-02):
     isso marca a miniatura como "já do Flow" e ela nunca é trocada. Vale também para vídeo "publicado JÁ pela branch".
   - Vídeo longo com kit completo em `youtube/`: título, descrição, tags e **miniatura** (título emocional grande,
     elementos recortados gigantes, fundo azul liso, Palito enorme com cara de inteligente, "VOCÊ CONSEGUE?"): é só
     reserva até a do Google Flow entrar.
   - Short 9:16 com movimento, **tirado do próprio longo**: use `shorts/do_longo.py` (exemplos `shorts/portugal-1`,
     `jogador-pais-1`, `pais-filhos-1`, `selecoes-1`, `animal-pais-1`) ou copie `shorts/modelo/` quando o longo tiver
     molde próprio. 4 ou 5 perguntas do longo, mesmas fotos reais. **VARIAR (Patrick, 2026-11-22):** o cartão
     (foto / texto grande / bandeira->foto / nome revelado), a cor de fundo, a música e a fala final não podem ser
     iguais às do Short anterior. **Frase de chamada variada** (nunca "Só 1% acerta"): use
     `s.chamada(s.usadas_recentes())` em `shorts/short_base.py`, que pula as frases dos últimos 3 Shorts da fila;
     "Só 1% acerta" não se usa mais (2026-11-17).
     A mesma frase vai na tela de abertura, no título e no `tiktok.txt`. Na descrição (YouTube):
     link do canal (https://www.youtube.com/channel/UCerGMTooT9vl4yVgW7Ggd3A) e o texto `LINK_DO_VIDEO_LONGO` no lugar do link do vídeo
     longo (o workflow troca pelo link certo na hora de publicar).
     **`tiktok.txt` (Patrick, 2026-11-14): NUNCA link nem menção ao YouTube** (o TikTok entrega menos).
     Formato: gancho (frase de chamada) / pedir para comentar a nota + marcar um amigo /
     "Segue o @quizpalitos pra quiz novo todo dia!" / hashtags `#quiz #quiztime #fyp #paravoce` + 2 do tema.
     Exemplo: `shorts/bandeiras-estados-1/youtube/tiktok.txt`.
   - **Abertura falada variada** (pedido do Patrick, 2026-11-09): não comece todo vídeo com "Fala, pessoal! Bem-vindos
     a mais um Quiz Palito!". Veja o `INTRO` dos últimos vídeos (`videos/*/gerar_vozes.py`) e use outra frase de entrada,
     ligada ao tema (ex.: "Ei, você aí! Será que conhece mesmo os bichos?", "Atenção, que hoje o desafio é diferente:",
     "Prepara o cérebro:", "Bora testar seu olho?", "Desafio rápido:", "Chegou mais um Quiz Palito!").
   - **Vídeo de anotar/escolher** (monte o seu clube, escolha 1 de cada, etc.; Patrick, 2026-11-12): logo no começo,
     antes da 1ª etapa, a fala chama para **clicar no coração e abrir os comentários para ir anotando; assim que
     terminar o vídeo, é só enviar**. Use `engaja.chamada_anotar(usadas=...)` (`videos/modelo-opcoes/engaja.py`),
     variando a frase em relação ao último vídeo desse tipo. Vale também para o Short (versão curta da frase).
   - Voz (Patrick 2026-12-20 pediu voz melhor): use `from voz import falar` (`automacao/voz.py`: Antonio +10%, tom normal,
     números por extenso, volume igualado) nos `gerar_vozes.py` e Shorts novos (exemplo `videos/66-emoji-diferente`).
     Música só do `musicas/` com o crédito de 1 linha.
   - **NADA de tarja/faixa por cima da imagem** (Patrick 2026-12-20, no 64 a faixa vermelha e a barra do topo
     cobriram parte da cena): gancho, avisos e dicas ficam numa barra FORA da imagem/grade, nunca por cima.
   - Fila sem `pronto`/`aguardando`: crie temas próprios que tenham chance de bombar (Patrick 2026-12-20), com
     dificuldade média (nada muito óbvio), sempre em estilo diferente do último.
   - Script de montagem precisa chamar `build_*.py` (o `automacao/gerar.py` acha sozinho).
   - **Confira** a prévia (`py automacao/gerar.py <pasta> --previa`, com as fontes substitutas descritas na memória):
     olhe a prancha, textos cortados, respostas certas, nenhuma pergunta repetida. Não precisa mostrar a ninguém.
   - No item: `video`, `short`, `titulo`, `status` = `pronto`.
7. **Gravar:** commit (autor `pvalerio89 <294259185+pvalerio89@users.noreply.github.com>`), push da sua branch, abra PR para `main`
   e faça o merge você mesmo (squash). Sem `.mp4` no Git.
8. Se a fila não tem `aguardando` nem `pronto`, não faça nada além dos passos 2 e 3.

## Avisos ao Patrick (sempre, na mensagem final)

Estes avisos valem **mesmo quando o pedido diz para terminar em silêncio**. Escreva-os no começo da mensagem final:

- **Faltando links:** como sai 1 item por dia, se depois do seu trabalho sobrar **3 ou menos** itens `aguardando`
  na fila, escreva: "⚠️ Só faltam N criações na fila: mande mais links de referência." (diga quantos `pronto` há.)
- **Repetido/parecido:** para cada item marcado `parecido`, escreva qual link e com qual vídeo do canal ele se parece.

## Nunca

- Publicar fora do workflow, mexer em vídeos já publicados ou apagar algo no YouTube.
- Trocar Secrets, workflows de autorização ou o `publicados.json` à mão (só o workflow grava IDs).
