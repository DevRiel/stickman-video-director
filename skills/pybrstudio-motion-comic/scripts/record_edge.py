import asyncio,json,sys,edge_tts
from pathlib import Path
root=Path(sys.argv[1])
text=(root/'script.txt').read_text(encoding='utf-8').strip()
config=json.loads((root/'project.json').read_text(encoding='utf-8'))
voice=config['voice']
async def run():
 words=[]
 with (root/'narration.mp3').open('xb') as audio:
  async for chunk in edge_tts.Communicate(text,voice=voice,boundary='WordBoundary').stream():
   if chunk['type']=='audio':audio.write(chunk['data'])
   elif chunk['type']=='WordBoundary':words.append({'start':chunk['offset']/10000000,'end':(chunk['offset']+chunk['duration'])/10000000,'word':chunk['text']})
 if not words:raise RuntimeError('No actual word boundaries returned')
 (root/'word_timestamps.json').write_text(json.dumps({'provider':'Microsoft Edge TTS','voice':voice,'method':'WordBoundary','words':words},ensure_ascii=False,indent=2),encoding='utf-8')
 print('words',len(words),'last',words[-1]['end'])
asyncio.run(run())
