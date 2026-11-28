from pathlib import Path
import json, subprocess, hashlib, sys
from PIL import Image,ImageDraw,ImageFont,ImageOps
ROOT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent
config=json.loads((ROOT/'project.json').read_text(encoding='utf-8'))
words=json.loads((ROOT/'word_timestamps.json').read_text(encoding='utf-8'))['words']
duration=float(config['duration'])
out=ROOT/'output'
out.mkdir(exist_ok=True)
def stamp(t,ass=False):
 n=round(t*(100 if ass else 1000))
 if ass:return f'{n//360000}:{n//6000%60:02}:{n//100%60:02}.{n%100:02}'
 return f'{n//3600000:02}:{n//60000%60:02}:{n//1000%60:02},{n%1000:03}'
font=ImageFont.truetype(r'C:/Windows/Fonts/arialbd.ttf',64)
cues=[]
for first,last in config['caption_groups']:
 part=words[first:last+1]
 text=' '.join(x['word'] for x in part)
 size=64
 while size>50 and ImageFont.truetype(r'C:/Windows/Fonts/arialbd.ttf',size).getlength(text)>900:size-=1
 if ImageFont.truetype(r'C:/Windows/Fonts/arialbd.ttf',size).getlength(text)>900:raise ValueError('Regroup oversized caption: '+text)
 if cues and part[0]['start']<cues[-1]['end']-0.0001:raise ValueError('Caption timing overlaps')
 cues.append({'start':part[0]['start'],'end':part[-1]['end'],'text':text,'font_size':size})
ass='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Caption,Arial,64,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,2,90,90,350,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
hook=config.get('opening_hook')
if hook:
 ass=ass.replace('[Events]', 'Style: Hook,Arial,92,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,5,2,8,70,70,120,1\n[Events]')
 slash=chr(92)
 effect='{'+slash+'fad(180,180)}'
 for i,line in enumerate(hook['lines']):
  color='&H0047CAFF&' if i==1 else '&H00FFFFFF&'
  tag='{'+slash+'an8'+slash+'pos(540,'+str(120+i*110)+')'+slash+'c'+color+'}'
  ass+=f"Dialogue: 1,{stamp(hook['start'],True)},{stamp(hook['end'],True)},Hook,,0,0,0,,{effect}{tag}{line}\n"
for c in cues:
 override='{' + chr(92) + 'fs' + str(c['font_size']) + '}'
 ass+=f"Dialogue: 0,{stamp(c['start'],True)},{stamp(c['end'],True)},Caption,,0,0,0,,{override}{c['text']}\n"
(ROOT/'captions.ass').write_text(ass,encoding='utf-8-sig')
(ROOT/'captions.srt').write_text('\n'.join(f"{i}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{c['text']}\n" for i,c in enumerate(cues,1)),encoding='utf-8')
# FFmpeg performs composition and motion; image content is never blended.
inputs=[]
filters=[]
for i,shot in enumerate(config['shots']):
 frames=round(shot['end']*30)-round(shot['start']*30)
 if frames<=0:raise ValueError('Shot must contain frames')
 zoom=shot.get('zoom_start',1.0)
 delta=shot.get('zoom_per_frame',0.00012)
 fx=shot.get('focus_x',0.5)
 fy=shot.get('focus_y',0.5)
 if not (1<=zoom<=1.5 and 0<=fx<=1 and 0<=fy<=1 and abs(delta)<=.001):raise ValueError('Invalid focal framing')
 inputs+=['-loop','1','-framerate','30','-i',str(ROOT/shot['image'])]
 z=f"min(max({zoom}+on*{delta},1),1.5)"
 x=f"min(max(iw*{fx}-iw/zoom/2,0),iw-iw/zoom)"
 y=f"min(max(ih*{fy}-ih/zoom/2,0),ih-ih/zoom)"
 filters.append(f"[{i}:v]scale=1140:2028:force_original_aspect_ratio=increase,crop=1140:2028,zoompan=z='{z}':x='{x}':y='{y}':d={frames}:s=1080x1920:fps=30,trim=duration={frames/30},setpts=PTS-STARTPTS[v{i}]")
inputs+=['-i',str(ROOT/'narration.mp3'),'-stream_loop','-1','-i',str(ROOT/'music.wav'),'-i',str(ROOT/'accent.wav')]
join=''.join(f'[v{i}]' for i in range(len(config['shots'])))
n=len(config['shots'])
filters.append(join+f"concat=n={n}:v=1:a=0,ass=captions.ass[v]")
filters.append(f'[{n}:a]apad,atrim=0:{duration}[voice]')
filters.append(f'[{n+1}:a]volume=0.06,atrim=0:{duration}[music]')
filters.append(f'[{n+2}:a]volume=0.12,adelay={round(config.get('accent_time',0)*1000)}:all=1,apad,atrim=0:{duration}[fx]')
filters.append('[voice][music][fx]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95:level=false:latency=true[a]')
cmd=['ffmpeg','-v','error','-n']+inputs+['-filter_complex',';'.join(filters),'-map','[v]','-map','[a]','-t',str(duration),'-r','30','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out/config.get('output_name','motion_comic.mp4'))]
subprocess.run(cmd,cwd=ROOT,check=True)
video=out/config.get('output_name','motion_comic.mp4')
subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(video),'-f','null','NUL'],check=True)
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(video)]))
v=next(s for s in probe['streams'] if s['codec_type']=='video')
assert v['codec_name']=='h264' and v['width']==1080 and v['height']==1920 and int(v['nb_frames'])==round(duration*30)
assert any(s['codec_name']=='aac' for s in probe['streams'])
assert abs(float(probe['format']['duration'])-duration)<.04
# Source art receives a reversible aspect-preserving cover crop for the thumbnail.
cover=ImageOps.fit(Image.open(ROOT/config['shots'][1]['image']).convert('RGB'),(1080,1920),Image.Resampling.LANCZOS)
d=ImageDraw.Draw(cover); title=ImageFont.truetype(r'C:/Windows/Fonts/arialbd.ttf',100)
for i,line in enumerate(config.get('thumbnail_lines',['STORY','HIGHLIGHT'])):
 size=100
 while size>60 and ImageFont.truetype(r'C:/Windows/Fonts/arialbd.ttf',size).getlength(line)>940:size-=1
 fitted=ImageFont.truetype(r'C:/Windows/Fonts/arialbd.ttf',size)
 d.text((540,105+i*120),line,font=fitted,anchor='ma',fill=('#ffd35a' if i else 'white'),stroke_width=5,stroke_fill='black')
cover.save(ROOT/'thumbnail.jpg',quality=94)
report={'sha256':hashlib.sha256(video.read_bytes()).hexdigest(),'duration':probe['format']['duration'],'frames':v['nb_frames'],'video':'H.264 1080x1920 30fps','audio':'AAC','captions':len(cues),'decode':'pass','listening_review':'not performed','phone_playback':'not performed','user_approval':'pending'}
(ROOT/'technical_validation.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print(json.dumps(report,indent=2))
