"""Uso: python3 svg2png.py planta.svg planta.png [largura]. Precisa de playwright com chromium."""
import sys
from playwright.sync_api import sync_playwright
src,out,w=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 1500
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':w,'height':int(w*1.02)})
    pg.set_content('<body style="margin:0">'+open(src,encoding='utf-8').read()+'</body>'); pg.locator('svg').first.screenshot(path=out); b.close()
