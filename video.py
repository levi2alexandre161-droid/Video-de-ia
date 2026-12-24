#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Motor de vídeo vertical. História ficcional original de Pedra Branca.
Instalação: python -m pip install edge-tts playwright
            python -m playwright install chromium
FFmpeg e FFprobe devem estar no PATH. A narração requer internet.
Execução: python video.py
A renderização é offline após a síntese de voz; 60 quadros distintos por segundo.
"""
CENAS = [
    dict(id=1,duracao=6,fala='Na vila de Pedra Branca, existia um farol que ninguém ousava visitar depois da meia-noite.',fundo='mar',cenario='farol',foreground='rochas',camera={'zoom':1.10,'pan':-35},luz='#83b6cc'),
    dict(id=2,duracao=5,fala='Diziam que sua luz continuava girando, mesmo depois de décadas sem energia.',fundo='mar',cenario='farol',foreground='chuva',camera={'zoom':1.23,'pan':40},luz='#e8c78b'),
    dict(id=3,duracao=5,fala='Até que Miguel recebeu uma carta, assinada pelo antigo guardião desaparecido.',fundo='noite',cenario='carta',foreground='poeira',camera={'zoom':1.15,'pan':-20},luz='#e0b879'),
    dict(id=4,duracao=5,fala='A mensagem dizia apenas: venha sozinho, antes que a luz encontre você.',fundo='noite',cenario='carta',foreground='poeira',camera={'zoom':1.32,'pan':25},luz='#b98d69'),
    dict(id=5,duracao=5,fala='Naquela noite, ele atravessou a trilha entre as pedras, ouvindo passos atrás de si.',fundo='mar',cenario='trilha',foreground='rochas',camera={'zoom':1.15,'pan':45},luz='#7697b9'),
    dict(id=6,duracao=5,fala='Quando chegou ao farol, a porta estava aberta. Mas não havia ninguém.',fundo='mar',cenario='entrada',foreground='chuva',camera={'zoom':1.25,'pan':-25},luz='#83b6cc'),
    dict(id=7,duracao=5,fala='Lá dentro, encontrou fotografias de pessoas que haviam desaparecido na vila.',fundo='interior',cenario='fotos',foreground='poeira',camera={'zoom':1.18,'pan':35},luz='#c3a178'),
    dict(id=8,duracao=5,fala='A última fotografia era dele. E tinha sido tirada naquela mesma noite.',fundo='interior',cenario='fotos',foreground='poeira',camera={'zoom':1.35,'pan':-25},luz='#c77f69'),
    dict(id=9,duracao=5,fala='De repente, uma voz chamou seu nome, vindo do alto da escada.',fundo='interior',cenario='escada',foreground='poeira',camera={'zoom':1.23,'pan':20},luz='#8c9cb7'),
    dict(id=10,duracao=5,fala='Miguel subiu e encontrou uma porta de ferro, marcada com seu próprio nome.',fundo='interior',cenario='porta',foreground='poeira',camera={'zoom':1.17,'pan':-30},luz='#b6a17d'),
    dict(id=11,duracao=5,fala='Uma chave estava no chão. Do outro lado, alguém começou a bater.',fundo='interior',cenario='chave',foreground='poeira',camera={'zoom':1.28,'pan':20},luz='#d2aa72'),
    dict(id=12,duracao=6,fala='Mas quando ele girou a fechadura, a luz apagou... comente para parte dois.',fundo='interior',cenario='porta',foreground='poeira',camera={'zoom':1.35,'pan':0},luz='#d2aa72'),
]

import asyncio
import base64
import json
import math
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import edge_tts
from playwright.async_api import async_playwright

W,H,FPS=1080,1920,60
VOICE='pt-BR-AntonioNeural'
RATE='-5%'
OUT=Path(__file__).resolve().parent/'saida_final.mp4'

HTML=r'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><style>
html,body{margin:0;background:#000;overflow:hidden}canvas{display:block}
</style><canvas id="c" width="1080" height="1920"></canvas><script>
const c=document.getElementById('c'),g=c.getContext('2d'),W=1080,H=1920;
const layers=Array.from({length:3},()=>{let a=document.createElement('canvas');a.width=W;a.height=H;return a});
const [bg,mid,fg]=layers.map(a=>a.getContext('2d'));
function rand(i){let x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)}
function poly(q,p,color){q.fillStyle=color;q.beginPath();p.forEach(([x,y],i)=>i?q.lineTo(x,y):q.moveTo(x,y));q.closePath();q.fill()}
function rect(q,x,y,w,h,color){q.fillStyle=color;q.fillRect(x,y,w,h)}
function ellipse(q,x,y,rx,ry,color){q.fillStyle=color;q.beginPath();q.ellipse(x,y,rx,ry,0,0,Math.PI*2);q.fill()}
function glow(q,x,y,r,color){let a=q.createRadialGradient(x,y,0,x,y,r);a.addColorStop(0,color);a.addColorStop(1,'transparent');q.fillStyle=a;q.fillRect(x-r,y-r,r*2,r*2)}
function line(q,x,y,X,Y,color,w=2){q.strokeStyle=color;q.lineWidth=w;q.beginPath();q.moveTo(x,y);q.lineTo(X,Y);q.stroke()}
function gradient(q,a,b){let d=q.createLinearGradient(0,0,0,H);d.addColorStop(0,a);d.addColorStop(1,b);rect(q,0,0,W,H,d)}
function person(q,x,y,s,t,lit){q.save();q.translate(x,y);q.scale(s,s);let b=Math.sin(t*2.1)*3;q.translate(0,b);ellipse(q,0,6,43,12,'#0008');poly(q,[[-27,-115],[-19,-5],[-5,-5],[0,-85],[10,-5],[25,-5],[28,-115]],'#080c13');ellipse(q,0,-145,39,65,'#111924');ellipse(q,0,-222,27,35,'#0a1018');q.strokeStyle=lit;q.globalAlpha=.35;q.lineWidth=3;q.beginPath();q.arc(0,-222,27,3.5,5.2);q.stroke();q.globalAlpha=1;let blink=(t%4.7)<.12; if(!blink){ellipse(q,-8,-223,2.5,1.8,'#a8b5bd');ellipse(q,8,-223,2.5,1.8,'#a8b5bd')}let a=Math.sin(t*1.7)*8;line(q,-29,-170,-43+a,-95,'#101721',17);line(q,29,-170,42-a,-95,'#101721',17);q.restore()}
function door(q,x,y,w,h,lit){rect(q,x-25,y-25,w+50,h+50,'#080b10');let d=q.createLinearGradient(x,y,x+w,y);d.addColorStop(0,'#222b32');d.addColorStop(.5,'#485058');d.addColorStop(1,'#161c23');rect(q,x,y,w,h,d);for(let i=0;i<9;i++){line(q,x+i*w/9,y,x+i*w/9,y+h,'#101820',4)}for(let j=0;j<3;j++)rect(q,x,y+70+j*h/3,w,12,'#101820');ellipse(q,x+w*.78,y+h*.56,18,23,lit);ellipse(q,x+w*.78,y+h*.56,5,9,'#05080a')}
function lighthouse(q,t,lit){poly(q,[[380,1250],[445,540],[625,540],[700,1250]],'#303d49');for(let i=0;i<7;i++)line(q,430-i*7,650+i*85,640+i*7,650+i*85,'#192530',5);rect(q,425,445,220,105,'#111a25');rect(q,445,460,180,65,lit);poly(q,[[405,445],[535,350],[665,445]],'#0a1018');rect(q,495,1100,80,150,'#090f18');let a=Math.sin(t*.8);poly(q,[[535,490],[535+a*1500,180],[535+a*1500,790]],'#f5d99919');glow(q,535,490,170,'#f5d99955')}
function background(s,t){if(s.fundo==='mar'){gradient(bg,'#07101f','#314a5b');ellipse(bg,810,320,95,95,'#9caeb9');glow(bg,810,320,250,'#b4c9dc20');poly(bg,[[0,850],[220,760],[420,890],[700,770],[1080,880],[1080,1920],[0,1920]],'#152b3b');for(let i=0;i<55;i++){let y=900+i*17,x=rand(i)*1080;line(bg,x+Math.sin(t+i)*20,y,x+80+rand(i+9)*180,y,'#7397ad30',2+i/25)}}else{gradient(bg,'#080d17','#29323c');for(let i=0;i<12;i++)line(bg,i*110,0,i*110-130,H,'#090e16',5);for(let j=0;j<15;j++)line(bg,0,j*140,W,j*140,'#101720',4);glow(bg,540,660,650,s.luz+'30')}}
function scene(s,t){let l=s.luz;switch(s.cenario){case 'farol':lighthouse(mid,t,l);poly(mid,[[0,1370],[220,1190],[490,1260],[770,1150],[1080,1360],[1080,H],[0,H]],'#101a23');person(mid,240,1500,1.2,t,l);break;case 'trilha':lighthouse(mid,t,l);poly(mid,[[0,H],[430,1250],[610,1250],[1080,H]],'#4c4c49');person(mid,530,1510,1.7,t,l);break;case 'entrada':case 'porta':door(mid,290,470,500,850,l);person(mid,420,1510,1.5,t,l);if(s.id===10){mid.fillStyle=l;mid.font='bold 42px sans-serif';mid.textAlign='center';mid.fillText('MIGUEL',540,620)}if(s.id===12){let k=Math.min(1,t/2);line(mid,465,1240,650,946-k*20,'#141b23',25);ellipse(mid,650,946-k*20,13,15,'#a08a64')}break;case 'carta':mid.save();mid.translate(540,850);mid.rotate(-.09);rect(mid,-330,-260,660,520,'#bba37b');rect(mid,-310,-240,620,480,'#d8c4a0');mid.fillStyle='#49382e';mid.font='italic 36px Georgia';mid.textAlign='center';['Pedra Branca','Venha sozinho.','Antes que a luz','encontre você.'].forEach((v,i)=>mid.fillText(v,0,-120+i*78));mid.restore();person(mid,230,1500,1.3,t,l);break;case 'fotos':for(let i=0;i<6;i++){let x=125+(i%3)*290,y=480+Math.floor(i/3)*350;rect(mid,x,y,245,300,'#776b57');rect(mid,x+13,y+13,219,274,'#b5b1a0');ellipse(mid,x+122,y+105,45,55,'#343c40');ellipse(mid,x+122,y+220,82,72,'#343c40');if(i===5&&s.id===8){mid.strokeStyle='#b93b36';mid.lineWidth=9;mid.strokeRect(x,y,245,300)}}person(mid,520,1570,1.4,t,l);break;case 'escada':for(let i=0;i<13;i++){let y=1450-i*65,w=800-i*42;poly(mid,[[540-w/2,y],[540+w/2,y],[540+w/2-25,y-35],[540-w/2+25,y-35]],'#46515a');rect(mid,540-w/2,y,w,30,'#151e27')}person(mid,530,1450,1.5,t,l);break;case 'chave':door(mid,320,350,440,760,l);ellipse(mid,540,1300,240,95,'#0b1119');mid.save();mid.translate(540,1300);mid.rotate(-.3);mid.strokeStyle='#d8b66b';mid.lineWidth=20;mid.beginPath();mid.arc(-95,0,48,0,Math.PI*2);mid.stroke();line(mid,-47,0,145,0,'#d8b66b',20);line(mid,100,0,100,42,'#d8b66b',20);line(mid,145,0,145,30,'#d8b66b',20);mid.restore();glow(mid,540,1300,190,'#e7bc5933');break}}
function foreground(s,t){fg.save();fg.filter='blur(7px)';if(s.foreground==='rochas'){poly(fg,[[0,1350],[170,1490],[250,H],[0,H]],'#050a12');poly(fg,[[1080,1420],[890,1580],[820,H],[1080,H]],'#050a12')}for(let i=0;i<15;i++){let x=(rand(i+80)*1500+t*(12+i%4*6))%1500-210,y=700+rand(i+90)*1150;glow(fg,x,y,100+rand(i+12)*220,'#a9c2ce12')}fg.restore();for(let i=0;i<75;i++){let x=(rand(i+300)*W+t*(s.foreground==='chuva'?90:12))%W,y=(rand(i+400)*H+t*(s.foreground==='chuva'?620:18))%H;if(s.foreground==='chuva')line(fg,x,y,x-12,y-45,'#b2cddd30',2);else ellipse(fg,x,y,1+rand(i)*3,1+rand(i)*3,'#d7e1e34a')}}
function composite(a,z,x,y){g.save();g.translate(W/2+x,H/2+y);g.scale(z,z);g.drawImage(a,-W/2,-H/2);g.restore()}
function captions(words,active){if(!words.length)return;g.save();g.font='900 66px Arial, sans-serif';while(words.reduce((a,w)=>a+g.measureText(w).width,0)+(words.length-1)*19>950){let n=parseInt(g.font.match(/\d+px/)[0]);g.font=`900 ${n-2}px Arial, sans-serif`}let widths=words.map(w=>g.measureText(w).width),x=(W-widths.reduce((a,b)=>a+b,0)-(words.length-1)*19)/2;g.textBaseline='middle';g.lineJoin='round';g.lineWidth=12;for(let i=0;i<words.length;i++){g.shadowColor='#000';g.shadowBlur=15;g.shadowOffsetY=8;g.strokeStyle='#101018';g.strokeText(words[i],x,1510);g.shadowBlur=0;g.shadowOffsetY=0;g.fillStyle=i===active?'#ffe34d':'#fff';g.fillText(words[i],x,1510);x+=widths[i]+19}g.restore()}
window.render=(s,t,d,words,active)=>{for(let q of [bg,mid,fg])q.clearRect(0,0,W,H);background(s,t);scene(s,t);foreground(s,t);rect(g,0,0,W,H,'#080b12');let p=t/d,z=1.06+(s.camera.zoom-1.06)*p,x=s.camera.pan*(p-.5),y=Math.sin(p*Math.PI)*-18;composite(layers[0],1.05+(z-1)*.45,x*.35,y*.35);composite(layers[1],z,x,y);composite(layers[2],1.08+(z-1)*1.3,x*1.5,y*1.5);let v=g.createRadialGradient(540,850,300,540,850,1100);v.addColorStop(0,'transparent');v.addColorStop(1,'#000b');rect(g,0,0,W,H,v);if(s.id===12){let blackout=Math.max(0,Math.min(1,(t-d*.42)*5));rect(g,0,0,W,H,`rgba(0,0,0,${blackout*.97})`)}captions(words,active);return c.toDataURL('image/jpeg',.94).split(',')[1]};
</script></html>'''


def run(*args):
    return subprocess.run([str(a) for a in args],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)


def duration(path):
    return float(run('ffprobe','-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1',path).stdout)


async def narrate(scene,folder):
    mp3=folder/f"{scene['id']:02}.mp3"
    marks=[]
    # WordBoundary is explicitly requested on current edge-tts releases.
    try:
        voice=edge_tts.Communicate(scene['fala'],VOICE,rate=RATE,boundary='WordBoundary')
    except TypeError:
        voice=edge_tts.Communicate(scene['fala'],VOICE,rate=RATE)
    with mp3.open('wb') as f:
        async for chunk in voice.stream():
            if chunk['type']=='audio': f.write(chunk['data'])
            elif chunk['type']=='WordBoundary':
                start=chunk['offset']/10_000_000
                marks.append((start,start+chunk['duration']/10_000_000,chunk['text']))
    length=duration(mp3)
    words=scene['fala'].split()
    if len(marks)==len(words):
        marks=[(a,b,w) for (a,b,_),w in zip(marks,words)]
    else:
        weights=[max(1,len(re.sub(r'\W','',w)))+2 for w in words]
        total=sum(weights);pos=0;marks=[]
        for w,weight in zip(words,weights):
            marks.append((length*pos/total,length*(pos+weight)/total,w));pos+=weight
    frames=math.ceil(max(scene['duracao'],length+.25)*FPS)
    wav=folder/f"{scene['id']:02}.wav"
    run('ffmpeg','-v','error','-y','-i',mp3,'-af','apad','-t',f'{frames/FPS:.9f}','-ar','48000','-ac','1','-c:a','pcm_s16le',wav)
    return frames,marks,wav


def subtitle(marks,t):
    if not marks or t<marks[0][0] or t>marks[-1][1]+.15:return [],-1
    index=0
    for i,(a,b,w) in enumerate(marks):
        if a<=t:index=i
        else:break
    start=(index//4)*4
    return [w for _,_,w in marks[start:start+4]],index-start


async def main():
    for binary in ('ffmpeg','ffprobe'):
        if not shutil.which(binary):raise RuntimeError(f'{binary} não encontrado no PATH')
    with tempfile.TemporaryDirectory(prefix='pedra_branca_') as tmp:
        folder=Path(tmp)
        tracks=[]
        for scene in CENAS:
            tracks.append(await narrate(scene,folder))
        manifest=folder/'audio.txt'
        manifest.write_text(''.join(f"file '{wav.name}'\n" for _,_,wav in tracks),encoding='utf-8')
        audio=folder/'audio.wav'
        run('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',manifest,'-c:a','pcm_s16le',audio)
        video=folder/'video.mp4'
        log=folder/'ffmpeg.log'
        async with async_playwright() as p:
            browser=await p.chromium.launch(headless=True,args=['--disable-dev-shm-usage'])
            try:
                page=await browser.new_page(viewport={'width':W,'height':H},device_scale_factor=1)
                await page.set_content(HTML)
                with log.open('wb') as errors:
                    proc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','image2pipe','-framerate',str(FPS),'-vcodec','mjpeg','-i','pipe:0','-an','-c:v','libx264','-crf','18','-preset','slow','-pix_fmt','yuv420p','-r',str(FPS),str(video)],stdin=subprocess.PIPE,stderr=errors)
                    try:
                        for scene,(frames,marks,_) in zip(CENAS,tracks):
                            for i in range(frames):
                                t=i/FPS
                                words,active=subtitle(marks,t)
                                encoded=await page.evaluate('args => window.render(...args)',[scene,t,frames/FPS,words,active])
                                await asyncio.to_thread(proc.stdin.write,base64.b64decode(encoded))
                        proc.stdin.close()
                        code=await asyncio.to_thread(proc.wait)
                        if code:raise RuntimeError(log.read_text(errors='replace'))
                    finally:
                        if proc.poll() is None:
                            proc.kill();proc.wait()
                        if not proc.stdin.closed:proc.stdin.close()
            finally:
                await browser.close()
        # O vídeo já foi codificado com os parâmetros exigidos; mux sem recodificação.
        final=folder/'final.mp4'
        run('ffmpeg','-v','error','-y','-i',video,'-i',audio,'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',final)
        shutil.copyfile(final,OUT)


if __name__=='__main__':
    asyncio.run(main())
