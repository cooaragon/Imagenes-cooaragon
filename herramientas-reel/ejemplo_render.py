from playwright.sync_api import sync_playwright
import json,os
fps=25; D=[4.8,7.3,7.1,4.7,7.2]; T=sum(D); n=int(round(fps*T))
mouth=json.load(open('mouth.json'))
os.makedirs('frames',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.goto('file:///home/claude/reel3/anim6.html')
    pg.evaluate('(c)=>{window.CFG=c}',{'durs':D,'mouth':mouth})
    for i in range(n):
        pg.evaluate(f'render({i/fps})'); pg.screenshot(path=f'frames/f{i:04d}.jpg',type='jpeg',quality=92)
    b.close()
print(n,T)
