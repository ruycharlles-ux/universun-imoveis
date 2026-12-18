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
 dict(slug="apartamento-edificio-porto-ibituruna", codigo="202502",
  titulo="Apartamento 3 Quartos – Edifício Porto", local="Ibituruna · Montes Claros – MG",
  preco="R$ 650.000", tipo="Apartamento",
  specs=[("Área privativa","164 m²"),("Quartos","3 (1 suíte)"),("Banheiros","3"),("Vagas","2")],
  desc=["Apartamento de 164 m² no Edifício Porto, no Ibituruna, zona sul de Montes Claros, perto do Ibituruna Shopping.",
        "São 3 quartos (1 suíte), 3 banheiros, sala, escritório que serve de home office, cozinha com copa e despensa, área de serviço, móveis planejados e 2 vagas de garagem. O prédio tem área de lazer com SPA e hidromassagem. Condomínio de R$ 220. Aceita permuta."],
  itens=["Móveis planejados","Escritório para home office","SPA com hidromassagem","2 vagas de garagem","Perto do Ibituruna Shopping","Aceita permuta"],
  fotos=[CDN+f for f in ["202503161933087115.png","202503161933136589.png","202503161933188744.png","202503161933224406.png","202503161933301114.png","202503161933256181.png","202503161933337415.png","202503161933436954.png","202503161933102565.png","20250316193316659.png","202503161933274894.png","202503161933362743.png","202503161933388554.png"]],
  og=CDN+"202503161933087115.png"),
 dict(slug="cobertura-maracana", codigo="202501",
  titulo="Cobertura 2 Quartos – Maracanã", local="Maracanã · Montes Claros – MG",
  preco="R$ 300.000", tipo="Cobertura",
  specs=[("Área construída","118 m²"),("Quartos","2"),("Banheiros","2"),("Vaga","1")],
  desc=["Cobertura de 118 m² no último andar, no bairro Maracanã, em Montes Claros, com vista panorâmica definitiva para a cidade.",
        "São 2 quartos, 2 banheiros, sala ampla, cozinha planejada e espaço gourmet com ilha em granito e churrasqueira a carvão. Acabamento em porcelanato, ar-condicionado e móveis planejados. Rua tranquila, perto de supermercado, escola, farmácia e igreja. Condomínio de R$ 200."],
  itens=["Último andar com vista panorâmica","Espaço gourmet com churrasqueira","Cozinha planejada","Ar-condicionado","Acabamento em porcelanato"],
  fotos=[CDN+f for f in ["20250304212507415.png","202502182217283222.jpeg","202502182217312884.jpeg","202503042124095337.png","202503042126506420.png","202503042128254012.png","202503042127054242.png","202503042127219377.png","202503042126351989.png","202503042126006183.png","202503042126142028.png","202503042125417785.png"]],
  og=CDN+"20250304212507415.png"),
 dict(slug="apartamento-cidade-nova", codigo="202504",
  titulo="Apartamento 3 Quartos – Cidade Nova", local="Cidade Nova · Montes Claros – MG",
  preco="R$ 280.000", tipo="Apartamento",
  specs=[("Área privativa","89 m²"),("Quartos","3 (1 suíte)"),("Banheiros","2"),("Vaga","1")],
  desc=["Apartamento de 89 m² no 2º andar do Edifício Palmeiras, no bairro Cidade Nova, perto do Shopping Montes Claros e do terminal rodoviário.",
        "São 3 quartos (1 suíte) com armários planejados, sala ampla para dois ambientes, cozinha planejada, banheiro social e área de serviço independente. Ambientes bem iluminados e ventilados, em rua tranquila e de fácil acesso."],
  itens=["Armários planejados nos quartos","Sala para dois ambientes","Cozinha planejada","Área de serviço independente","Perto do Shopping Montes Claros"],
  fotos=[CDN+f for f in ["202507112218312151.jpg","202507112218323435.jpg","202507112218324642.jpg","202507112218327356.jpg","20250711221832164.jpg","202507112218333558.jpg","202507112218335214.jpg","202507131629335367.png","20250713162936703.png","202507131629374685.jpeg","20250713162938883.png","202507131629383988.png","202507131629394596.png","202507131629401709.png","20250713162940390.png","202507131629416984.png","202507131629427248.png"]],
  og=CDN+"202507112218312151.jpg"),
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
