"""Lista os vídeos longos que ainda NÃO têm miniatura feita no Google Flow.

Uso: py -3 automacao/miniaturas_pendentes.py
  Olha todos os longos (videos/...) que estão 'pronto' no fila/fila.json ou já publicados no YouTube
  (publicados.json). Pendente = <video>/youtube/ tem prompt-flow.txt e NÃO tem miniatura-flow.ok.
  O arquivo miniatura-flow.ok só é criado DEPOIS que a miniatura do Google Flow virou thumbnail.jpg
  (e, se o vídeo já está no YouTube, depois do workflow "Trocar miniatura" dar OK). Nunca crie ele à mão
  para uma miniatura feita por código (2026-12-02: vários longos tinham thumbnail-codigo.jpg = cópia da
  própria miniatura de código e por isso nunca foram trocados).
  Cena (2026-11-17): item 'pronto' cujo <video>/youtube/ tem prompt-flow-cena.txt e a pasta não tem abertura.jpg.
  Imprime uma pasta por linha, do vídeo mais novo para o mais velho:
  "<pasta> <status> <youtube_id ou -> <o que falta: miniatura,cena>". Nada impresso = nada a fazer.
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import RAIZ


def numero(pasta):
    m = re.match(r"videos/(\d+)", pasta)
    return int(m.group(1)) if m else 0


def main():
    fila = json.load(open(os.path.join(RAIZ, "fila", "fila.json"), encoding="utf-8"))
    reg = json.load(open(os.path.join(RAIZ, "publicados.json"), encoding="utf-8")).get("videos", {})
    pastas = {}
    for it in fila.get("itens", []):
        if it.get("video") and it.get("status") == "pronto":
            pastas[it["video"]] = "pronto"
    for pasta, v in reg.items():
        if pasta.startswith("videos/") and (v.get("youtube") or {}).get("status") == "publicado":
            pastas.setdefault(pasta, "publicado")
    for pasta in sorted(pastas, key=numero, reverse=True):
        st = pastas[pasta]
        yt = os.path.join(RAIZ, pasta, "youtube")
        falta = []
        if os.path.exists(os.path.join(yt, "prompt-flow.txt")) and not os.path.exists(os.path.join(yt, "miniatura-flow.ok")):
            falta.append("miniatura")
        if st == "pronto" and os.path.exists(os.path.join(yt, "prompt-flow-cena.txt")) \
                and not os.path.exists(os.path.join(RAIZ, pasta, "abertura.jpg")):
            falta.append("cena")
        if falta:
            vid = (reg.get(pasta, {}).get("youtube") or {}).get("id") or "-"
            print(pasta, st, vid, ",".join(falta))


if __name__ == "__main__":
    main()
