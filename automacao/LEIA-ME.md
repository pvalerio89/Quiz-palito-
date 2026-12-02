# Automação do Quiz Palito (GitHub Actions)

O render na nuvem usa os mesmos scripts do PC. Nenhum script de vídeo foi trocado.

## Fluxo de um vídeo novo

1. **Gerar vídeo** (aba Actions, modo `previa`): confira a prancha no artefato.
2. **Gerar vídeo** (modo `completo`): gera o mp4 + kit e guarda na Release `video-<pasta>`.
3. **Enviar ao YouTube** (padrão `publico`): sobe o vídeo da Release já público e grava o ID no `publicados.json`.
   Com `privado`, sobe só para você ver; depois publique no Studio e rode **Marcar publicado** (youtube, publicado).
4. **Enviar ao TikTok** (Shorts): posta pela API oficial o mp4 da Release com a legenda `youtube/tiktok.txt`
   e grava o ID no `publicados.json`. Enquanto o app do TikTok não passar na auditoria, sai como "somente eu".

## TikTok: configurar uma vez

1. Em developers.tiktok.com, entre com a conta @quizpalitos e crie um app (tipo Web).
   Produtos: **Login Kit** e **Content Posting API** (ligue **Direct Post**). Escopos: `user.info.basic`, `video.upload`, `video.publish` (ligue também **Upload**).
   Redirect URI do Login Kit: `https://pvalerio89.github.io/quizpalito.github.io/tiktok.html`.
   Termos: `https://pvalerio89.github.io/quizpalito.github.io/termos.html` ; Privacidade: `https://pvalerio89.github.io/quizpalito.github.io/privacidade.html` (site no repo pvalerio89/quizpalito.github.io, GitHub Pages).
   No Sandbox, adicione a conta @quizpalitos como usuário de teste (Target users).
2. Variable (aba Variables) `TIKTOK_CLIENT_KEY` e Secret `TIKTOK_CLIENT_SECRET` (da página do app).
   A chave vai como Variable porque o GitHub esconde Secrets no resumo e o link de login sairia com `***`.
3. Rode **Autorizar TikTok** sem nada: o resumo mostra o link. Abra, autorize; a página do Quiz Palito abre com o botão **Copiar**.
   Rode de novo colando no campo. O resumo mostra o valor do Secret `TIKTOK_REFRESH_TOKEN` (vale 1 ano).
   Depois apague essa execução.
4. Sem auditoria: rode **Enviar ao TikTok** no modo `rascunho`; o vídeo chega na caixa de entrada do TikTok e você publica pelo celular (legenda no resumo da execução).
   Com a auditoria aprovada, o modo `direto` publica sozinho.

## 3 vídeos por dia, sozinho (fila): 12h09, 17h30 e 20h30

- **Lista do Patrick:** links de referência em `fila/novos.txt` (um por linha) ou mandados no chat do projeto.
- **Rotina do Claude** (tarefa agendada no claude.ai, 3 vezes por dia: 4h43, 9h43 e 18h43): segue `fila/ROTINA.md`. Passa os links para
  `fila/fila.json`, produz o próximo vídeo longo + Short (perguntas próprias, prévia conferida), marca `pronto`
  e faz o merge em `main` sozinha. Mantém até 6 itens prontos de estoque (2 dias).
- **Publicar do dia** (workflow: a cada 4 h, logo que a fila muda na main, e de novo sozinho enquanto houver pronto + horário livre; ou à mão em Actions): pega o 1º `pronto` e o próximo horário livre
  (12h09, 17h30 ou 20h30 de Brasília, com 2 h de folga; `HORARIOS` em `automacao/fila.py`), gera os dois e sobe o longo e o Short
  **agendados** (o YouTube deixa públicos sozinho na hora; o Short leva o link do longo). Marca `publicado` com `no_ar_em`.
  Assim o atraso do cron do GitHub não muda a hora de ir ao ar. À mão com "Publicar JÁ" marcado, sobe público na hora.
  Se falhar, marca `erro` e a rotina conserta. Sem horário livre nas próximas 24 h ou sem item pronto, não faz nada.
- **Reagendar** (workflow à mão): muda a hora de vídeos já agendados no YouTube. Input `DE=PARA` em UTC
  (ex.: `2026-11-13T21:00:00Z=2026-11-13T22:14:00Z`); troca o longo e o Short e grava na fila e no `publicados.json`.
- **TikTok:** o **Publicar do dia** manda cada Short novo sozinho para a caixa de entrada do TikTok (rascunho), logo depois de subir no YouTube. No celular: abra a notificação do TikTok, cole a legenda (notas da Release `video-shorts-<nome>`) e publique.
- **Parar tudo:** Actions > Publicar do dia > "Disable workflow" (e pausar a tarefa agendada no claude.ai).
- Ver a fila: `py -3 automacao/fila.py status`.

## Comentários do YouTube

- **Autorizar YouTube** (uma vez): libera ler e responder comentários (o token antigo só envia vídeos).
  Rode sem nada, abra o link do resumo, entre com a conta do Quiz Palito e aceite. A última página não abre
  (127.0.0.1): copie o endereço inteiro e rode de novo colando no campo. Troque o Secret `YT_REFRESH_TOKEN`
  pelo valor do resumo e apague a execução.
- **Comentários do YouTube**: lê todos os vídeos e grava `comentarios/pendentes.md` (sem resposta do canal).
  Com `RESPONDER`, publica antes as respostas aprovadas de `comentarios/respostas.json`
  (`[{"id": "...", "resposta": "..."}]`); nunca responde o mesmo comentário duas vezes (`respondidos.json`).
- Curtir/coração não existe na API do YouTube: só pelo app YouTube Studio.
- Vídeos fora do `publicados.json` entram em `comentarios/videos-extras.txt`.

## Registro `publicados.json`

Um status por plataforma: `pendente`, `privado_teste`, `publicado`, `nao_se_aplica`.
O envio para se o vídeo já está como `publicado` ou `privado_teste`, ou se o mesmo arquivo já foi enviado.
Para trocar um ID gravado de propósito: `py -3 automacao/marcar_publicado.py <pasta> <plataforma> --id X --corrigir`.

## Secrets (GitHub > Settings > Secrets and variables > Actions)

`YT_CLIENT_ID` e `TIKTOK_CLIENT_KEY` são identificadores públicos: cadastre na aba **Variables** (se ficarem como Secret, o link de login sai com `***`).

| Secret | Para quê |
| --- | --- |
| `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` (e a Variable `YT_CLIENT_ID`) | Envio ao YouTube e comentários. Refresh token novo pelo workflow **Autorizar YouTube**. |
| `GEMINI_API_KEY` | Só para refazer vozes dos vídeos 01 e 02. |
| `TIKTOK_CLIENT_SECRET`, `TIKTOK_REFRESH_TOKEN` (e a Variable `TIKTOK_CLIENT_KEY`) | Envio ao TikTok (veja "TikTok: configurar uma vez"). |

## Rodar no PC

`py -3 automacao/gerar.py shorts/brasil-1 --previa` faz o mesmo que a nuvem e põe o resultado em `saida/`.

## Capa dos Shorts (2026-12-02)
A capa automática do YouTube/TikTok caía no meio da transição SPLASH. Agora `automacao/capa_short.py` pega um
quadro parado do começo do Short (1ª pergunta inteira) e:
- YouTube: `publicar_youtube.py` sobe esse quadro como miniatura logo depois do envio do Short;
- TikTok (post direto): `video_cover_timestamp_ms` nesse instante. Rascunho pela caixa de entrada não aceita capa
  pela API: ao publicar no celular, tocar em "Editar capa" e deixar no começo (1ª pergunta).
- Shorts já publicados: workflow **Capa dos Shorts** (pastas = `todos` ou `shorts/xxx`), usa o mp4 da Release.
