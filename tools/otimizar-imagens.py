#!/usr/bin/env python3
"""
Gera as versões otimizadas da foto de uma obra para a Universiarte.

A partir de UMA foto original (quanto maior, melhor), cria:
  - obra-480 / obra-800 / obra-1280 (.jpg e .webp), na proporção original;
    usadas no card do acervo, no destaque da home e na página da obra
  - og.jpg (1200x630): a imagem que aparece quando o link é compartilhado
    no WhatsApp, Instagram, Facebook etc.

Uso (rode da pasta do site):
    py tools/otimizar-imagens.py FOTO.jpg obras/nome-da-obra
    py tools/otimizar-imagens.py DETALHE.jpg obras/nome-da-obra --nome detalhe-1

Requer Pillow:  py -m pip install Pillow
"""

import argparse
import os
import sys

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Pillow não instalado. Rode:  py -m pip install Pillow")

LARGURAS = [480, 800, 1280]
QUALIDADE = 80


def salvar(img, caminho_base, qualidade=QUALIDADE):
    jpg, webp = caminho_base + ".jpg", caminho_base + ".webp"
    img.save(jpg, "JPEG", quality=qualidade, optimize=True, progressive=True)
    img.save(webp, "WEBP", quality=qualidade, method=6)
    return os.path.getsize(jpg) // 1024, os.path.getsize(webp) // 1024


def cortar_centro(img, proporcao):
    w, h = img.size
    if w / h > proporcao:
        nw = round(h * proporcao)
        return img.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    nh = round(w / proporcao)
    return img.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("foto", help="foto original da obra")
    ap.add_argument("pasta", help="pasta da obra, ex: obras/turno-da-noite")
    ap.add_argument("--nome", default="obra",
                    help="prefixo dos arquivos (padrão: obra). Use p/ fotos extras, ex: detalhe-1")
    args = ap.parse_args()

    if not os.path.isfile(args.foto):
        sys.exit(f"Foto não encontrada: {args.foto}")
    os.makedirs(args.pasta, exist_ok=True)

    base = ImageOps.exif_transpose(Image.open(args.foto)).convert("RGB")
    print(f"Original: {base.width}x{base.height}")

    larguras = [w for w in LARGURAS if w <= base.width] or [base.width]
    for w in larguras:
        h = round(base.height * w / base.width)
        kb_jpg, kb_webp = salvar(base.resize((w, h), Image.LANCZOS),
                                 os.path.join(args.pasta, f"{args.nome}-{w}"))
        print(f"   {args.nome}-{w}   {w}x{h}   jpg {kb_jpg}KB   webp {kb_webp}KB")

    if args.nome == "obra":
        og = cortar_centro(base, 1200 / 630).resize((1200, 630), Image.LANCZOS)
        og.save(os.path.join(args.pasta, "og.jpg"), "JPEG", quality=82, optimize=True, progressive=True)
        print("   og.jpg        1200x630 (compartilhamento)")

    maior = larguras[-1]
    print(f"\nNo HTML use width=\"{maior}\" height=\"{round(base.height * maior / base.width)}\" "
          "(a proporção é o que importa).")


if __name__ == "__main__":
    main()
