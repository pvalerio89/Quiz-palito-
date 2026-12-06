# Plano para ganhar inscritos — 06/12/2026

Fonte: página pública do canal (lida em 06/12), estatísticas da API até 26/11 (`2026-11-29.md`), análises anteriores.
O acesso da API expirou de novo em 05/12 (por isso não há números do Studio depois de 26/11).

## Diagnóstico
- **97 inscritos** (87 em 29/11). Views/dia caíram de ~1.270 (28/10–10/11) para ~200 e não voltaram.
- **"Postar menos" não destravou**: os 7 longos de 24/11 a 03/12 de temas gerais (Brasil 2, Bandeiras níveis,
  Jogadores A-Z 2, Não diga 2, Times A-Z 2, Animal 2, Acaba quando errar) têm **0 a 7 views** cada; os Shorts deles 2 a 23.
- **O que ainda tem público é a busca de escola**: Prova de Ciências 3º ano = **187 views** (longo) + 196 (Short);
  Short Prova de Matemática 3º ano = 98. Nenhum outro vídeo novo passou de 25. Quem procura "prova de ciências 3º ano"
  encontra o Quiz Palito; quem rola o feed de quiz geral não recebe mais nossos vídeos.
- Science **em inglês**: 2 a 11 views. Público do canal é brasileiro; inglês "confunde" o canal.
- Embalagem: CTR médio 2,4% (bom = 4–6%). Melhores miniaturas: fundo azul liso + número grande + desafio literal.
- Primeiros segundos: os longos perdem 25–40% até 5% do vídeo.
- Página do canal: só 2 playlists (Geografia e Futebol), sem trailer, descrição sem as palavras que o público procura.
- O token do YouTube venceu em 26/11 e de novo em 05/12 (~7 dias): o app do Google está em modo **Teste**, que vence o
  acesso toda semana. Isso também vai travar a publicação automática.

## As 5 ações de maior impacto
1. **Apostar na busca de escola (revisão para a prova)** — com conteúdo geral do currículo (BNCC), não as provas do filho:
   "Prova de Ciências 3º ano", "4º ano", "5º ano", por matéria e bimestre. Título igual ao que pais e alunos digitam.
   É o único tipo de vídeo do canal que ainda cresce sozinho. (Decisão do Patrick.)
2. **Embalagem**: título = o que se procura + desafio ("PROVA DE CIÊNCIAS DO 4º ANO ✏️ 40 questões: você passaria?");
   miniatura azul lisa, número grande, matéria e ano gigantes, Palito com cara de inteligente; 1ª pergunta em até 3 s.
3. **Shorts tirados do longo** continuam (são a porta de entrada); para escola, título do Short também com matéria + ano.
4. **Página do canal** (pronto para rodar): 8 playlists por tema com todos os vídeos e descrição nova com as palavras de
   busca — workflow **Arrumar canal** (`automacao/arrumar_canal.py`), APLICAR depois de renovar o acesso.
   Quando houver vídeo de escola bom, colocar como trailer/destaque da página (manual no Studio).
5. **Acesso do YouTube que não vence**: no Google Cloud (projeto do app), Tela de consentimento OAuth → Publicar app
   ("Em produção"). Depois renovar o token uma última vez.
