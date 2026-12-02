"""Capa (miniatura) dos Shorts: um quadro LIMPO do próprio vídeo, nunca o meio da transição SPLASH.

Problema (Patrick, 2026-12-02): a capa automática do YouTube/TikTok caía no meio do respingo de tinta
(amarelo/laranja/rosa cobrindo tudo). As que mostram a pergunta com as opções ficam ótimas.
Solução: pegar um quadro do começo do Short (1ª pergunta inteira, com a faixa da chamada "VALENDO!"),
conferindo que é um quadro parado (sem transição), e:
  - YouTube: subir como miniatura (thumbnails/set) logo depois do envio (publicar_youtube.py);
  - TikTok (post direto): video_cover_timestamp_ms nesse mesmo instante (tiktok.py).

Uso:
  python automacao/capa_short.py <video.mp4> <capa.jpg>        -> só gera a imagem (mostra o instante)
  python automacao/capa_short.py trocar <pasta> [<pasta> ...]  -> Shorts JÁ publicados: baixa o mp4 da Release
                                                                  video-<pasta>, gera a capa e troca no YouTube
  python automacao/capa_short.py trocar todos                  -> todos os Shorts com id no publicados.json
Precisa de ffmpeg (no PATH ou pelo pacote imageio-ffmpeg) e Pillow.
"""
import io, os, shutil, subprocess, sys, tempfile

TEMPOS = (1.0, 1.5, 2.0, 2.5, 3.0, 4.0)   # 1ª pergunta já está inteira desde o 1º quadro
LIMITE = 6.0                              # diferença média (0-255) acima disso = quadro em movimento/transição


def ffmpeg():
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        sys.exit("ERRO: falta o ffmpeg (instale ou pip install imageio-ffmpeg).")


def quadro(mp4, t):
    from PIL import Image
    r = subprocess.run([ffmpeg(), "-loglevel", "error", "-ss", f"{t:.3f}", "-i", mp4, "-frames:v", "1",
                        "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
    if r.returncode or not r.stdout:
        return None
    return Image.open(io.BytesIO(r.stdout)).convert("RGB")


def diferenca(a, b):
    from PIL import ImageChops, ImageStat
    pa, pb = a.resize((108, 192)), b.resize((108, 192))
    return sum(ImageStat.Stat(ImageChops.difference(pa, pb)).mean) / 3


def escolher(mp4):
    """Devolve (segundos, imagem) do 1º quadro parado entre os TEMPOS (ou o mais parado deles)."""
    melhor = None
    for t in TEMPOS:
        a, b = quadro(mp4, t), quadro(mp4, t + 0.2)
        if a is None or b is None:
            continue
        dif = diferenca(a, b)
        if dif <= LIMITE:
            return t, a
        if melhor is None or dif < melhor[0]:
            melhor = (dif, t, a)
    if melhor is None:
        sys.exit(f"ERRO: não consegui ler quadros de {mp4}")
    return melhor[1], melhor[2]


def salvar(img, saida):
    """JPEG até 2 MB (limite do YouTube), 1080x1920."""
    if img.width > 1080:
        img = img.resize((1080, round(img.height * 1080 / img.width)))
    for q in (92, 85, 78, 70):
        buf = io.BytesIO()
        img.save(buf, "JPEG", quality=q, optimize=True)
        if buf.tell() < 2 * 1024 * 1024 - 10_000:
            break
    with open(saida, "wb") as f:
        f.write(buf.getvalue())
    return saida


def gerar(mp4, saida):
    t, img = escolher(mp4)
    salvar(img, saida)
    return t


def enviar(tk, vid, jpg):
    import urllib.request
    from publicar_youtube import API_UP
    urllib.request.urlopen(urllib.request.Request(
        f"{API_UP}/thumbnails/set?videoId={vid}", data=open(jpg, "rb").read(),
        headers={"Authorization": f"Bearer {tk}", "Content-Type": "image/jpeg"}), timeout=120)


def trocar(pastas):
    """Shorts já publicados: mp4 da Release do GitHub -> capa -> miniatura no YouTube."""
    import urllib.error
    from comum import ler_registro, pasta_rel, status
    from publicar_youtube import token
    doc = ler_registro()
    if pastas == ["todos"]:
        pastas = [p for p, v in doc.get("videos", {}).items()
                  if p.startswith("shorts/") and (v.get("youtube") or {}).get("id")
                  and (v.get("youtube") or {}).get("status") in ("publicado", "privado_teste")]
    tk, erros = token(), 0
    saida = os.environ.get("CAPAS_DIR") or tempfile.mkdtemp(prefix="capas_")
    os.makedirs(saida, exist_ok=True)
    for pasta in [pasta_rel(p) for p in pastas]:
        vid = status(doc, pasta, "youtube").get("id")
        if not vid:
            print(f"::warning::{pasta}: sem id do YouTube no publicados.json")
            continue
        slug = pasta.replace("/", "-")
        tmp = tempfile.mkdtemp(prefix="mp4_")
        r = subprocess.run(["gh", "release", "download", f"video-{slug}", "--dir", tmp, "--pattern", "*.mp4"],
                           capture_output=True, text=True)
        mp4s = [os.path.join(tmp, f) for f in os.listdir(tmp) if f.endswith(".mp4")]
        if r.returncode or not mp4s:
            print(f"::warning::{pasta}: não achei o mp4 na Release video-{slug} ({r.stderr.strip()[:120]})")
            erros += 1
            continue
        jpg = os.path.join(saida, f"{slug}.jpg")
        t = gerar(mp4s[0], jpg)
        shutil.rmtree(tmp, ignore_errors=True)
        try:
            enviar(tk, vid, jpg)
            print(f"OK {pasta}: capa do segundo {t:.1f} em https://youtu.be/{vid}")
        except urllib.error.HTTPError as e:
            print(f"::error::{pasta}: YouTube recusou (HTTP {e.code}): {e.read().decode(errors='replace')[:300]}")
            erros += 1
    print(f"Capas salvas em {saida}")
    return erros


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    if len(sys.argv) >= 3 and sys.argv[1] == "trocar":
        sys.exit(1 if trocar(sys.argv[2:]) else 0)
    if len(sys.argv) == 3:
        print(f"capa do segundo {gerar(sys.argv[1], sys.argv[2]):.1f}: {sys.argv[2]}")
    else:
        sys.exit(__doc__)
