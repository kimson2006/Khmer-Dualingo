# words.txt -> words.js + audio.mp3 (audio/ ist nur Zwischenspeicher). Neue Wörter immer am Ende eines Themas anfügen (IDs bleiben stabil).
import asyncio, hashlib, json, os, edge_tts
units=[]
for l in open('words.txt',encoding='utf8'):
    l=l.strip()
    if l.startswith('#'):
        k,n=l[1:].strip().split('|'); k=k.replace('ö','o'); units.append(dict(id=k,name=n,words=[]))
    elif l:
        de,ch,km,la=l.split('|'); u=units[-1]
        u['words'].append(dict(id=f"{u['id']}{len(u['words'])+1:02}",de=de,ch=ch,km=km,la=la))
async def main():
    s=asyncio.Semaphore(4)
    async def one(w):
        p=f"audio/{w['id']}.mp3"
        if os.path.exists(p) and os.path.getsize(p)>2000: return
        async with s:
            for i in range(5):
                try: await edge_tts.Communicate(w['km'],'km-KH-SreymomNeural',rate='-10%').save(p); return
                except Exception as e: await asyncio.sleep(2+i*2)
            print('FEHLT',w)
    await asyncio.gather(*(one(w) for u in units for w in u['words']))
os.makedirs('audio',exist_ok=True)
asyncio.run(main())
# Alle Aufnahmen hintereinander in audio.mp3; a = [Startbyte, Endbyte]
with open('audio.mp3','wb') as f:
    for u in units:
        for w in u['words']:
            s=f.tell(); f.write(open(f"audio/{w['id']}.mp3",'rb').read()); w['a']=[s,f.tell()]
v=hashlib.md5(open('audio.mp3','rb').read()).hexdigest()[:8]
open('words.js','w',encoding='utf8').write(f"const AUDIO='audio.mp3?v={v}';\n"+'const UNITS=[\n'+',\n'.join('{id:%s,name:%s,words:[\n%s]}'%(json.dumps(u['id']),json.dumps(u['name'],ensure_ascii=False),',\n'.join(json.dumps(w,ensure_ascii=False) for w in u['words'])) for u in units)+'];\n')
print(sum(len(u['words']) for u in units),'Wörter',len(os.listdir('audio')),'Audio')
