# Manutenção do site

Notas para quem cuida do site universiarte.com.br. É um site estático
(HTML + CSS + um pouco de JS), sem framework nem build: dá para editar no Bloco de Notas
ou no VS Code e publicar em qualquer hospedagem.

Foi construída a partir da *Galeria Coletiva* (`Downloads\galeria-artistas`), mantendo o
que ela tinha de bom: fontes no próprio site, imagens responsivas em WebP/JPEG e a parte
de SEO (o que aparece no Google e no WhatsApp).

## Estrutura

```
index.html                  home: destaque, acervo, o artista, como adquirir, contato
obras/turno-da-noite/       página da obra + imagens otimizadas
obras/_modelo/              molde para cadastrar uma obra nova (não é publicado)
404.html                    página de "não encontrado"
assets/css/style.css        todo o visual (cores no topo, em :root)
assets/js/main.js           menu do celular, animações, zoom da obra, compartilhar
assets/fonts/               Cinzel + Montserrat
tools/otimizar-imagens.py   gera os tamanhos de imagem a partir de uma foto
CNAME, robots.txt, sitemap.xml
```

## Ver no computador

```
py -m http.server 8080
```

Depois abra http://localhost:8080. Abrir o `index.html` direto com dois cliques também
funciona, mas os links das obras (que terminam em `/`) só funcionam pelo servidor.

## Cadastrar uma obra nova

1. **Imagens** — da pasta do site:
   ```
   py tools/otimizar-imagens.py "C:\caminho\da\FOTO.jpg" obras/nome-da-obra
   ```
   Isso cria `obra-480/800/1280` (.jpg e .webp) e o `og.jpg` (a imagem que aparece
   quando alguém compartilha o link). Anote o `width`/`height` que o script mostra no
   final. Use nomes de pasta em minúsculas, sem acento e com hífen.

2. **Página** — copie `obras/_modelo/index.html` para `obras/nome-da-obra/` e troque tudo
   que estiver em MAIÚSCULAS. A situação da obra se troca na classe do selo:
   `status-disponivel` (Disponível), `status-consulta` (Sob consulta), `status-vendida` (Vendida).

3. **Home** — no `index.html`, copie o bloco `<a class="work-card" ...>` do Turno da Noite
   e cole no lugar de um dos blocos `work-card is-soon` (as vagas "Próxima obra").
   Troque o link, os caminhos das imagens, o nome, o selo, a linha de técnica e ano
   (ex.: `Impasto e resina sobre MDF · 2026`) e o preço em `card-price` (ex.: `R$ 2.500`).
   O selo "Obra nº 1" (`status-premiada`) é só do Turno da Noite; nas outras use
   `status-disponivel` ou `status-vendida`. Nome do artista no site: **Luis Martins**.

4. **Sitemap** — acrescente um bloco `<url>` da obra nova no `sitemap.xml`.

## Pendências: conferir antes de divulgar

- **Dimensões:** a linha está comentada na ficha; é só tirar o `<!-- -->` e preencher.
- **Texto "O artista"** na home: revise e ajuste com a sua voz.

## Preço do Turno da Noite (âncora)

**R$ 50.000**, em 3 lugares marcados com o comentário `PREÇO:`: o `.price` em
`obras/turno-da-noite/index.html` e, no `index.html`, a legenda do destaque e o
`card-price` do acervo. Se mudar, mude nos 3. É o carro-chefe e serve de âncora para as
obras novas (faixa de R$ 2.500 a R$ 3.500). Lembre: preço publicado vale como oferta.

## Publicar (GitHub Pages, gratuito)

Repositório: https://github.com/lfmartins820/Universiarte (a pasta `.claude` fica de
fora pelo `.gitignore`; o `_config.yml` impede que o README, este arquivo e a pasta `tools`
sejam publicados).

1. Para atualizar o site depois de editar: `git add -A`, `git commit -m "o que mudou"`, `git push`.
2. Em **Settings → Pages**: *Deploy from a branch*, branch `main`, pasta `/ (root)`.
3. O arquivo `CNAME` já diz ao GitHub que o domínio é `universiarte.com.br`.

## Apontar o domínio (Registro.br)

No painel do Registro.br → domínio `universiarte.com.br` → **DNS** → editar zona:

| Tipo  | Nome  | Valor                      |
|-------|-------|----------------------------|
| A     | (vazio) | 185.199.108.153          |
| A     | (vazio) | 185.199.109.153          |
| A     | (vazio) | 185.199.110.153          |
| A     | (vazio) | 185.199.111.153          |
| CNAME | www   | lfmartins820.github.io     |

Depois, em **Settings → Pages**, confirme o domínio e marque **Enforce HTTPS** quando o
certificado for emitido (pode levar até 24 h).

Por fim, cadastre o site no [Google Search Console](https://search.google.com/search-console)
e envie o `sitemap.xml`.

## Por que o site é rápido (não desfaça sem querer)

- Imagens com `srcset`/`sizes`: o celular baixa a versão de 800 px, não a de 1280.
- WebP com JPEG de reserva, via `<picture>`.
- `width`/`height` em toda imagem: evita que a página "pule" enquanto carrega.
- O topo da página aparece por animação CSS, sem esperar o JavaScript.
- Fontes servidas pelo próprio site, sem depender do Google Fonts.
