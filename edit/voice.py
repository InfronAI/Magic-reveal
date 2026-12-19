"""旁白以 | 分字幕，整句合成以保留语气，按实际声音决定时长。"""
from collections import OrderedDict
chapters=OrderedDict()
chapters['open']=[
 ('hook','同一个瓶口，刚倒完牛奶，|怎么又能倒出番茄汁？'),
 ('clean','更难的是，最后交给大家的，|竟然是个透明空瓶。'),
 ('look','盯住瓶口和两只手。|看完慢动作，我们用两个软袋试一遍。')]
chapters['switch']=[
 ('streams','把两次倒饮料的画面放在一起。|看，液体还没碰到杯子，就有了颜色。'),
 ('five','白、红、白、红、白。|只靠杯底的色素，或者液体分层，|都很难解释这四次换色。'),
 ('hyp','原片看不到瓶子里面。|下面是复现这个效果的一种做法。'),
 ('sacks','白水和红水各装一袋，|每个袋子单独接一根软管。'),
 ('pinch','让管口低于袋子。|松开白管的夹子，白水就流下来。'),
 ('change','夹住白管，等最后一滴落下，|再松开红管。'),
 ('tips','两个出口挨在一起，但管子始终分开。|这样再切回白色，才不容易串色。')]
chapters['orange']=[
 ('inlet','还记得开场的橙汁吗？|我们可以在瓶口靠背面的一侧，藏个小漏斗。'),
 ('refill','把橙色水倒进排空的第三个袋子，|夹紧管子，再收起漏斗。'),
 ('return','等到倒芒果汁时，再打开这一路。|这样能重现颜色，|原片里的橙汁去了哪儿，仍然看不清。')]
chapters['orders']=[
 ('choose','刚才好几个人一起报了名字。|他先接了乌龙茶，接着才倒西瓜汁。'),
 ('prompt','自己演的时候，只准备两种颜色就行。|问一句，红的和白的，先来哪一种？')]
chapters['pearls']=[
 ('pearltime','放慢看，奶茶已经倒了半杯，|深色的小颗粒才陆续出现。'),
 ('pearlwhere','镜头里看不清颗粒的来路。|做模型时，可以给它们单独留个出口。'),
 ('pearlgate','把几颗干豆装进一端封住的粗吸管，|用一张塑料片挡住另一端。'),
 ('pearldrop','先让米色水流出来。|再把管口朝下，抽开挡片，让豆子滚进杯里。')]
chapters['reveal']=[
 ('neck','倒回去看。这条白边拉开之后，|透明的瓶颈就露出来了。'),
 ('separate','注意两只手。|一只手把透明瓶往上提，另一只手把白色外层收拢。'),
 ('inspect','朋友接过去检查的是透明瓶。|白色外层没有在镜头前完全展开。'),
 ('sleeve','这给了我们一个思路。|把水袋、管子和夹子，都装在可拆的外套上。'),
 ('dry','水从瓶口外侧流过，|里面的瓶子从头到尾都可以是干的。'),
 ('scale','但八杯饮料需要多大空间？|空袋能压扁，装满的水可省不了地方。'),
 ('limit','所以，这只是小水量的复现模型。|刘谦用的具体机关，单凭录像无法确定。')]
chapters['lesson']=[
 ('parts','现在轮到你来做。|先准备两只自带软管的软袋，|两个止流夹，和两只透明杯。'),
 ('fill','用无针灌装器，分别灌入三十毫升白色水，|和二十五毫升红色水。|实验用的色水不能喝。'),
 ('prime','把管口朝上，轻轻挤掉空气。|看到管口冒出水滴，就在离管口一到两厘米的地方夹紧。'),
 ('height','先别装瓶。把两根管头并排固定，|把袋子举到管口上方十到十五厘米。'),
 ('bench','两边都夹紧，确认不滴水。|对准左杯，松开白管，接大约六毫升，再夹紧。'),
 ('bench2','等水滴落完，移到右杯。|只松开红管，接大约八毫升，再夹紧。'),
 ('dose','接着再来一次白、红、白。|一共五次，左杯应该是白色，右杯是红色。'),
 ('refilltwo','试倒后，把两袋水补回原来的量，|重新排气，夹紧。'),
 ('base','按透明塑料瓶的高度，|裁一片能弯曲的塑料背板。'),
 ('pockets','用胶带在背板上做两个薄膜口袋。|放进水袋，让软管沿着瓶身往上走。'),
 ('rim','让两个管头贴着瓶口外侧，|高出瓶沿约五毫米，稍微向外偏。'),
 ('cover','用两条魔术贴把背板绑住，外面包上白纸。|背面留个开口，让手能碰到两个夹子。'),
 ('test','把一小片干纸巾贴在瓶子内壁。|倾斜瓶子，直到管口低于水袋。|再按白、红、白、红、白的顺序，做五次试倒。'),
 ('takeoff','全部夹紧，扶正瓶子。|解开绑带，把管头拨开，按住外套，向上抽出瓶子。'),
 ('verify','两杯颜色分明，纸巾还是干的，|这两个效果就都做到了。'),
 ('fix','如果一直滴水，先检查夹子有没有夹紧。|如果不出水，理直软管，再把袋子举高一点。'),
 ('plus','想挑战八种颜色，就把独立的管子分成两排，|每排四根，夹子的位置错开。'),
 ('outro','记住这三个动作。|一次只开一路，停滴再换杯，最后把机关留在外套上。')]
lines={k:s for lines in chapters.values() for k,s in lines}
if __name__=='__main__':
 import asyncio,os,json,hashlib,edge_tts,time,sys
 from pathlib import Path
 import subprocess
 root=Path('work/tts');root.mkdir(exist_ok=True,parents=True)
 async def run():
  for i,(name,s) in enumerate(lines.items()):
   if len(sys.argv)>1 and name not in sys.argv[1:]:continue
   voice='zh-CN-XiaoxiaoNeural';rate='+7%'
   s=s.replace('|','')
   config=hashlib.sha256((s+voice+rate).encode()).hexdigest()
   md=root/(name+'.sha');mp=root/(name+'.mp3')
   if mp.exists() and md.exists() and md.read_text()==config:continue
   for attempt in range(5):
    try:
     speaker=edge_tts.Communicate(s,voice=voice,rate=rate,boundary='WordBoundary')
     stream=[]; offsets=[]
     async for chunk in speaker.stream():
      if chunk['type']=='audio':stream.append(chunk['data'])
      elif chunk['type'] in ('WordBoundary','SentenceBoundary'):
       offsets.append([chunk['offset']/1e7,chunk['duration']/1e7,chunk['text']])
     assert len(stream)
     mp.write_bytes(b''.join(stream))
     (root/(name+'.json')).write_text(json.dumps(offsets,ensure_ascii=False))
     md.write_text(config)
     print(i+1,name,round(mp.stat().st_size/6000,2),s,flush=True);break
    except Exception as e:
     print('retry',name,str(e),flush=True);await asyncio.sleep(1+attempt*3)
   else:print('FAILED',name,flush=True)
 asyncio.run(run())
