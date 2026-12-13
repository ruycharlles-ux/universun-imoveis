# Gera as páginas individuais dos imóveis (rodar: python gerar_paginas.py)
import json, urllib.parse
WA="5538999643928"
CDN="https://imgs1.cdn-imobibrasil.com.br/imagens/imoveis/"
SITE="https://www.universunimoveis.com/"
imoveis=[
 dict(slug="sala-comercial-edificio-athenas", codigo="202505",
  titulo="Sala Comercial 603 – Edifício Athenas", local="Centro · Montes Claros – MG",
  preco="R$ 220.000", preco_de="R$ 250.000", desconto="12%", tipo="Sala comercial", vendido=True,
  specs=[("Área privativa","53 m²"),("Andar","6º"),("Banheiro","1"),("Localização","Centro")],
  desc=["Sala comercial no 6º andar do Edifício Athenas (Athenas Max Center), no Centro de Montes Claros.",
        "São 53 m² privativos com divisória em drywall que cria uma recepção/sala de espera independente, além de banheiro privativo. Ideal para consultório, escritório de advocacia, contabilidade ou investimento para locação."],
  itens=["Divisória em drywall para recepção","Banheiro privativo","6º andar","Localização central"],
  fotos=[f"fotos/sala-athenas/sala-603-{i:02d}.jpg" for i in [2,1]+list(range(3,16))],
  og="https://www.universunimoveis.com/fotos/sala-athenas/sala-603-02.jpg"),
 dict(slug="lote-terras-alphaville", codigo="202503",
  titulo="Lote em Condomínio Fechado – Terras Alphaville", local="Residencial Terras Alphaville · Montes Claros – MG",
  preco="R$ 260.000", preco_de="R$ 300.000", desconto="13%", tipo="Lote em condomínio",
  specs=[("Área total","334,80 m²"),("Tipo","Lote residencial"),("Condomínio","Fechado"),("Bairro","Terras Alphaville")],
  desc=["Lote de 334,80 m² no Residencial Terras Alphaville, condomínio fechado em Montes Claros.",
        "Oportunidade para construir sua casa de médio ou alto padrão dentro de condomínio fechado, ou para investir."],
  itens=["Condomínio fechado","334,80 m² de área total"],
  fotos=[CDN+"202503162231542312.jpg",CDN+"202503162232032728.jpg"],
  og=CDN+"202503162231542312.jpg"),
]
tpl=open("_modelo_imovel.html",encoding="utf-8").read()
for im in imoveis:
    msg=f"Olá, Ruy! Vi no site o imóvel {im['titulo']} (cód. {im['codigo']}) e gostaria de mais informações."
    wa=f"https://wa.me/{WA}?text="+urllib.parse.quote(msg)
    specs="".join(f'<div class="spec"><span>{a}</span><strong>{b}</strong></div>' for a,b in im["specs"])
    desc="".join(f"<p>{p}</p>" for p in im["desc"])
    itens="".join(f"<li>{x}</li>" for x in im["itens"])
    thumbs="".join(f'<img src="{f}" alt="Foto {i+1}" loading="lazy" data-i="{i}" />' for i,f in enumerate(im["fotos"]))
    vendido=im.get("vendido",False)
    if vendido:  # tarja VENDIDA só no visual; os arquivos das fotos não mudam
        thumbs="".join(f'<span class="mini-vendida"><img src="{f}" alt="Foto {i+1}" loading="lazy" data-i="{i}" /></span>' for i,f in enumerate(im["fotos"]))
    preco_html=im["preco"]
    if im.get("preco_de"):
        preco_html=f'<span class="selo-desconto">Preço reduzido · -{im["desconto"]}</span><span class="preco-de">De {im["preco_de"]}</span><span class="preco-por">Por {im["preco"]}</span>'
    if vendido:
        preco_html='<span class="selo-vendida">Vendida</span>'+preco_html
    tarja='<span class="tarja-vendida" aria-label="Imóvel vendido">VENDIDA</span>' if vendido else ""
    aviso='<p class="aviso-vendido">Este imóvel já foi vendido. Fale com o corretor para conhecer opções parecidas.</p>' if vendido else ""
    html=(tpl.replace("{{TARJA}}",tarja).replace("{{AVISO_VENDIDO}}",aviso).replace("{{PRECO_HTML}}",preco_html).replace("{{TITULO}}",im["titulo"]).replace("{{LOCAL}}",im["local"]).replace("{{PRECO}}",im["preco"])
      .replace("{{CODIGO}}",im["codigo"]).replace("{{TIPO}}",im["tipo"]).replace("{{SPECS}}",specs).replace("{{DESC}}",desc)
      .replace("{{ITENS}}",itens).replace("{{THUMBS}}",thumbs).replace("{{FOTO1}}",im["fotos"][0])
      .replace("{{FOTOS_JSON}}",json.dumps(im["fotos"])).replace("{{WA}}",wa))

    # --- SEO: canonical, imagem absoluta e dados estruturados ---
    canonical = SITE + f"imovel-{im['slug']}.html"
    og_image = im["og"]
    jsonld = json.dumps({
        "@context": "https://schema.org",
        "@type": "RealEstateListing",
        "name": im["titulo"],
        "url": canonical,
        "description": " ".join(im["desc"]),
        "image": og_image,
        "offers": {"@type": "Offer", "price": im["preco"].replace("R$ ", "").replace(".", ""),
                   "priceCurrency": "BRL", "availability": "https://schema.org/SoldOut" if vendido else "https://schema.org/InStock"},
        "broker": {"@type": "RealEstateAgent", "name": "Universun Imóveis",
                   "telephone": "+5538999643928", "url": SITE},
        "address": {"@type": "PostalAddress", "addressLocality": "Montes Claros",
                    "addressRegion": "MG", "addressCountry": "BR"},
        "floorSize": {"@type": "QuantitativeValue",
                      "value": im["specs"][0][1].replace(" m²", "").replace(",", "."), "unitCode": "MTK"},
    }, ensure_ascii=False)
    html = (html.replace("{{CANONICAL}}", canonical).replace("{{OG_IMAGE}}", og_image)
               .replace("{{JSONLD}}", f'<script type="application/ld+json">\n{jsonld}\n</script>'))
    open(f"imovel-{im['slug']}.html", "w", encoding="utf-8").write(html)
    print("ok",im["slug"])
