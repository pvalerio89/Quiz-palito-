"""Envia um vídeo ao YouTube pela API oficial e anota no publicados.json.

Uso: py -3 automacao/publicar_youtube.py <pasta> <arquivo.mp4> [--publico] [--agendar <AAAA-MM-DDTHH:MM:SSZ>] [--longo <pasta>]
  sem --publico: sobe como PRIVADO (status privado_teste). Com --publico: publica direto (status publicado).
  --publico --agendar <hora UTC>: sobe privado com publishAt; o YouTube deixa público sozinho nessa hora
  (status publicado, com "no_ar_em").
  --longo: troca LINK_DO_VIDEO_LONGO na descrição pelo link já gravado no publicados.json.
Precisa das variáveis de ambiente (no GitHub vêm dos Secrets; nunca são impressas):
  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
Título, descrição, tags e miniatura vêm de <pasta>/youtube/ (titulo.txt, descricao.txt, tags.txt, thumbnail.jpg).
Short: a miniatura é um quadro limpo do começo do próprio vídeo (automacao/capa_short.py).
Não envia de novo se o registro já tiver esse vídeo como 'publicado' ou 'privado_teste'.
"""
import datetime, json, os, sys, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import RAIZ, checar_duplicado, ler_registro, marcar, pasta_rel, salvar_registro, status

API_UP = "https://www.googleapis.com/upload/youtube/v3"


def ler(p, padrao=""):
    return open(p, encoding="utf-8").read().strip() if os.path.exists(p) else padrao


def token():
    falta = [k for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN") if not os.environ.get(k)]
    if falta:
        sys.exit(f"ERRO: faltam os Secrets {', '.join(falta)}.")
    dados = urllib.parse.urlencode({
        "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode()
    try:
        r = urllib.request.urlopen("https://oauth2.googleapis.com/token", dados, timeout=30)
    except urllib.error.HTTPError as e:
        sys.exit(f"ERRO ao renovar o acesso ao YouTube (HTTP {e.code}). Refaça automacao/autorizar_youtube.py.")
    return json.load(r)["access_token"]


def tags_ok(texto):
    tags, total = [], 0
    for t in [x.strip() for x in texto.replace("\n", ",").split(",") if x.strip()]:
        if total + len(t) + 1 > 480:  # limite do YouTube é 500 caracteres somando todas
            break
        tags.append(t)
        total += len(t) + 1
    return tags


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    publico = "--publico" in sys.argv
    agendar = sys.argv[sys.argv.index("--agendar") + 1] if "--agendar" in sys.argv else ""
    if agendar and not publico:
        sys.exit("ERRO: --agendar só junto com --publico.")
    pasta, mp4 = pasta_rel(sys.argv[1]), os.path.abspath(sys.argv[2])
    if not os.path.exists(mp4):
        sys.exit(f"ERRO: arquivo não encontrado: {mp4}")
    yt = os.path.join(RAIZ, pasta, "youtube")
    alt = os.path.join(os.path.dirname(mp4), "youtube")  # kit gerado junto do vídeo na nuvem
    if os.path.isdir(alt):
        yt = alt
    doc = ler_registro()
    h = checar_duplicado(doc, pasta, "youtube", mp4)

    titulo = ler(os.path.join(yt, "titulo.txt")).splitlines()[0][:100]
    descricao = ler(os.path.join(yt, "descricao.txt"))
    if "--longo" in sys.argv:
        longo = pasta_rel(sys.argv[sys.argv.index("--longo") + 1])
        url = status(doc, longo, "youtube").get("url")
        if not url:
            sys.exit(f"ERRO: o vídeo longo {longo} ainda não tem link no publicados.json.")
        descricao = descricao.replace("LINK_DO_VIDEO_LONGO", url)
    if "LINK_DO_VIDEO_LONGO" in descricao:
        sys.exit("PARADO: a descrição ainda tem LINK_DO_VIDEO_LONGO. Use --longo <pasta> ou troque o link.")
    meta = {
        "snippet": {"title": titulo, "description": descricao[:5000],
                    "tags": tags_ok(ler(os.path.join(yt, "tags.txt"))), "categoryId": "24",
                    "defaultLanguage": "pt-BR", "defaultAudioLanguage": "pt-BR"},
        "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False,
                   "containsSyntheticMedia": False},
    }
    tk = token()
    if agendar:
        meta["status"]["publishAt"] = agendar
    vid, priv = enviar_video(tk, mp4, meta, publico and not agendar, notificar=True)

    thumb = os.path.join(yt, "thumbnail.jpg")
    if pasta.startswith("shorts/"):   # capa do Short = quadro limpo do começo, nunca o meio do SPLASH (2026-12-02)
        try:
            import capa_short
            thumb = os.path.join(os.path.dirname(mp4), "capa-short.jpg")
            print(f"Capa do Short: segundo {capa_short.gerar(mp4, thumb):.1f}")
        except BaseException as e:   # sem ffmpeg/Pillow: segue sem capa, o vídeo já subiu
            print(f"::warning::capa do Short não foi gerada ({e}); o YouTube escolhe sozinho.")
            thumb = ""
    if thumb and os.path.exists(thumb):
        try:
            urllib.request.urlopen(urllib.request.Request(
                f"{API_UP}/thumbnails/set?videoId={vid}", data=open(thumb, "rb").read(),
                headers={"Authorization": f"Bearer {tk}", "Content-Type": "image/jpeg"}), timeout=120)
            print("Miniatura enviada.")
        except urllib.error.HTTPError as e:
            print(f"::warning::miniatura não foi aceita (HTTP {e.code}); suba pelo Studio.")

    no_ar = priv == "public" or bool(agendar)
    marcar(doc, pasta, "youtube", status="publicado" if no_ar else "privado_teste", id=vid, url=f"https://youtu.be/{vid}",
           data=datetime.date.today().isoformat(), origem="github-actions", sha256=h, no_ar_em=agendar or None)
    salvar_registro(doc)
    if publico and not no_ar:
        print(f"::warning::Pedi PÚBLICO mas o YouTube deixou como '{priv}'. Projeto da API sem verificação do Google "
              "trava envios como privado; publique pelo Studio ou peça a auditoria da API.")
    print(f"OK enviado como {priv.upper()}{' (entra no ar ' + agendar + ' UTC)' if agendar else ''}: https://youtu.be/{vid}")


def enviar_video(tk, mp4, meta, publico=False, notificar=False):
    """Upload retomável. Só fica público com publico=True; devolve (id, privacidade que o YouTube gravou).
    notificar=True: aparece no feed de inscrições e notifica inscritos. Todo envio (longo e Short) vai
    com aviso (pedido do Patrick, 2026-11-15); só o upload de teste privado vai sem."""
    meta["status"]["privacyStatus"] = "public" if publico else "private"
    tam = os.path.getsize(mp4)
    req = urllib.request.Request(
        f"{API_UP}/videos?uploadType=resumable&part=snippet,status&notifySubscribers={'true' if notificar else 'false'}", data=json.dumps(meta).encode(),
        headers={"Authorization": f"Bearer {tk}", "Content-Type": "application/json; charset=UTF-8",
                 "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(tam)})
    try:
        destino = urllib.request.urlopen(req, timeout=60).headers["Location"]
        print(f"Enviando {os.path.basename(mp4)} ({tam / 1e6:.0f} MB) como {meta['status']['privacyStatus']}...", flush=True)
        with open(mp4, "rb") as f:
            up = urllib.request.Request(destino, data=f, method="PUT",
                                        headers={"Authorization": f"Bearer {tk}", "Content-Type": "video/mp4",
                                                 "Content-Length": str(tam)})
            resp = json.load(urllib.request.urlopen(up, timeout=3600))
    except urllib.error.HTTPError as e:
        sys.exit(f"ERRO no envio (HTTP {e.code}): {e.read().decode(errors='replace')[:500]}")
    return resp["id"], resp.get("status", {}).get("privacyStatus", "?")


if __name__ == "__main__":
    main()
