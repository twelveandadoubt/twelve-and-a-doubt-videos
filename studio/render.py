import sys,json,subprocess,base64,os
from playwright.sync_api import sync_playwright
v=sys.argv[1]; stills=[float(a) for a in sys.argv[2:]]
H=os.path.dirname(os.path.abspath(__file__))
m=json.load(open(f'{H}/{v}.json')); dur=m['dur']; fps=30
html=f"<html><body style='margin:0'><canvas id=c width=1080 height=1920></canvas><span style='font-family:Anton'>x</span><script>{open(H+'/lib.js').read()}\n{open(f'{H}/{v}.js').read()}\nsetWords({json.dumps(m['words'])});</script></body></html>"
open(f'{H}/out/{v}.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1080,'height':1920}); pg.on('pageerror',lambda e:print('ERR',e)); pg.goto(f'file://{H}/out/{v}.html'); pg.wait_for_timeout(600)
    get=lambda t:base64.b64decode(pg.evaluate("t=>{frame(t);return cv.toDataURL('image/jpeg',.94)}",t).split(',')[1])
    if stills:
        for i,t in enumerate(stills): open(f'{H}/out/{v}_{i:02d}.jpg','wb').write(get(t))
    else:
        f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','19','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p',f'{H}/out/{v}_silent.mp4'],stdin=subprocess.PIPE)
        for n in range(int(dur*fps)): f.stdin.write(get(n/fps))
        f.stdin.close(); f.wait()
    b.close()
