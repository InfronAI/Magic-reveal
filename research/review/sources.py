"""A selective, annotated reading list. A link is included only for what the neighboring text uses it to show."""
import html
def bv(key,t=0,p=1):
 args=[]
 if p!=1:args+=['p='+str(p)]
 if t:args+=['t='+str(t)]
 return 'https://www.bilibili.com/video/'+key+'/'+('?'+'&'.join(args) if args else '')
dinner='BV18pW968ED5'
luo='BV1dqkZBhEz3'
m='BV1QkPxzWEkB'
e='BV19P1mYyEkj'
old='BV1ub411i79w'
studio='BV1Y4411z7wW'
carton='BV1RBYkeXEbp'
gao='BV1Yr4y1C7G8'
lab='BV1e14y1u7tn'
A='https://shenzhen.sina.com.cn/news/2019-03-11/detail-ihsxncvh1621844.shtml'
S='https://ent.sina.cn/star/tv/2019-03-09/detail-ihsxncvh1179447.d.html'
P='https://lanee.blog.fc2.com/blog-entry-555.html'
T='https://www.gutenberg.org/files/34375/34375-h/34375-h.htm#:~:text=A%20device%20whereby%20you%20may%20draw%20sundrie%20liquors'
H='https://www.gutenberg.org/files/58057/58057-h/58057-h.htm#t_232'
C='https://patents.google.com/patent/CN2126214U/zh'
K='https://patents.google.com/patent/CN2534641Y/zh'
SE='https://syjx.csust.edu.cn/syjxyyq/article/pdf/20180622#page=2'
SK='https://www.youtube.com/watch?v=jJL0XoNBaac'
Zh='https://static.zhoudaosh.com/files/cnews/2019/20190216/9D7B9418A5A4334FB04E4821972874E67FDFD36A30EF2435A7116C7212E2F992/3.html'
G='https://www.gutenberg.org/files/42723/42723-h/42723-h.htm#CHAPTER_VI'
BASE=H.split('#')[0]+'#fig_206'
SLEEVE='https://www.taylor.com/packaging-and-labeling/labeling-solutions'
FS='https://www.hanson-chien.com/pages/1st-omg'
J='https://jimsteinmeyer.com/2022/06/28/what-we-hide-cheers-magicians-pour-you-a-drink-part-two/'
OMG='https://www.youtube.com/watch?v=LZc6AoATy24&t=527s'
atlas='https://podcastatlas.ai/episodes/lkmbnvq3i5s8rvzs22fyi2xhnbte-lkmbnvq3i5s8rvzs22fyi2xhnbte/'
sina_density='https://k.sina.cn/article_6337606111_179c031df00100hly4.html'
acs='https://www.acs.org/education/resources/k-8/inquiryinaction/fifth-grade/substances-have-characteristic-properties/density-of-liquids.html'
ly2='BV1S34y1X7DU'
ly4='BV11L411L7s6'
ly5='BV1EU4y1K7p7'
par='BV14s9eBkET9'
soph='BV1P6pJzMEo7'
MYL='https://www.sohu.com/a/300139752_657746'
MAC='https://www.sohu.com/a/366823169_657746'
QQ='https://v.qq.com/x/page/b08476xveyi.html'
sources=[
('原片与本人陈述',[
('你给的分享对话','https://chatgpt.com/share/6b25fdce-1a60-83ea-a7ad-a9999fedf4e2','最初的线索，也提供了外层储液的算例。旧版双袋装置是教学设想，未获原道具资料支持。'),
('饭局原片 · 日落也会逃逸',bv(dinner),'时间基准。口播、画面顺序、点单和撕层的所有时间均以这一份为准。'),
('同一原片 · 第一次集体报饮料名',bv(dinner,87),'01:28 发问。约 01:29 同时有人报可乐和乌龙茶。之后刘谦回应可乐。'),
('同一原片 · 再一次报饮料名',bv(dinner,106),'01:46 再问，01:48 附近又听到可乐、乌龙茶，另有西瓜汁和奶茶。接下来乌龙茶和西瓜汁先后倒出。'),
('2019 年 3 月 9 日 · 鹏鹏君驾到',bv(old),'同日转载，保留秒拍标识。与原片的主要动作逐帧匹配，供暗部交叉检查。'),
('谦君一法刘谦工作室 · 2019 年 8 月',bv(studio),'页面题名《刘谦自黑VLOG最新现场魔术表演》，分段名《火锅魔壶logo版》。末段同一动作约慢 9 秒多，撕开后的白条见 03:34。对照时按画面匹配。'),
('同日另一份转载 · 江日楼主',bv('BV1Kb411i7P3'),'同一台相机拍摄的画面。另两份不同裁切的版本以音轨和画面特征核对，不算新增视角。'),
('3 月 9 日 · 新浪娱乐',S,'核对发布背景及原帖文字。原微博页面未能稳定打开，不能据此访问未公开素材。'),
('3 月 9 日 · MagicYourLife 的专访',MYL,'魔术界读者征集提问。刘谦提到初看 Wolfgang Moser 作品的感受，文末另有采访者转述的透明魔壶开场及观众席方案。'),
('同日专访嵌入的腾讯视频',QQ,'片号 b08476xveyi。以取得的公开版本核对，00:57.33 见红色液流，03:25.60 和 03:26.57 见白条与细线。视频发布页的可用性随地区而异。'),
('3 月 10 日 · 杜恩湖采访刘谦',A,'封面新闻采访，新浪于 3 月 11 日转载。采用问答原话。报道开头把拆包装写在倒饮料前，与画面顺序不符。'),
('2019 年《鲁豫有约》第二集 · 观众席与舞台',bv(ly2,465),'07:45 前后。鲁豫问到他后来拍视频用的那只玻璃瓶。刘谦讲原本的演出和排练环境。08:05 前后节目重放饭局视频。'),
('同一集 · 鲁豫拿到透明瓶',bv(ly2,598),'09:58 起接过透明瓶并当面确认。10:02 斜看瓶口，10:05 侧看整瓶。刘谦解释为何团队自己发布。未见白套或拆解。'),
('同一集 · 两个春晚方案',bv(ly2,762),'12:42 左右起谈当时有两套方案，约 12:53 提到其中一个用瓶子开场。'),
('《鲁豫有约》第四集 · 画面配合口述',bv(ly4,1354),'22:34 前后以玻璃瓶解释不可能感。约 22:41–22:44，插入饭局撕开外层的镜头。'),
('《鲁豫有约》第五集 · 刘谦亲述反转',bv(ly5,161),'02:41–02:57，刘谦以水瓶为例，说明希望观众产生和放弃哪些猜想。没有承认任何一项具体做法。'),
('2020 年 1 月 · MagicYourLife 记澳门首演',MAC,'《大说谎家》官博截图和签字瓶照片。文字据转述，不证明检查范围、饮料任点或签字过程。'),
('2023 年 6 月 · 刘谦直播录屏',bv('BV1XP411v7CF',8),'00:09 起，刘谦说明白色瓶子的叫法。后文另提耗时三年的节目，不能当作魔瓶的开发时长。'),
('2025 年 11 月 · 罗永浩的十字路口',bv(luo,11967),'03:19:27 起，直接说到火锅饭局白瓶。03:20:12 说到巡演入场检查和签名。下方两条来自同一次访谈。'),
('同一访谈 · 请求用透明瓶演示',bv(luo,12094),'03:21:34 起。罗永浩的提议与刘谦的回应。该次访谈没有演示透明状态下如何换液。'),
('同一访谈 · 再次确认创作时间',bv(luo,12223),'03:23:43 起。刘谦明确说白瓶原本就打算上春晚，之后解释舞台与观众席的环境差异。'),
('Podcast Atlas · 同一访谈的摘要',atlas,'作为转述的例子。检索“白色瓶子”可以看到对“升级版”的概括。核实时间线请直接听 03:23:43 的追问。'),
('广州演出 · 观众记录',P,'2024 年现场文字，描述演前签名和写饮料名，另记有丝巾开场。可旁证这种安排，不能断言每场流程完全相同。'),
('2019 年 ·《鲁豫有约》相关报道','https://ent.sina.com.cn/tv/zy/2019-05-30/doc-ihvhiqay2415860.shtml','谈到春晚的舆论与选节目过程，未公开饭局白瓶的内部。')]),
('银壶与其他作品',[
('2015 年 · Wolfgang Moser',bv('BV1XW41177ro',186,2),'FISM 表演录像的第二部分。确认节目使用金属壶，不提供白瓶的内部构造。'),
('2018 年 · 湖南卫视小年夜',bv('BV1RW41177iw',317),'刘谦此前表演同类银壶的录像。可比较用壶和表演环境。'),
('2018 年 · 吃炸鸡配什么',bv('BV1RW41177iw',363),'06:03 起有人答啤酒，刘谦先说番茄汁，笑声后才说啤酒、倒出有泡沫的金黄色液体。'),
('2019 年 · 央视春晚《魔壶》','https://tv.cctv.com/2019/02/04/VIDEMCpBW0lr6GajeNIdgQqe190204.shtml','春晚电视版。与 3 月的饭局视频分开引用。'),
('2019 年 · 银壶版的同一问题',bv('BV12Rf4BiECb',323),'约 05:23 起再次问到吃炸鸡要喝什么，随后说出啤酒。这是定位用的转载，时间取决于该版片头。'),
('周到 · 2019 年 2 月报道',Zh,'介绍魔壶创作背景。关于合作的措辞仅作旁证，以后来的本人访谈为主。'),
('第一届 OMG · 主办方记录',FS,'核实活动与嘉宾，时间为 2020 年 5 月。B 站不同版本的上传日期晚于活动。'),
('第一届 OMG · 访谈完整版',bv('BV1ko4y1s7Wj',460),'07:42 前后谈在 FISM 当评委时看到的 Wolfgang Moser。08:47 起追问与原作者的合作。'),
('第一届 OMG · 另一播放入口',OMG,'可从 08:47 开始。关键语句按可收听的完整版和下面的中文字幕剪辑交叉定位。'),
('第一届 OMG · 有中文字幕的节选',bv('BV1EM411c77a',88),'01:28 起对应完整版约 08:47。刘谦回忆三天研究经历，没说饭局版的结构相同。'),
('TCC · Dream Drink 商品说明','https://tccmagic.com/collections/all/products/dream-drink','商品页提及银壶的渊源，展示的是另外开发的纸盒产品。不能用作白瓶同款证明。'),
('早年街头节目 · 清水变珍珠奶茶','https://www.youtube.com/watch?v=44c6-scrQAM&t=116s','这里只取得预览画面，能分辨是手持杯子的表演。没有把另一段珍珠奶茶表演当作饭局证据。')]),
('实物教学与复演',[
('2026 年 · 归去Parhat 的校园魔瓶',bv(par,507),'08:27 回到桌边，动作一度出画。09:55 前后递瓶，10:26–10:37 观众自己倒。约 11:21 去掉白套。署名涉及原创编排，不能据此认定道具制作者。'),
('2025 年 · 索菲HUO《魔瓶》首演',bv(soph,447),'07:28–07:46 瓶肩先露出，最后才解开底部。底部一片浅色，无法确认材质。'),
('索菲HUO · 关于教学的说明',bv(soph)+'#reply274859447473','置顶评论号 274859447473。作者讲明是首次表演，当时没有公开教学的打算。'),
('苹果是什么水果 · 2024 年教学',bv(e,225),'03:45 长气球，06:09 向气球装液，10:40 谈连体结构，13:01 起演示清理，13:50 左右手中露出蓝色残件。'),
('同作者给观众的回复',bv(e)+'#reply244076824288','回复号 244076824288。作者提到在不破坏玻璃瓶的条件下难以解决，未宣称取得刘谦的原机关。评论可能需要登录。'),
('苹果是什么水果 · 2026 年现场复演',bv('BV1BCZKB8EBw'),'2 月单独发布的表演。比较同一作者的现场处理，注意与教学画面作区分。'),
('同作者 · 灌入的液体和开头两杯',bv(m,366),'从 06:06 开始讲另装白葡萄酒或葡萄汁，06:22 左右以石榴汁为例。他说明了一种换包装的演法。没有证据据此认定刘谦的橙汁是别的液体。'),
('同作者 · 2026 年详细教学',bv(m,294),'04:54 磁铁和针头，06:47 杯里的材料，08:44 起讲分段装量，09:28 起给出两种清理方案，10:24 失手回放。'),
('同一教学 · 五种效果的来历',bv(m,367),'06:07 起建议以浅色葡萄饮料作底，07:16 展示杯子。11:50 起说前两种，12:00 起说明接下来三段的颜色与顺序。'),
('同一教学 · 抽签与签名',bv(m,695),'11:35 说明如何让观众抽到指定饮料。12:52 解释黑色签名如何遮挡，13:10 展示袋子。这两种安排仅适用于作者的方案。'),
('同一教学 · 手从上方取出残件',bv(m,593),'09:53 起作者解释另一种收尾。10:20 起看他选出来的失手回放。约 10:26.07，蓝色部分越过瓶沿，随着手移出视野。回放中的大箭头由作者标出。'),
('同一教学 · 透明样机',bv(m,877),'14:42 绿气球，15:30 起解释未刺破，15:47 调整，16:32 仍见绿色部件，17:15 说明不倒最后一段。'),
('高雨田大魔王- · 2021 年复演',bv(gao,52),'00:52 起奶茶，01:05 起纸巾擦瓶口，01:19.76 瓶底出现浅色。没有完整拆解内部。'),
('魔幻诗人 · 2024 年纸盒表演',bv(carton,17),'标题叫“魔瓶”，画面中拿的却是纸盒。约 00:54 拆开纸盒。评论区讨论了能否倒回上一种饮料，不能把这个回答视作白瓶的结论。'),
('魔幻诗人 · 2025 年拆套片段',bv('BV1PgEyzFE6e',8),'00:10 手中有窄白条，00:14 露出开缝，00:19 白套已能展开。片中没有多次倒饮料的全过程。'),
('Taylor · 侧边易撕设计',SLEEVE,'在 Shrink Sleeves 段落中，瓶套厂商介绍用一排小孔制作纵向易撕口。这只说明包装上有这种设计，不能判定刘谦用的是热缩膜。'),
('魔幻诗人 · 2026 年红白切换',bv('BV1gTT96XEJp'),'红、白、红三次出水可见。没有拆开白套。不能把两次上传拼成一次完成的证明。'),
('天津大学北洋魔术协会 · 校园表演',bv('BV1Nr4y1a7Lv',560),'约 09:20 见有盖的瓶口，后面镜头离开过瓶子，约 11:48 看到揭套。缺少连续视角。'),
('魔术趣玩方信 · 杯里预加色素',bv('BV1KXFCe4E7v',63),'01:03 起展示往杯子里预加色素，随后透明液体入杯变色。可对比刘谦第一次倒出红色时的空中液流。'),
('魔力科学小实验 · 双瓶换色',bv(lab,14),'00:14 器材，01:13 两条出水管，01:34 蓝色，01:43 黄色，01:50 混合成绿色。实测了补气选择，不涉及白瓶收尾。')]),
('魔术史与实验文献',[
('1635 年 · Hocus Pocus Junior',T,'本次查到的早期原书实例。用页内搜索 sundrie liquors 找到三格木桶及旋转出酒嘴。没有将它断言为历史首例。'),
('霍夫曼 · Modern Magic',H,'第 373–375 页，The Inexhaustible Bottle。原文写明黑漆金属瓶、中央空间、手指气孔和厚玻璃杯。图 205 是握法图。'),
('霍夫曼 · 图 206 和紧随其后的两段',BASE,'拆开锯齿状的假瓶底，取出消失的物品。下一段另外介绍舞台演出通过桌板换内胆。书中没有把这两种处理合并成一招。'),
('胡迪尼 · The Unmasking of Robert-Houdin',G,'第六章追述不尽瓶的历史和前代演出。对早期归属有争论，机械细节优先读原书。'),
('Jim Steinmeyer · Cheers! 第二部分',J,'魔术设计者讨论任选饮料类节目的历史与风味处理。酒类演出中的配制经验不能直接解释珍珠和牛奶。'),
('美国化学会 · The Density of Liquids',acs,'用水、油和糖浆进行分层实验。密度的顺序只能在给定条件下使用，不能仅凭液体颜色判断其密度。'),
('冯玉廷 · CN2126214U',C,'1992 年公布的《魔瓶与魔壶》。两室，出口汇合，靠倾斜时的可移动密封物选择进气孔。没有与刘谦的合作证据。'),
('CN2534641Y · 演示大气压的教具','https://patentimages.storage.googleapis.com/a5/79/b5/089d6d190b7bec/CN2534641Y.pdf#page=3','双腔、双孔，展示两边分别开启和共同开启。专利说明证明有这个设计，不等于验证原演出。'),
('《实验教学与仪器》2018 年第 6 期',SE,'第 2.3 节和图 5 有自制两心壶实物及结构图，说明分隔密封与气孔控制。'),
('《自制两心壶》· 参考网','https://m.fx361.com/news/2017/0610/1903996.html','可公开查阅的摘要与原理段，说明堵孔时会先流出少量液体，随后气压降低。'),
('FYFD · 双腔茶壶的流体演示','https://fyfluiddynamics.com/2022/01/the-assassins-teapot/','配合 Steve Mould 的演示认识通气和出液之间的关系。不能把有孔双腔壶直接套给饭局白瓶。')]),
('社区与需要警惕的说法',[
('新浪看点 · 标题所说的“内部结构”','https://k.sina.cn/article_5447852576_144b7a22000100f9gy.html','文章所指的画面是结尾撕开后可透视的瓶子。转述网友检查剪辑的经历，没有演出前的内部照片或拆检。'),
('新浪看点 · 鸡尾酒分层说',sina_density,'2019 年 10 月刊发的个人观点，既转述密度分层的说法，也提到反复切换颜色的问题。这里仅用于核实该说法曾被提出。'),
('巴渥丹 · 饭局视频次日的解释',bv('BV1Rb411Y7BU',232),'有用软带沿手臂比划的演示，没有在现场白瓶上找到实际接头或拍到连续输送。'),
('被称为“换壶真相”的视频',bv('BV1p4411t7YS'),'展示的是另一种深色酒瓶。与高雄魔术学院同类产品演示的画面相近，看不到白瓶拆解。'),
('高雄魔术学园 · 酒瓶演示','https://www.youtube.com/watch?v=7z1wxy-YOvM','仅以公开视频预览核对产品外观，不据此说明实物内部。'),
('百年魔术史资料剪辑',bv('BV1mX4y1J7uj'),'收录不同时期的表演，作为追索老节目和原理的入口。评论区品尝饮料的说法缺乏独立核验。'),
('Reddit · A man and his vase','https://www.reddit.com/r/blackmagicfuckery/comments/bvgooj/a_man_and_his_vase/','网友围绕同一饭局影像讨论，未展示能对应原瓶的实物。'),
('Reddit · The best party trick ever','https://www.reddit.com/r/Unexpected/comments/g9u3on/the_best_party_trick_ever/','可比较不同观众的解释，不能把评论赞数当作机关证据。'),
('神秘网 · 魔术交流','https://www.xn--cjztj18l.com/thread-52860-1-1.html','围绕春晚换壶和饭局视频的讨论。两支片子要分别看。'),
('The Magic Café · 相关节目讨论','https://www.themagiccafe.com/forums/viewtopic.php?start=40&topic=133468','用于辨别同类演出与行业术语。没有证据可把某一种旧式设计与本场白瓶直接对应。')])]
def alink(url,title):
 return '<a href="'+html.escape(url,quote=True)+'" rel="noopener noreferrer" target="_blank">'+html.escape(title)+'</a>'
def render():
 a=[];i=1
 for g,entries in sources:
  pieces=[]
  for name,url,note in entries:
   pieces.append('<div class="srcrow" id="src'+str(i)+'"><span>'+('%02d'%i)+'</span><div>'+alink(url,name)+'<p>'+html.escape(note)+'</p></div></div>');i+=1
  a.append('<details class="srcgroup"><summary>'+g+' <i>'+str(len(entries))+'</i></summary><div class="srcs">'+''.join(pieces)+'</div></details>')
 return ''.join(a)

