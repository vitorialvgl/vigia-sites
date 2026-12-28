import sys
import urllib.request
sites=[
    "https://drabarbarapitombeira.netlify.app",
    "https://leticiapsi.netlify.app",
    "https://holandapiercing.netlify.app",
    "https://portifolio-laisgl.netlify.app",
    "https://laco-game.vitorialvgl.workers.dev/"]
caiu = False
for site in sites:
    try:
        pedido= urllib.request.Request(site, headers={"User-Agent":"Mozilla/5.0"})
        resposta= urllib.request.urlopen(pedido, timeout=10) 
        print(site, "-> NO AR", resposta.status)
    except Exception as erro:
        print(site, "-> CAIU",erro)
        caiu = True 
if caiu:
  sys.exit(1)
        
