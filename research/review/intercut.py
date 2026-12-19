"""Original interview. Time zero is the official 2025-11-11 Bilibili edition, BV1dqkZBhEz3. No synthesised interview audio."""
from pathlib import Path
def key(s):
 s=int(s)
 return f'{s//3600:02d}:{s//60%60:02d}:{s%60:02d}'
def iv(a,b,cuts):
 return ('pressAudio',a,b-a,[(max(0,u-a),v) for u,v in cuts])
interviews={
'dinner':iv(12012.10,12038.40,[
(12012.18,'然后观众入场之后呢，这个瓶子'),
(12014.94,'白色的瓶子就放在观众席的一个桌子上'),
(12019.72,'所有入场的观众都可以去检查'),
(12022.21,'在上面签名'),
(12024.15,'在这个白色瓶子上面签'),
(12026.98,'然后我出来之后'),
(12028.43,'我就会拿起这个瓶子，开始表演这个魔术'),
(12031.67,'表演完之后，撕开来'),
(12033.93,'透明的，送给观众'),
(12036.36,'这是整个演出的开场')]),
'stage':iv(12223.36,12238.01,[
(12223.36,'罗永浩　那个是你自己，因为那个传闻'),
(12226.07,'所以不得不做了个升级？'),
(12228.07,'刘谦　不是'),
(12229.32,'那个才是本来应该在春晚上出现的'),
(12232.55,'罗永浩　那为什么变成那个？'),
(12234.98,'刘谦　因为……环境问题')]),
'revealask':iv(12094.46,12113.43,[
(12094.46,'罗永浩　所以我很期待你有一天把这个表演'),
(12097.57,'就不再表演的时候'),
(12099.01,'你把那个……'),
(12100.9,'就是你用一个透明玻璃瓶把这个给表演了'),
(12104.5,'让我们知道其实是怎么回事'),
(12106.52,'就像他们自己用透明的杯子'),
(12108.7,'自己把这个给解构了一样'),
(12110.62,'刘谦　他们那个境界我还没达到'),
(12112.36,'〔笑声〕')])}
from room import workshop,reflection
interviews.update(workshop=workshop,reflection=reflection)
placement={'paper':['workshop'],'side':['dinner','stage'],'hand':['reflection'],'end':['revealask']}
