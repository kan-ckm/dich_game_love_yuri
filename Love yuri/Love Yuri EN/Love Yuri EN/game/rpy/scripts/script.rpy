# 游戏的脚本可置于此文件中。

# 声明此游戏使用的角色。颜色参数可使角色姓名着色。

define luxi = Character("LuXi",color="#393b4a")
define shuyu = Character("ShuYu",color="#393b4a")
define zebian = Character("Editor",color="#393b4a")
define jixieyin = Character("Voice",color="#393b4a")
define shiyinwenjian = Character("Document",color="#393b4a")


define luxi_s = Character("LuXi",kind=nvl,color="#8f92a7")
define shuyu_s = Character("ShuYu",kind=nvl,color="#8f92a7")
define zebian_s = Character("Editor",kind=nvl,color="#8f92a7")
define jixieyin_s = Character("Voice",kind=nvl,color="#8f92a7")
define shiyinwenjian_s = Character("Document",kind=nvl,color="#8f92a7")
define kongbai_s = Character("   ",kind=nvl,color="#ffffff")

#define e_color = "#ffffff"
#
# 开场画面
label splashscreen:
    scene logo mf onlayer background with dissolve
    pause 2.0
    scene logo llht onlayer background with dissolve
    pause 3.0
    hide logo onlayer background with Dissolve(1.0)
    # call screen main_menu with Dissolve(0.5)
    return

# 游戏在此开始。

label start:
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background
    pause 3.0
    window show
    $ quick_menu = True
    # 显示一个背景。此处默认显示占位图，但您也可以在图片目录添加一个文件
    # （命名为 bg room.png 或 bg room.jpg）来显示。

    play music "audio/music/Venus.ogg" fadein 1.0
    scene bg chufangdengguang onlayer background with dissolve
    "碗筷叮当作响，时间漫无目的地流淌着。"
    shuyu "……"
    luxi "……"
    shuyu "……合你胃口吗？"
    luxi "嗯。"
    "如果不是这里只有我们两个人的话，我会怀疑听到的这声“嗯”是否出自她口。"
    "但是这样的怀疑多少也有些不礼貌，她毕竟只是话少，而不是无礼，大概是不会做出故意无视他人这种事的。"
    "——至少我是这么认为的。"
    play sound "audio/effect/木地板上拖动椅子.ogg"
    show luxi zhengchang at stand_right onlayer role with dissolve
    luxi "……我吃饱了。"
    show shuyu zhengchang at stand_left onlayer role with dissolve
    shuyu "哦、嗯……"
    hide shuyu zhengchang at stand_left onlayer role with dissolve
    play sound "audio/effect/慢走.ogg"
    show luxi zhengchang at right_to_right onlayer role with dissolve
    hide luxi zhengchang at right_to_right onlayer role with dissolve
    "她捧着自己的餐具走向了厨房，"
    play sound "audio/effect/慢走.ogg"
    "过了一会儿之后擦着手径直回到了自己的卧室。"
    "显然她和平时一样洗好了自己的碗筷，只是这份乖巧究竟是不想给我添麻烦还是单纯的生分呢？"
    shuyu "呼……"

    #黑屏转场
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $ quick_menu = True
    #黑屏转场
    play music "audio/music/乡愁.ogg" fadein 1.0
    show fj xingkong onlayer background with dissolve
    "我放松了肩膀，突如其来的一股疲惫袭上心头。"
    "——“家人”。"
    "在很长一段时间里，这个词对我来说只是我的妈妈。"
    "从我记事起，家里就没有父亲的存在，也没有其他的兄弟姐妹，"
    "对我来说这就像是理所当然的状况一样持续到了……上周。"
    "而现在，我有了一个该被我称之为“父亲”的家人，以及一个称我为“姐姐”的家人。"
    "——是的，我的母亲和她的父亲，结婚了。"
    "紧接着，他们就以度蜜月为由，把这个家丢给了我跟那个只认识了一个礼拜的妹妹，"
    "两人火速出发去了马尔代夫。"
    "……怎么说呢，那两个人感情可真好啊。"
    show fj bingxiangguan onlayer background with dissolve
    shuyu "……收拾一下吧。"
    play sound "audio/effect/打开冰箱门.ogg"
    show fj bingxiangkai onlayer background with dissolve
    "我慢慢地撕开保鲜膜，覆盖在还微微冒着热气的剩菜上，确认了边缘已经封严实之后，把它们都塞进了冰箱里。"
    shuyu "……"
    "虽然她每次都说吃饱了，但是剩下的饭菜却并不少。"
    "即便是对一个二十来岁的女孩子来讲，吃得也太少了。"
    "——在减肥吗？"
    show fj zhuobanshenlihui at sd onlayer role with dissolve
    "我若有所思地从脑中抽离出她刚才坐在饭桌前的残影，"
    "以我一个女生的视角来看，都算是娇小的体型，看起来完全不需要减肥。"
    "不过，也要考虑到她是为了我的心情才说的合口味，如果单纯是觉得我做的菜不好吃，那事情也简单了很多。"
    hide fj zhuobanshenlihui at sd onlayer role with dissolve
    play sound "audio/effect/关闭冰箱门.ogg"
    show fj bingxiangguan onlayer background with dissolve
    "………………"
    "…………"
    "……"
    "……当好一个姐姐可真难啊！"
    "但是，对她来说也是一样的吧？"
    show fj huangzhangyanjingtexie at sd onlayer role with dissolve
    "不认识的人突然变成了自己的姐姐，恐怕内心有相当程度的迷惑与不安才对。"
    "虽然也有将这一切都交给时间去解决的方法，只是我多少也希望能想想办法解决眼前的尴尬。"
    hide fj huangzhangyanjingtexie at sd onlayer role with dissolve

    #黑屏转场
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $ quick_menu = True
    #黑屏转场

    play music "audio/music/踩高跷.ogg" fadein 1.0
    scene bg yushi onlayer background with dissolve
    "把脱下的衣服扔进了洗衣机里，裸露在外的大片肌肤掠过了一丝寒意，仿佛催促着我尽快进入放满热水的浴缸。"
    "诚然，泡澡并不是从小身为南方人的自己的习惯，但是这种令身体微微失重、浑身浸泡在水里的被包裹感实在令人上瘾。"
    play sound "audio/effect/浴缸水溅.ogg"
    shuyu "嗯~"
    "唇齿间不禁漏出了舒服的叹息。"
    scene bg yushishuiqi onlayer background with dissolve
    "氤氲的水汽模糊了眼前的景象，浴室内的世界变成了边缘混淆的色块，如同泼洒开的水彩颜料一样斑驳。"
    "随着慢腾腾上升的水汽，思绪也跟着发散。"
    "……不知不觉之间，大脑停止了思考。"

    #无意义的停顿
    window hide
    $ quick_menu = False
    pause 3.0
    window show
    $ quick_menu = True
    #无意义的停顿
    play sound "audio/effect/开门声.ogg"
    "不知道过了多久，耳边传来了异响。"
    "已经随着思绪逐渐在冒泡泡的大脑，慢了一拍才反应过来这是浴室门被打开的声音。"
    shuyu "……哎？"
    show fj shuiqirenwulunkuo onlayer background with dissolve
    "在我完全理解到这意味着什么之前，眼前已经出现了她的身影。"
    luxi "…………"
    "维持着拉开门的姿势，她的表情看起来完全僵住了。"
    "——虽然是有想过要主动增加彼此的好感度，但是直接就这样坦诚相见未免也太快了点？"
    play sound "audio/effect/浴缸水溅.ogg"
    "看着理所当然一丝不挂的妹妹，我只好强装镇定地先从浴缸里站起来。"
    show fj suogushuidi1 onlayer background with dissolve
    shuyu "你、你也是来洗澡的吗？"
    luxi "……我、我不是……不对，我是……可是……我以为你……"
    "看到我站起来，她更显慌张地后退一步，向着门外某处张望。"
    shuyu "啊，我把换下来的衣服直接放进洗衣机了。"
    luxi "……呼，难怪外面没看见……"
    "看来这几天她都是这样判断我在不在用浴室的，也难怪之前我从来没有在洗澡的时候撞见她。"
    play sound "audio/effect/浴缸水溅.ogg"
    shuyu "……不过我也洗得差不多了。"
    "我咽了口口水，边往外走边说。"
    play sound "audio/effect/心跳.ogg"
    "虽然极力在控制自己的表情，但是——"
    "——怎么办，心跳得好快！"
    "然而我刚走出两步，鹿溪就像是触电一样往后倒退了两步。"
    "动作幅度之大， 连带着那个我尽量不去盯着看的部位也毫不收敛地晃了起来。"
    show fj pengdaoshuibei onlayer background with dissolve
    luxi "……！"
    "少女立刻伸手掩在自己胸前，在她通红的脸蛋跟嗔怪的注视下，我心虚地移开了视线。"
    shuyu "……我先出去了！"
    play sound "audio/effect/关车门.ogg"
    "趁着她躲开的空档，我目不斜视地走出了浴室，还不忘把门给她关上。"
    show fj suogushuidi onlayer background with dissolve
    shuyu "……呼……"
    "——紧张死我了。"
    "在那种情形下遇见她……完全没有心理准备。"
    "如果是关系好到可以互相擦背的姐妹就好了……"
    show fj yushimen onlayer background with dissolve
    shuyu "……！"
    "拖鞋跟浴巾都忘拿了。"
    "我光着脚站在地板上，水珠顺着身体的线条滚落到地上。"
    "懊恼地用脚趾抠了抠地板，但是现在转身回去也实在太过于尴尬了一点。"
    "只能先这样湿漉漉地走回房间去了……"
    play sound "audio/effect/开门声.ogg"
    luxi "……你忘拿了。"
    shuyu "啊……"
    show sd 01 at sd onlayer role with dissolve
    "她躲在门后，把拖鞋跟浴巾一起递了出来。"
    "虽然只露出了半个身子，但是锁骨上汇聚起来的小小水滴，还是能看出她是已经开始洗澡了。"
    shuyu "谢谢！"
    "我开心地披上浴巾，终于不用任由身上的水珠四处乱滴了。"
    luxi "……嗯。"
    "她简单地点了点头，又关上了门。"
    play sound "audio/effect/关车门.ogg"
    hide sd 01 at sd onlayer role with dissolve
    "虽然态度看起来还是很生分，不过，鹿溪她是个好孩子吧！"

    #黑屏转场
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $ quick_menu = True
    #黑屏转场

    play music "audio/music/Venus.ogg" fadein 1.0
    show fj windowzhuomian onlayer background with dissolve
    "吹完头发，等待发梢跟心情一起冷却下来的这段时间里，我坐到了电脑桌前。"
    shuyu "……这么说，还真巧啊……"
    show fj windowworld onlayer background with dissolve
    "点开那个几乎每天都会打开的文档，密密麻麻的文字立刻在眼前铺满。"
    "直接拖到结尾处，朴实的文字所描绘而成的画面，赫然是两个女孩子在浴室卿卿我我的场景。"
    "……“卿卿我我”啊……"
    "已经回忆不起来是从什么时候开始，自己变成了写这种题材的写手。"
    "但是比起最早的不温不火，现在自己笔下作品的点击数，已然跃升为这个热门平台的排行榜前十了。"
    "事到如今，我的名字已经几乎跟“百合”这个题材捆绑在一起了，不管我喜不喜欢，这都已经变成了事实。"
    shuyu "……"
    "笔下的对象在浴室里上演着读者们应该会喜闻乐见的喜剧事件，有意无意的色气描写是必不可少的配餐……"
    "对了，就像是刚才我所看到的那样子……"
    show fj shuiqirenwulunkuo onlayer background with dissolve
    shuyu "……！"
    "敲击键盘的手猛然间停了下来。"
    "意识到自己现在满脑子都是片刻之前误打误撞看到的鹿溪的胴体，背德感涌上了心头。"
    "——但是，现在的剧情，如果在这里停止的话，情绪中断得就太厉害了。"
    "那就……只能继续下去了吧？"
    show fj windowworld onlayer background with dissolve
    shuyu "呼……"
    "——这只是创作罢了，我并没有掺杂什么杂念在里面。"
    "在格外顺畅的写作中，我不知不觉地沉浸在了其中。"

    play sound "audio/effect/在电脑键盘上打字.ogg"
    #星空转场
    window hide
    $ quick_menu = False
    scene fj xingkong onlayer background with dissolve
    pause 3.0
    window show
    $ quick_menu = True
    #星空转场
    stop sound fadeout 1.0
    show fj windowworld onlayer background with dissolve
    "回过神的时候，我已经敲击完最后一个句号很久了。"
    show sd 02 at sd onlayer role with dissolve
    shuyu "呜……"
    "重新审阅自己刚才写下的文字，喉咙深处不由地发出了一声呻吟。"
    "越看越让人面红耳赤……还是直接给责编发过去吧，已经完全没眼看了。"
    play sound "audio/effect/提示音.ogg"
    "……发送，OK！"
    hide sd 01 at sd onlayer role with dissolve
    shuyu "……嗯？"
    show fj laidian onlayer background with dissolve
    play sound "audio/effect/手机震动.ogg"
    "就在我放空自己伸了个懒腰之后，手机忽然震动了起来。"
    shuyu "这种时候……责编？"
    show fj windowworld onlayer background with dissolve
    show sd 03_1 at sd onlayer role with dissolve
    stop sound
    shuyu "……喂？"
    zebian "舍言老师！"
    shuyu "……怎、怎么了？"
    "被电话里巨大的声音吓到，我也有些紧张了起来。"
    zebian "刚才的稿子……您自己有看过吗？！"
    shuyu "姑且算是看过吧……"
    "虽然只是看了一半就觉得过于背德看不下去了。"
    zebian "老师，我长话短说吧，那样是过不了审的！"
    play music "audio/music/踩高跷.ogg" fadein 1.0
    show sd 03_2 at sd onlayer role with dissolve
    shuyu "咦？"
    zebian "虽然色色也算是您的作品特色了，但是这次你又写过头啦！"
    shuyu "……啧。"
    "亏我还紧张了一阵，原来又是这么一回事。"
    zebian "我看您完全都没有吸取经验教训！"
    shuyu "咳咳……这个，你那边看着删减一些不就好了吗，就跟以前一样。"
    zebian "这次不行。"
    show sd 03_3 at sd onlayer role with dissolve
    shuyu "……为啥啊？"
    zebian "之前那些好歹是从剧情里剔除过激描写，这一次已经变成了要从色色的描写中寻找跟剧情有关的部分了！"
    shuyu "啊？哎？"
    "我拍了拍脑袋，仔细想了想，好像确实写得有那么一点长了？"
    zebian "这种篇幅的肉戏，就算我们这边和之前一样睁一只眼闭一只眼……也没办法当作没看见了呀！"
    shuyu "……抱、抱歉。"
    zebian "哎，您要珍惜自己的作品呀，老师，我们毕竟不是那种只要付了钱想看什么就能看什么的平台呢。"
    shuyu "那种听起来还挺有意思的……"
    zebian "……哎？"
    show fj windowzhuomian onlayer background with dissolve
    hide sd 03_3 at sd onlayer role with dissolve
    shuyu "……不要那么认真，我开玩笑的。"
    zebian "舍言老师，您可千万别真的去做哦。您的这部《双生》可是要做周边IP开发的作品，万一您身为作者本人出了什么事……"
    shuyu "我知道啦我知道啦，不会真的去做的！"
    zebian "……呼……"
    "电话那一头的年轻女声，听起来十分疲惫的样子。"
    zebian "……总之您先把这一部分改一下吧……对了，说起IP开发的事情，最近会给您寄一批实体周边的样品……"
    zebian "……除此之外，目前已经决定要将《双生》改编成广播剧上线各大有声读物的平台。"
    shuyu "听起来很激动人心呢。"
    show fj xingkong onlayer background with dissolve
    "看到自己的作品能登上更多的平台、收获更多的受众，自然内心是十分高兴的。"
    zebian "不过广播剧改编的台本需要您来亲自操刀。"
    shuyu "呃……这听起来就没那么激动人心了。"
    zebian "老师！"
    shuyu "……我会尽力的。"
    zebian "嗯，那么请加油吧。"
    play sound "audio/effect/电话 挂.ogg"
    "说完，责编小姐又备注说到可能还有一些友商的礼物会一并寄来，然后干脆利落地挂断了电话。"
    shuyu "哎……"
    "重新打开刚才发给责编的文本，硬着头皮从头到尾看完之后，我不得不承认这一次写得太“肉”了一点。"
    show fj windowworld onlayer background with dissolve
    "而且这是全程想着在浴室里看见的鹿溪的身体写下的东西……"
    "真是罪过啊。"
    "我拖着鼠标选中大片大片的段落，删删减减之下，剩下的篇幅已经不足先前的一半。"
    "……也难怪责编那边会难做了，删掉了一半的文字，这恐怕很难连成像样的文章了。"
    "总之，尽管已经在电脑前坐了很久了，但是今天的工作并没有完成。"
    "……先去倒杯水喝吧。"

    #黑屏转场
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $ quick_menu = True
    #黑屏转场

    scene bg chufangyewan onlayer background with dissolve
    "走进漆黑的客厅，我把刚装满水的电热水壶通上电之后，静静地坐着等它烧开，顺便放空一下大脑。"
    shuyu "……嗯？"
    "隐约传来了笑声，声音断断续续。"
    "我循着声音的方向望去，是鹿溪的房间。"
    "……大概是在跟朋友聊天？"
    shuyu "原来她也能发出这样的笑声吗……"
    "………………"
    "…………"
    show fj xingkong onlayer background with dissolve
    "……忽然觉得有些寂寞。"
    "看来她也并不是天性内向的孩子，这样的话，平时的沉默寡言就很能说明问题了。"
    "……只能慢慢来了吧。"
    "只是我也不知道一般家庭的姐妹相处起来应该是什么样的，会做些什么。"
    "——这种事情可没什么攻略给我看。"

    #黑屏转场
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 2.0
    scene fj qingkong onlayer background with dissolve
    pause 2.0
    window show
    $ quick_menu = True
    #黑屏转场
    play music "audio/music/晨风和阳光.ogg" fadein 1.0
    show fj windowyoujian onlayer background with dissolve
    "今天一大早就收到了责编发来的邮件。"
    "除了夸赞我台本改编得好之外，还附上了好几个音频文件，据说是广播剧的试音文件。"
    "可是就算说要让我发表意见，对于配音啊演技啊这些东西我可以说完全就是个外行人，来询问我的意见，我也说不出个所以然来。"
    "……或许是人手实在太过于短缺了吧。"
    shiyinwenjian "……姐姐，我已经不是小孩子了，你什么时候才能好好看着我呢……"
    shuyu "……嗯？"
    "依次打开音频文件，然而作为第一个文件的女主角的配音就让我皱起了眉头。"
    "虽然声线很甜美，但是好像也就仅此而已了。"
    "……更不用说，我听着这女主的配音总觉得哪里怪怪的，有一种说不出的异样感。"
    "好怪哦，再听一遍。"
    show fj qingkong onlayer background with dissolve
    shiyinwenjian "「……姐姐，我已经不是小孩子了，你什么时候才能好好看着我呢……」"
    "…………"
    "……"
    "……还是觉得好怪。"
    shuyu "这种感觉要怎么描述呢……"
    "我扶着额头，冥思苦想了片刻，最终决定就把“感觉不对”写了上去。"
    show fj huanghun onlayer background with dissolve
    "……"
    show fj xingkong onlayer background with dissolve
    shuyu "……好了"
    "姑且把所有的音频文件听完，也写了相应的反馈之后，我看了下时间，快到午饭的时间了。"
    "看来今天来不及做饭了，就点个外卖吧！"

    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene movie_pass onlayer background with dissolve
    $ renpy.pause(6,hard  = True)
    scene black onlayer background
    pause 2.0
    $ quick_menu = True
    window show
    #转场

    play music "audio/music/Venus.ogg" fadein 1.0
    scene bg ketingyewan onlayer background with dissolve
    shuyu "……"
    luxi "……"
    "我们面对面坐着，然而除了各自啃汉堡的声音之外，一言不发。"
    "她和往常一样穿着居家服，散发着平和而稳定的家里蹲气质。"
    "……说起来，好像确实没怎么见过她外出。"
    show shuyu zhengchang at stand_left onlayer role with dissolve
    shuyu "那个……你现在是在读大四？"
    show luxi zhengchang at stand_right onlayer role with dissolve
    luxi "……嗯。"
    shuyu "那你的专业需要去找实习吗？"
    luxi "需要。"
    shuyu "哦哦，那你准备去哪里找实习啊？"
    luxi "……"
    "没有回答。"
    "她埋下了头，看不见脸上的表情。"
    shuyu "呃……"
    hide shuyu zhengchang at stand_left onlayer role with dissolve
    hide luxi zhengchang at stand_right onlayer role with dissolve
    show fj zhuoshangkele onlayer background with dissolve
    "自以为开了个不错的话题，但是这突如其来的沉默令我措手不及。"
    "……是实习的岗位不好找吗？还是遇到了什么不开心的事情？"
    "虽然有些担心，不过我也无法确认这种时候问这些对她的心情来说会不会适得其反。"
    "不如说我真的有那个“资格”去谈什么更加深入的话题吗？"
    "我不确定。"
    "我没有那个自信。"
    luxi "……我有我的打算。"
    shuyu "哦……"
    "这听起来就像是“别管闲事”一样，我努力寻找的话题也在此无疾而终。"
    "她默默地啃完手中的汉堡，就跟往常一样收拾好自己的包装纸跟餐巾纸。"
    luxi "我吃饱了。"
    play sound "audio/effect/慢走.ogg"
    shuyu "嗯。"

    #无意义停顿
    window hide
    $ quick_menu = False
    pause 3.0
    #无意义停顿


    #黑屏转场
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $ quick_menu = True
    #黑屏转场

    play music "audio/music/瓢泼大雨.ogg" fadein 1.0
    scene bg ketingbaitian onlayer background with dissolve
    "我以为这样保持着微妙距离感的生分氛围会再持续一段时间，"
    "但是没想到第二天中午，我的这个妹妹心情肉眼可见地变差了。"
    luxi "……………………"
    "她机械性地将饭菜吞进嘴里，全程黑着脸。"
    "很明显地在生着气，只是大概不是在生我的气。"
    "这个场面……也太让人胃部不适了。"
    shuyu "……那个，我说……"
    show fj huangzhangyanjingtexie at sd onlayer role with dissolve
    luxi "………………"
    "可怖的视线，把我到嘴边的询问瞪回了肚子里。"
    hide fj huangzhangyanjingtexie at sd onlayer role with dissolve
    shuyu "……我去趟厕所。"
    play sound "audio/effect/慢走.ogg"
    "这种时候稍微给自己留点喘气的空间也没什么错，对吧？"

    #无意义停顿
    window hide
    $ quick_menu = False
    pause 3.0
    window show
    $ quick_menu = True
    #无意义停顿

    "然而等到我再次回到餐桌上的时候，气氛却再一次发生了翻天覆地的变化。"
    "我努力揣测着现场发生了什么……"
    "——此刻鹿溪的眼睛紧紧地盯着我。"
    show shuyu nanguo at stand_left onlayer role with dissolve
    shuyu "呜……"
    "大脑开始疯狂地检索自己之前做过的事情，但哪怕连有关的蛛丝马迹都找不到。"
    "就在我还在胡思乱想的时候，她忽然站了起来。"
    play sound "audio/effect/木地板上拖动椅子.ogg"
    show luxi zhengchang at stand_right onlayer role with dissolve
    stop sound
    luxi "……刚才，有一个快递到了。"
    shuyu "快递？我的话最近没买什么……？"
    shuyu "……嗯？"
    "记忆的垃圾堆里，有一块碎片正在闪闪发亮。"
    "——脑中瞬间警铃大作。"
    shuyu "是、是谁的快递啊？"
    hide shuyu nanguo at stand_left onlayer role
    hide luxi zhengchang at stand_right onlayer role
    show sd 04 at sd onlayer role with dissolve
    "她不知从哪里掏出了一个快递盒，照着上面的表单念道。"
    luxi "舍言……老师。"
    "冷汗流了下来。"
    "——家里人自然是不知道我在写什么样的小说，"
    "我也无法挺起胸膛告诉他们我一直在写女孩子之间的擦边球恋爱故事来赚取生活费。"
    "所以我的笔名什么的，根本提都没有提起过。"
    "要是我写的那些东西被认识的人一字一句地拜读，那我的人生差不多也就结束了吧……"
    hide sd 04 at sd onlayer role with dissolve
    play music "audio/music/踩高跷.ogg" fadein 1.0
    show shuyusd siyuyan at sd onlayer role with dissolve
    shuyu "是、是没听过的名字呢，是不是寄错了啊哈哈哈哈哈。"
    "我发出了干巴巴的笑声，像是甩着尾巴挣扎的咸鱼。"
    luxi "我知道这个名字。"
    shuyu "……诶？"
    hide shuyusd siyuyan at sd onlayer role with dissolve
    "我艰难地抬起头，难以置信地望向她。"
    "——虽然可能性不大，莫非她看过“舍言”写的东西？"
    show luxi zhengchang at stand_middle onlayer role with dissolve
    luxi "终点网目前最火的百合作者……最近她的作品要改编成广播剧，还准备出周边……"
    shuyu "啊……"
    "要是我没猜错的话，这个盒子里应该就是那些周边的样品，很多天前责编小姐说要寄给我的……"
    "只不过来的时间有点太不凑巧了吧！"
    shuyu "听起来很厉害的样子！"
    luxi "你没听说过她吗？"
    shuyu "像是这么厉害的人，我听过的话应该会有印象才对。"
    hide luxi zhengchang at stand_middle onlayer role with dissolve
    show luxisd ruoyousuosi at sd onlayer role with dissolve
    luxi "唔……"
    "她若有所思地看着手中快递上的表单，脸上的表情却放松了下来。"
    luxi "……你说得也是，可能只是同名罢了。"
    shuyu "就是啊……"
    show luxisd huaixiao at sd onlayer role with dissolve
    luxi "那这种来路不明的东西，我就拿去丢掉好了。"
    shuyu "就是……"
    shuyu "……哎？"
    "我对上鹿溪认真的眼神，心里有些发慌。"
    hide luxisd huaixiao at sd onlayer role with dissolve
    show shuyusd huangzhang at sd onlayer role with dissolve
    shuyu "我觉得，这样不好吧。"
    shuyu "说不定是很重要的东西呢，至少帮忙原路退回吧。"
    luxi "如果是很重要的东西，也不会连地址都填错吧！"
    hide shuyusd huangzhang at sd onlayer role with dissolve
    shuyu "唔……"
    "怎么说呢，她的情绪有些奇怪，发言听起来也显得违和。"
    "但是此刻的我也无法继续这个话题了，万一露出什么马脚，就万事休矣。"
    "于是，我只好默许她的做法，不再发表意见。"
    luxi "就这样扔在这里吧。"
    show fj kuaidi onlayer background with dissolve
    "所幸她只是随手将盒子丢进了桌子下面的垃圾桶里，就这样离开了客厅。"

    #黑屏转场
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $ quick_menu = True
    #黑屏转场

    play music "audio/music/银河系-欢乐欢快.ogg" fadein 1.0
    scene bg ketingyewan onlayer background with dissolve
    shuyu "呼……"
    "——真是吓死我了！"
    "还好有惊无险，我只要从垃圾桶里把东西捡回去就没事了。"
    shuyu "……"
    show fj lajitong onlayer background with dissolve
    "我蹲在客厅唯一的一个垃圾桶前，把半满的桶翻了一遍又一遍，然而那个两个纸巾盒大小的盒子却凭空消失了。"
    shuyu "……奇怪。"
    "我把垃圾桶翻了过来，底下也没有洞——即便有洞，在这种情况下也只会漏到地板上，绝不会凭空消失才对。"
    show sd 28_1 at sd onlayer role with dissolve
    luxi "……你在找这个吗？"
    show sd 28_2 at sd onlayer role with dissolve
    shuyu "啊，感谢，帮大忙……噫！"
    hide sd 28_2 at sd onlayer role with dissolve
    "我相当自然地从鹿溪手中接过那个盒子，但是紧接着我就像被它烫到了一样缩回了手。"
    shuyu "你你你你怎么……！？"
    luxi "你不是在找这个快递吗？"
    shuyu "……我只是，有点好奇里面是什么。"
    luxi "只是好奇吗？"
    "她举着盒子向我逼近，瞳孔中明晃晃地写着“不信”。顺便从中抽出个抱枕周边。"
    show fj baozhen at sd onlayer role with dissolve
    luxi "难道不是因为知道里面是什么，所以才这么着急地去找？"
    shuyu "你、你在说什么啊，你是想说我就是那个“舍言”吗？"
    luxi "……还想狡辩一下吗？"
    shuyu "……"
    luxi "“舒谕”各自的左半边就是“舍言”吧？"
    shuyu "唔……"
    "都已经被分析到这一步了吗……"
    "这下只能求她帮我保密了……吧？"
    "…………“保密”？"
    "有哪里不对……"
    hide fj baozhen at sd onlayer role with dissolve
    shuyu "那个……"
    luxi "你还有什么想说的？"
    shuyu "……你是怎么知道《双生》要改编成广播剧的？"
    luxi "……哎？"
    scene bg ketingyewan onlayer background with dissolve
    "看起来完全没料到我会做出反击，眼前的少女完全没有了刚才咄咄逼人的样子。"
    shuyu "很奇怪啊，这个计划还在保密阶段，应该只有内部人员才知道这件事……"
    shuyu "你究竟是……？"
    luxi "……你、你先不要转移话题！"
    show sd 28_3 at sd onlayer role with dissolve
    "她脸颊绯红，方寸大乱的模样。"
    luxi "你先告诉我，你到底是不是舍言老师！"
    shuyu "……"
    show sd 28_4 at sd onlayer role with dissolve
    "我移开了视线。"
    shuyu "我要是说我真的不是，你信吗？"
    luxi "当然不信！"
    shuyu "那我否认也没有意义了呀。"
    hide sd 28_4 at sd onlayer role with dissolve
    "我耸了耸肩膀，放弃了这难看的最后挣扎。"
    shuyu "……但是，你究竟是怎么知道那件事的？"
    luxi "这、这不用你管吧！"
    shuyu "……"
    "对于已经暴露身份且破罐破摔的我来说，此时反而失去了心理负担，用眼神紧紧地盯着她。"
    luxi "……"
    luxi "……咳咳。"
    show sd 05 at sd onlayer role with dissolve
    "在我的注视之下，她不情不愿地清了清嗓子，然后——"
    luxi "……姐姐，我已经不是小孩子了，你什么时候才能好好看着我呢……"
    shuyu "诶！！！！！！！！！！！！"
    hide sd 05 at sd onlayer role with dissolve
    "如果不是面对面亲耳所听，我压根不相信这样的声音是出自同一个人之口。"
    "她用着与平时完全不同的声线，念出了我再熟悉不过的台词。"
    shuyu "你是那个……“魔法少女小爱”？"
    show luxisd lianhong at sd onlayer role with dissolve
    luxi "直接叫小爱就可以了！"
    shuyu "……原来你会觉得羞耻的啊……"
    hide luxisd lianhong at sd onlayer role with dissolve
    "当初看到配音表的时候倒还没什么感觉，以为在那个业界这属于比较常规的圈名。"
    "现在看来本人也并没有这么认为。"
    "然而，比起这个羞耻的圈名，这样难以相信的巧合更让我震惊。"
    "要不是眼前的少女脸色正变得越来越难看，我多少想好好聊聊这件事。"
    show luxi zhengchang at stand_right onlayer role with dissolve
    luxi "没想到总算是在这种情形下遇到了你，舍言老师！"
    show shuyu zhengchang at stand_left onlayer role with dissolve
    shuyu "……这种时候不用叫我老师也没关系……"
    "鹿溪摇了摇头。"
    show luxi shengqi at stand_right onlayer role with dissolve
    luxi "所以，那些接二连三被打回的试音……"
    "她气鼓鼓地瞪着我，像是要用视线把我瞪个对穿似的。"
    luxi "……究竟是哪里配得不好啊！？"
    shuyu "这、这个……"
    "虽说理直气壮地把女主的试音打回去好几次，但是实际面对面的时候，我就完全失去了那样的魄力。"
    shuyu "大概……还是配出来的感觉跟我想象中不太一样吧？"
    "——而且，我大概能理解自己，为什么一开始听到女主的试音会觉得那么的不自然。"
    "可能跟我多多少少从里面听出了一些鹿溪的味道，才会觉得怪异吧。"
    luxi "……"
    hide luxi shengqi at stand_right onlayer role with dissolve
    hide shuyu zhengchang at stand_left onlayer role with dissolve
    show luxisd buzhikefou at sd onlayer role with dissolve
    "她还是一副不置可否的表情，看得出来对我的回复不甚满意。"
    luxi "这样的说法这几天我已经听过很多次了！"
    shuyu "呃……"
    luxi "有没有更加具体的方向呢？"
    shuyu "这个就……"
    hide luxisd buzhikefou at sd onlayer role with dissolve
    "我想了想，干脆说出了一个会让人觉得极其不专业的说法。"
    show shuyu zhengchang at stand_left onlayer role with dissolve
    shuyu "你有没有试着先把《双生》看完呢？"
    show luxi zhengchang at stand_right onlayer role with dissolve
    luxi "……啊？"
    luxi "你是说要把原作看完吗……"
    "她的脸上表情复杂。"
    shuyu "是、是啊！如果连发生在角色身上的故事都不了解的话，当然就没办法好好塑造这个角色吧！"
    luxi "……你说得确实也有道理，只不过时间上……"
    show shuyu kaixin at stand_left onlayer role with dissolve
    shuyu "我现在就可以把全文发给你。"
    shuyu "……只不过……你得帮我保密，特别是对我们的“父母”。"
    luxi "要保密的话，彼此彼此吧？"
    shuyu "……咦？做配音有什么必须要保密的必要吗？"
    luxi "……这是我的事。"
    hide shuyu kaixin at stand_right onlayer role with dissolve
    hide luxi zhengchang at stand_left onlayer role with dissolve
    show fj xingkong onlayer background with dissolve
    "她扭过了头，似乎不愿意多说。"
    shuyu "好吧……"
    "我适时地没有继续往下问什么，话题也在这暂时告一段落。"
    "虽然如此，但是互相为对方保守秘密的感觉，是不是总算有点像是姐妹了呢？"

    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene op onlayer background with dissolve
    $ renpy.pause(83,hard  = True)
    scene black onlayer background
    pause 2.0
    $ quick_menu = True
    window show
    #转场

    play music "audio/music/心之忆.ogg" fadein 1.0
    play sound "audio/effect/敲门的声音.ogg"
    "就在我把文本发给她的第二天，我的房间门被敲响了。"
    "在这之前，我们发生最多的交流还是在饭桌上。"
    "于是，我带着半分惊喜和忐忑打开了门。"
    show fj menkuanglianhong onlayer background with dissolve
    luxi "你给我发的是什么啊！？"
    "——很显然，这个妹妹对我的态度发生了翻天覆地的变化。"
    "但是，很难说这样的变化是好是坏。"
    shuyu "诶？"
    "面对这样气势汹汹的鹿溪，我心虚地掏出了手机，找到昨天为了发文件才加上的好友，确认了文件名并没有问题。"
    shuyu "……双、双生啊？没发错啊……"
    luxi "唔！"
    "这下反而是她张大了嘴，一时语塞。"
    shuyu "……所以……有什么问题吗？"
    luxi "配音导演她……也没跟我说过这个广播剧的原作是“这种”尺度啊……"
    shuyu "啊……"
    "原来是这方面的问题吗？"
    "虽然总的来说每次发出去的版本在经过了责编的把控之后都处于一个勉强可以过审的尺度，"
    "但说不定对她来说这样也已经是太过于刺激了？"
    shuyu "我想……大概广播剧会更加收敛一点吧……"
    "——那当然，因为台本就是我来改编的。"
    luxi "是、是吗？"
    scene bg bedroom_day onlayer background with dissolve
    show luxisd songkouqi at sd onlayer role with dissolve
    "她看起来略微松了口气。"
    luxi "我一开始以为接到了一个不错的单子呢，但要是后面的肉戏这么多的话，就不得不重新考虑了……"
    shuyu "啊？肉戏？"
    hide luxisd songkouqi at sd onlayer role with dissolve
    "我从对话中察觉到了一丝违和。"
    "那个每次都恨不得帮我把脖子以下的描写都删掉的责编，会保留这么多的肉戏吗？"
    show sd 06_1 at sd onlayer role with dissolve
    luxi "……为什么你像是不知道有这么一回事一样？"
    shuyu "哦……"
    "我重新打开那份文件，快速地浏览了一下，这才恍然大悟。"
    shuyu "我好像把给编辑之前的未删减版本发给你了。"
    luxi "……我就想说嘛！这种尺度怎么过审的嘛！"
    show sd 06_2 at sd onlayer role with dissolve
    shuyu "啊哈哈，多亏了编辑小姐姐，要不是她我就得饿肚子了。"
    luxi "……虽然不太懂，但是编辑一般不是来干这个的吧？"
    shuyu "这也算是校对工作的一环吧！"
    luxi "我可没听说过不经校对的话连发都发不出去的小说。"
    shuyu "……其实换个平台也不是不能发出去……收费的那种。"
    show sd 06_3 at sd onlayer role with dissolve
    luxi "啊？"
    shuyu "咳咳……我马上给你换个版本……"
    luxi "……不用了，我已经看完了。"
    shuyu "……"
    hide sd 06_3 at sd onlayer role with dissolve
    "这下轮到我不好意思了。"
    show fj tuoxiexiangdui onlayer background with dissolve
    shuyu "真是辛苦你了……"
    "看来我多少小看了她作为声优的敬业程度。"
    luxi "……其实也是因为还挺好看的。"
    luxi "撇开那些肉戏的话。"
    shuyu "哦、哦……谢谢。"
    "我不自然地道谢，忽然有些局促。"
    "身为网络作家的我，其实很少面对当面的夸奖。"
    "无论是多少赞美的留言，只是隔着屏幕的话，我还算习惯。"
    "然而这样直接的肯定却让我有些许的措手不及。"
    luxi "不过……我也理解你为什么不想让家人知道自己写什么了……"
    shuyu "啊……"
    luxi "我以前一直以为舍言老师是一位男性呢。"
    shuyu "不要叫我老师啦……还有同样的话当初我的编辑也说过。"
    shuyu "这到底是什么刻板印象啊。"
    luxi "咳咳……与其说是刻板印象不如说是因为你写得太……"
    shuyu "……太色了？"
    luxi "可以这么说。"
    shuyu "哎呀~我也没有很刻意去写啦。"
    luxi "……这还是没有刻意的结果吗……"
    play sound "audio/effect/慢走.ogg"
    show fj tuoxielikai onlayer background with dissolve
    "她忽然站了起来，背着手走了几步，像是想到了什么，偷偷瞄了我一眼。"
    luxi "说起来，你……为什么会选这个题材啊？"
    shuyu "……那肯定是因为百合文最近数据比较好啊。"
    luxi "诶？只是因为数据吗？"
    shuyu "那当然啦，我们职业写手就是这么俗气啦，让你失望了？"
    luxi "……没、没有啦。"
    "她甩了甩头，却还是露出了一副若有所思的模样。"
    scene bg bedroom_day onlayer background with dissolve
    shuyu "比起这个……"
    show shuyu zhengchang at stand_left onlayer role with dissolve
    "我转过话题，将谈的内容拉回到了一开始。"
    shuyu "你看完全文之后，有什么感觉？"
    show luxi zhengchang at stand_right onlayer role with dissolve
    luxi "我觉得女主也太别扭了，要是早点直球告白的话，后面也没有这么多麻烦了！"
    shuyu "……哈？"
    luxi "……嗯？"
    shuyu "扭捏是戏剧需求嘛……不过我不是在问你这个，我是在问你对角色的感觉啊！"
    shuyu "你难道忘了自己是为了什么去看原文吗？"
    hide shuyu zhengchang at stand_left onlayer role with dissolve
    hide luxi zhengchang at stand_right onlayer role with dissolve
    show luxisd zuiying at sd onlayer role with dissolve
    luxi "当、当然没有忘记啊！"
    "她挺起了胸膛。"
    luxi "我看的时候一直在琢磨角色的心境……"
    show luxisd lianhong at sd onlayer role with dissolve
    luxi "只不过……身为女孩子却喜欢上女孩子的心境，没那么好体会呢……"
    shuyu "唔……"
    hide luxisd lianhong at sd onlayer role with dissolve
    show fj zhuomianshangdeshu onlayer background with dissolve
    "这倒是一个盲区。"
    "不得不说，这或许是一个会产生阻碍的问题。"
    "如果对于声优来说，她所要倾诉、要表达的对象很模糊的话，那展现出来的情绪，自然会差很多吧？"
    shuyu "……但是这确实也很难去体验吧……"
    "我也知道这种要求多少有些强人所难了。"
    shuyu "不如就这样算了吧，下次我去跟那边说一声好了。"
    luxi "诶？说一声是指？"
    shuyu "让那边通过试音呀，也没什么好调整的了。"
    "听到这个消息，我满以为会开心的鹿溪反倒是皱起了眉头。"
    scene bg bedroom_day onlayer background with dissolve
    show luxi shengqi at stand_right onlayer role with dissolve
    luxi "……不要。"
    show shuyu zhengchang at stand_left onlayer role with dissolve
    shuyu "诶？"
    luxi "我不要这样。"
    shuyu "那……"
    "我看着她，名为鹿溪的女生脸上挂着我所不能理解的倔强和坚持。"
    show luxi zhengchang at stand_right onlayer role with dissolve
    luxi "对不起，我知道你是为我好……"
    luxi "不过这么做的话，感觉就像凭关系走后门了一样，我不喜欢这种感觉。"
    luxi "而且，我确实没有达到你想要的效果对吧？"
    shuyu "这个的话……"
    hide shuyu zhengchang at stand_left onlayer role with dissolve
    hide luxi zhengchang at stand_right onlayer role with dissolve
    show shuyusd siyuyan at sd onlayer role with dissolve
    "我有些尴尬地别过脸。"
    "当初打回去的决定也是我白纸黑字写下来的，事到如今否定自己的想法也怪怪的。"
    hide shuyusd siyuyan at sd onlayer role with dissolve
    luxi "不过……"
    show sd 07_1 at sd onlayer role with dissolve
    "听到这个开头，就在我以为事情会有所转机的时候，她却气势十足地用手指指着我。"
    luxi "这下我可以直接跟原作者对接了，你就跟我一起把女主的试音调整到满意为止吧！"
    shuyu "……我觉得配音这种事还是得找更加专业的人来指点吧？"
    luxi "你提否决的时候可不是这么说的。"
    shuyu "那是编辑那边非要我给意见嘛！"
    luxi "也没有非要你否决吧……"
    "她看起来眼白都快翻到天上去了。"
    luxi "你不会不想负责吧，舍言老师？"
    shuyu "别叫我老师。"
    show sd 07_2 at sd onlayer role with dissolve
    luxi "我不仅要叫，等爸爸他们回来了我还要当着他们的面叫呢。"
    shuyu "等等……！"
    "我的脸僵住了，一瞬间冷汗都流了下来。"
    shuyu "你这是在威胁我吗，“魔法少女小爱”？"
    show sd 07_3 at sd onlayer role with dissolve
    luxi "唔……！"
    "她也抱住了脑袋，把身子蜷缩了起来。"
    luxi "……你也太卑鄙了！"
    shuyu "哪有你这样倒打一耙的！"
    show sd 08 at sd onlayer role with dissolve
    luxi "……"
    "少女抬起了埋在膝盖之间的小脸，满脸通红。"
    luxi "……那我也没什么见不得人的。"
    "她小声地说道，脸上是泫然欲泣的决绝。"
    hide sd 08 at sd onlayer role with dissolve
    shuyu "……"
    "心脏猛地漏跳了一拍。"
    "这种感觉，倘若说是害怕，未免也过于单纯了。"
    "……那又是什么呢？"
    shuyu "……我投降。"
    "在未知真相的悸动之下，很显然我没办法再坚持己见。"
    "为了平复她和我自己的情绪，我只得向她妥协。"
    shuyu "就照你说得做吧，我会好好对你负责的。"
    luxi "……好，就这么说定了哦。"
    show fj yaohuangdeshou onlayer background with dissolve
    "她一改刚才的委屈模样，直接抓住我的手上下摇动。"
    "——该说她是情绪变化迅速呢，还是我根本就上当了呢……"
    shuyu "好了好了，我不会反悔的。"
    "我带着已经开始后悔的心情如此保证，鹿溪看起来完全没在意我的样子。"
    luxi "所以，我们开始吧。"
    shuyu "开始……开始什么？"
    show fj tuoxielikai onlayer background with dissolve
    luxi "先把这一次我重新录的十条试音听一下并给出建议吧。"
    shuyu "……"
    play sound "audio/effect/慢走.ogg"
    "她边说边走出我的房间，应该是准备去拷贝录音文件。"
    show sd 09 at sd onlayer role with dissolve
    luxi "对了。"
    stop sound
    "少女忽然又折返了回来，从门框后面探出半张认真的小脸。"
    luxi "我先说好了，事到如今如果敷衍了事的话，我是真的会生气的。"
    shuyu "……我也没打算敷衍了事啦。"
    hide sd 09 at sd onlayer role with dissolve
    "——虽说如此，但是工作量又实实在在地增加了。"

    #黑屏转场
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $ quick_menu = True
    #黑屏转场

    play music "audio/music/Venus.ogg" fadein 1.0
    "该说是不出预料吗，最终好好听完那十条试音之后，我依然得出了“感觉不对”的感想。"
    "鹿溪她一副颇受打击的样子回自己房间去了，说是要自己再品一下角色。"
    shuyu "……"
    "我拍了拍自己的脸，接着点开跟责编的聊天框。"
    show fj windowduihuajieshou onlayer background with dissolve
    "那上面显示的最后一条聊天记录，赫然写着“再不行的话，我们这边就安排换人吧。”"
    shuyu "唔……"
    "我的指尖停留在键盘上。"
    show fj windowduihuashuru onlayer background with dissolve
    "——我当然知道这不是她想要的方式，她已经明确告诉过我了。"
    "但是，机会并不是没有保质期的。"
    "在所谓“大人的世界”里，等待的耐心通常少之又少。"
    "而且我也相信，某种程度上，她已经是最好的选择。"
    shuyu "……这可不是出于私心啊……"
    "我喃喃着，双手在键盘上敲击。"
    show fj windowduihuahuanren onlayer background with dissolve
    "——“下一次试音就通过吧，我觉得也改得差不多了。”"

    #时间转场
    window hide
    $ quick_menu = False
    stop music
    scene fj qingkong onlayer background with dissolve
    pause 2.0
    scene fj huanghun onlayer background with dissolve
    pause 2.0
    window show
    $ quick_menu = True
    #时间转场

    play music "audio/music/乡愁.ogg" fadein 1.0
    scene bg bedroom_light onlayer background with dissolve
    show sd 10 at sd onlayer role with dissolve
    luxi "怎么样？"
    "我脱下耳机的时候，坐在一旁的鹿溪就迫不及待地凑了过来。"
    luxi "这一版我还挺有信心的哦。"
    shuyu "唔……还不错？"
    luxi "……"
    hide sd 10 at sd onlayer role with dissolve
    "她盯着我的脸看了半天，最后深吸了一口气。"
    luxi "……说吧，还有哪里不满意啊？"
    shuyu "唔！"
    "是我表现得太过于明显了吗？"
    luxi "你的视线晃得太明显了啦！"
    shuyu "……啊，其实吧，也没有什么不满意的了……"
    luxi "……但是？"
    shuyu "但是……"
    "我游移的视线回到了她的身上，看着她清澈认真的眼神，忽然对自己即将要说的话感到了不好意思。"
    shuyu "你啊，就是那个……没有恋爱经验吗？"
    luxi "……咦？"
    show luxisd lianhong at sd onlayer role with dissolve
    "她眨了眨眼睛，慢了几秒钟才反应过来我的问题，双颊染上了羞红。"
    luxi "没、没有啊，怎么了？"
    shuyu "……我看你的履历，好像配了不少恋爱游戏呢？"
    luxi "干、干嘛啦！没谈过恋爱就不能给恋爱游戏配音了吗？！"
    shuyu "我也没说不行……"
    hide luxisd lianhong at sd onlayer role with dissolve
    show sd 07_2 at sd onlayer role with dissolve
    luxi "那、那你呢？能写出女孩子贴贴的作品，你的经验一定很丰富吧？"
    shuyu "呜……"
    hide sd 07_2 at sd onlayer role with dissolve
    "软肋被戳中了。"
    "我，作为一名写恋爱题材小说的写手，并没有谈过恋爱。"
    "也就是说，相关经验是零。"
    shuyu "……我又不是体验派的，就算、就算没有经验，能写好就行了嘛！"
    luxi "居然真的是这样吗……"
    "眼前的少女一副难以置信的模样。"
    luxi "难道你不是因为喜欢女孩子才会写出这样的作品？"
    shuyu "……我说过了，只是因为百合卖得好而已！"
    show luxisd lianhong at sd onlayer role with dissolve
    shuyu "不然难道会去配百合作品的声优都是百合吗？！"
    luxi "唔……"
    show luxisd zuiying at sd onlayer role with dissolve
    "她搔了搔脸颊，别过了脸。"
    shuyu "还是不要纠结这个问题了吧……"
    hide luxisd zuiying at sd onlayer role with dissolve
    "我几乎是内心呻吟着强行改变了话题。"
    shuyu "我也就是这么一说，没有经验就没有吧，没关系的。"
    luxi "……"
    show sd 11 at sd onlayer role with dissolve
    luxi "我觉得也不用这么早下结论。"
    shuyu "嗯？"
    luxi "没试过之前，谁也不知道这是不是正确答案吧！"
    shuyu "……你想说什么？"
    luxi "我想说，“没有经验”或许确实是答案呢？"
    hide sd 11 at sd onlayer role with dissolve
    show fj huangzhangyanjingtexie at sd onlayer role with dissolve
    "她的眼波流转，带着露水一般清澈的瞳孔最终定格在了我身上。"
    "湿润的视线与先前刚认识时的冷淡简直判若两人。"
    shuyu "……"
    hide fj huangzhangyanjingtexie at sd onlayer role with dissolve
    "我按捺住不知为何忽然开始小鹿乱撞的心，不再去看她的眼睛。"
    show luxisd lianhong at sd onlayer role with dissolve
    luxi "要试试看跟我搭戏吗？舍言老师？"
    shuyu "不行。"
    show luxisd waitou at sd onlayer role with dissolve
    luxi "……诶？"
    shuyu "……你要是不叫我老师的话，我倒是可以考虑一下。"
    luxi "啊……那你想让我怎么称呼你？"
    shuyu "呼……"
    hide luxisd waitou at sd onlayer role with dissolve
    "听到这句话，我叹了口气。"
    shuyu "你该不会忘记了，我现在名义上算是你的“姐姐”吧？"
    luxi "……是诶。"
    show luxisd lianhong at sd onlayer role with dissolve
    "她小小地愣了一下，旋即露出了有些不好意思的表情。"
    luxi "这么说来，还有些害羞呢。"
    shuyu "……在这一点上，我非常感同身受。"
    shuyu "身为独生女活了这么久之后，忽然多了一个妹妹什么的……"
    luxi "是啊……"
    show luxisd huaixiao at sd onlayer role with dissolve
    luxi "……姐姐。"
    hide luxisd huaixiao at sd onlayer role with dissolve
    show shuyusd lianhong at sd onlayer role with dissolve
    shuyu "唔！"
    shuyu "……突然这么喊一声也太犯规了吧。"
    hide shuyusd lianhong at sd onlayer role with dissolve
    "这样的突然袭击，对心脏实在不太友好。"
    luxi "嗯~原来被叫姐姐也需要做心理建设吗？"
    "她像是恶作剧成功的小恶魔一样凑过来窥探我的表情，我不动声色地扭过了头。"
    shuyu "……所以，你刚才说的“搭戏”具体是指什么？"
    luxi "哦，那个啊。"
    show sd 12 at sd onlayer role with dissolve
    "眼见我躲了过去，她也不再追击，而是抱着双手直起了腰。"
    luxi "具体来说就是担任对手戏的角色，帮我入戏。"
    "——听起来比让我给试音提意见还要扯。"
    hide sd 12 at sd onlayer role with dissolve
    shuyu "虽然我不太懂一般是怎么做的……"
    shuyu "不过这听起来需要专业人士吧？"
    luxi "不，姐姐你就可以了。"
    shuyu "真、真的吗？可我根本就不会配音诶……"
    luxi "……没关系，你只要做自己就好了。"
    show luxisd huaixiao at sd onlayer role with dissolve
    "她不知道是想到了什么，眼睛眯了起来，像是得到了新玩具的孩子，嘴角带着轻飘飘的笑意。"
    shuyu "……诶？做自己？"
    shuyu "为什么是做自己？不是要搭戏吗？"
    hide luxisd huaixiao at sd onlayer role with dissolve
    luxi "……因为你就是“姐姐”啊。"
    shuyu "……"
    scene fj xingkong onlayer background with dissolve
    luxi "是只属于我的“姐姐”。"
    shuyu "是、是这个意思啊。"

    #无意义停顿
    window hide
    $ quick_menu = False
    pause 3.0
    window show
    $ quick_menu = True
    #无意义停顿


    play music "audio/music/银河系-欢乐欢快.ogg" fadein 1.0
    scene bg bedroom_light onlayer background with dissolve
    "怎么回事？"
    "是搭戏已经开始了吗？"
    show luxi zhengchang at stand_right onlayer role with dissolve
    luxi "……不行。"
    luxi "你这也太僵硬了，自然一点。"
    show shuyu zhengchang at stand_left onlayer role with dissolve
    shuyu "这对我来说太强人所难啦……"
    luxi "你就和平时一样就可以了。"
    show luxi kaixin at stand_right onlayer role with dissolve
    luxi "……反正你笔下的那个姐姐也是个迟钝的木头脑袋对吧？"
    shuyu "是这样没错……等等，“也”是什么意思？"
    "这个说法怎么听起来像是在暗示什么一样。"
    "——难道我看起来像是个“迟钝的木头脑袋”吗？！"
    luxi "只是一些个人的偏见？"
    shuyu "……哪有人会把偏见说出来的啊……"
    luxi "大部分恋爱故事里，互相隐而不谈就是造成误解的根本原因哦。"
    "所以说那是为了戏剧性啦……"
    "身为喜欢用这种手法来写恋爱故事的作者，我被这么说得面子上有些挂不住了。"
    luxi "不过呢……"
    luxi "不管你是哪种发展，教教我女孩子之间恋爱的感觉好吗？"
    hide shuyu zhengchang at stand_left onlayer role with dissolve
    hide luxi kaixin at stand_right onlayer role with dissolve
    show sd 13 at sd onlayer role with dissolve
    shuyu "唔……"
    "她靠得也太近了，身上散发的香气幽幽地填满大脑。"
    "理智消失了。"
    shuyu "如、如果说这样对你理解角色有帮助的话……"
    luxi "有没有帮助要做了才知道~"
    shuyu "说得也是啊……"
    hide sd 13 at sd onlayer role with dissolve
    "我顺着她的话点了点头。"
    "——要是这样的“角色扮演”之后并没有什么用，那也不是我的错。"
    luxi "所以，姐姐，你忙了这么久很累了吧？要不要帮你捶捶背？"
    shuyu "啊，你这么一说好像确实有点累了……"
    "我伸展了一下身体，常年对着电脑写作之后，时不时地会感觉脖子跟肩膀有些僵硬。"
    "好在我现在还算年轻，只要休息一下就能缓解，不过若是打算长久地干这一行的话，这方面的保健还是得开始注意起来了吧。"
    luxi "那就……"
    show sd 29 at sd onlayer role with dissolve
    "一旦决定了要做某事之后，展现出强大行动力的少女立马站到了我身后，小小的拳头轻柔地落在肩膀上。"
    luxi "这个力度怎么样？"
    shuyu "唔……感觉可以再用力一点……"
    "这样？"
    "感觉到她稍稍用力了一点，不过增加的幅度非常小心，像是怕弄疼我一样。"
    shuyu "嗯~很舒服……"
    hide sd 29 at sd onlayer role with dissolve
    "我微微眯起了眼睛。"
    "在她富有节奏的轻捶中，身体感觉酥酥麻麻的，仿佛变轻了一样。"
    shuyu "啊不过，这个力度要是会累的话，就再轻点好了。"
    luxi "那倒不会，我没那么柔弱……"
    luxi "……而且，这是为了姐姐你……"
    shuyu "……"
    "——看起来是已经进入状态了吗？"
    "虽然这个状态感觉怪怪的，不过能享受到这样的按摩也让人没什么怨言就是了。"
    "单单看现在的样子……即便说我们是关系很好的亲姐妹也不会有人不相信吧？"
    "明明不久之前还在想着如何跟这个新妹妹搞好关系，却意外地在这种时候达成了。"
    luxi "嗯……姐姐……你肩膀跟脖子中间这里，肌肉的感觉很僵硬啊，平时这里会不舒服吗？"
    shuyu "唔，没想到这都被你发现了……你不会专门学习过吧？"
    luxi "嘿嘿，只是现学现卖而已，这个按摩的手法也是，没想到歪打正着了。"
    shuyu "啊呜……现学现卖就能做得这么好啊……"
    "我感受着她将手法转变成揉捏，整个上半身都放松了下来。"
    "脑袋都要放空了……"
    luxi "……那么接下来……"
    play music "audio/music/欢桃.ogg" fadein 1.0
    show CG01_01 onlayer background with dissolve
    "身后的少女停止了按摩，转而坐到我面前，还沉浸在余韵中的大脑还没反应过来，她忽然抓住了我的小腿。"
    shuyu "……诶？"
    "脑袋清醒过来的时候，她的指尖赫然已经按上了我的脚背。"
    shuyu "这、这是……"
    luxi "嗨咻……嗯？你忘了吗？你自己写的剧情啊。"
    shuyu "什么……"
    "听到这句话，我愣住了。"
    "事实上刚看到这一幕的时候，我就有所察觉，只是没想到她真的在复刻我在《双生》里写过的剧情。"
    luxi "那一场姐妹俩逛完街回家之后，妹妹给姐姐按摩脚的剧情。"
    show CG01_02 onlayer background with dissolve
    shuyu "我当然记得剧情……只不过……呜……"
    "糟糕，她的手法太过于舒服了……"
    shuyu "但是……我……平时在家码字……又用不上脚……！"
    "这种又痒痒又酥爽的感觉，实在是让人抑制不住地想要扭动身体。"
    luxi "……但是按起来很舒服对吧？"
    shuyu "呜……"
    "脸上感觉越来越烫，但身体却说不出什么话来反驳。"
    "……这真的是现学现卖能有的技术吗？！"
    luxi "唔……这样的妹妹……应该是什么心情呢？"
    "她继续按着，眼神却抬起来与我的视线相交。"
    "兴许是按摩让她消耗了一些体力，鹿溪小小的脸蛋上有些一抹鲜艳而香甜的红晕。"
    "……“香甜”吗，我为什么会想到这种形容词啊……"
    hide CG01_02 onlayer background with dissolve
    show CG01_01 onlayer background with dissolve
    shuyu "这个地方的话……唔……应、应该是感觉着迷、奉献和……色气？"
    luxi "……色气？"
    shuyu "不要只关注最后一个词啦……！"
    luxi "诶……姐姐你……原来是这么考虑的啊……"
    shuyu "那也是为了服务读者……才会这么去设计的。"
    luxi "……真的吗？"
    "她看向我的眼神中带了一丝似笑非笑的奇怪笑意，我被盯得心虚地撇过了头。"
    luxi "那在现实中看到这个情景……你是怎么想的呢？"
    shuyu "……为什么变成你来问我问题了……唔……"
    "实在是搞不懂为什么她忽然开始反客为主，但是脑袋就是顺着她所说的话延伸开来。"
    luxi "……接下来是脚掌了哦？"
    show CG01_03 onlayer background with dissolve
    shuyu "呜……"
    "脚掌的敏感程度远远超过脚背，这种想要逃跑又想要继续被按摩的感觉在内心横冲直撞。"
    shuyu "……"
    "应该作为妹妹搞好关系的少女，此刻却在帮我按脚。"
    "这应该算是没有超过世间普通姐妹的亲昵程度吧？"
    "——所以我到底在动摇什么啦！"
    shuyu "……只是、只是按脚而已……舒服倒是很舒服啦……"
    luxi "……这样啊……"
    shuyu "而且……为什么是你在问我问题啊……"
    "我拼命忍住脊髓之间过电一样的感觉，用嗔怪的眼神看着她。"
    luxi "那当然是……为了捋清人物之间的关系呀。"
    shuyu "是、是吗……"
    "我不置可否，但是鹿溪总算是停下了手上的动作，我的内心竟然有一丝失落。"
    shuyu "结束了吗？"
    luxi "嗯……结束了。"
    shuyu "呼……"
    "我放松了身子，心跳也终于慢慢平复。"
    luxi "……那我要开始按另一只脚了哦。"
    shuyu "……诶？"

    #无意义停顿
    window hide
    $ quick_menu = False
    pause 3.0
    #无意义停顿

    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene movie_pass onlayer background with dissolve
    $ renpy.pause(6,hard  = True)
    scene black onlayer background
    pause 2.0
    $ quick_menu = True
    window show
    #转场
    play music "audio/music/心之忆.ogg" fadein 1.0
    show fj windowzhuomian onlayer background with dissolve
    "在不提也罢的按摩结束后，鹿溪拍了拍手就干脆利落地离开了房间，"
    "而我则像是丢失了什么重要的东西一样，眼神空洞地坐在自己的电脑桌前，久久没有动弹。"
    shuyu "……？"
    "有一股，陌生的食物香气飘了过来。"
    "——是隔壁人家的饭香味吗？"
    "不知不觉，都已经到了饭点，得去做点什么填饱我们两个人的肚子。"
    shuyu "……不过这还是第一次闻到这么香的味道……"
    "我一边自言自语，一边走向客厅——"
    play sound "audio/effect/慢走.ogg"
    shuyu "……咦？"
    show fj manzhuofancaishaoyige onlayer background with dissolve
    "餐桌上已经摆好了各色菜肴，散发着烟火气息的厨房里还传出了炒菜的声音。"
    shuyu "这个味道是……"
    "不会有错的，是刚才闻到的香气。"
    "只是没想到这并不是从隔壁人家飘来的。"
    luxi "啊……饭马上做好了，你饿了吗，姐姐？"
    "鹿溪胸口围着我的围裙，从厨房探出半个身子。"
    shuyu "原来你会做饭啊！"
    "顾不上其他的事情，我先把最让我震惊的事说在了前面。"
    "虽然我也不知道为什么自己就默认她不会做饭了，明明父母跟她本人都没有这么说过。"
    "现在看来她不仅会做饭，而且比我做得好多了。"
    "那之前那几天我绞尽脑汁做吃的，岂不是在班门弄斧？"
    luxi "嗯……会一点吧。"
    "她说着，脸上却挂着与话语完全相反的自信笑容。"
    shuyu "……"
    luxi "啊，在我做完之前不要偷吃哦？"
    shuyu "我又不是小孩子了。"
    luxi "嗯哼~"
    "她缩回了厨房，随着一阵忙活声，她端着最后一盘菜到了客厅里。"
    show fj manzhuofancai onlayer background with dissolve
    "坐着的我如今体会到了与她角色互换的感受。"
    "……但是，总感觉这样也不错。"
    shuyu "那个，你没有准备我的筷子吗？"
    "我坐下东张西望了一会儿后，发现少了最重要的餐具。"
    "然而正当我准备起身去厨房拿的时候，她忽然站了起来。"
    luxi "等等！"
    shuyu "怎、怎么了？"
    luxi "……筷子，是够的。"
    shuyu "……嗯？"
    "我没听懂她的意思，重新环视了一下周围，依然看不到筷子的影子——除了鹿溪自己手里的那一双之外。"
    "只见她紧紧地攥着自己手中的那双筷子，似乎天人交战了一番。"
    shuyu "……"
    "我心中腾出一股不祥的预感。"
    "——如果说身为原作者的我没猜到她要做什么的话，那显然是说谎。"
    "少女放弃了前几天与我面对面的座位，扭捏的坐到了我身边，跟我挤在了桌子同一边。"
    play music "audio/music/欢桃.ogg" fadein 1.0
    luxi "姐姐……"
    show CG02_01 onlayer background with dissolve
    "她嗫嚅着，然后用筷子夹起了一口菜。"
    luxi "……啊——"
    shuyu "这是……？"
    "我明知故问地挣扎着。"
    "虽然写的时候感觉很带感，但现实中实际面对这种行为，有着出乎意料之外的羞耻感。"
    "她红着脸，但却依然固执地保持着喂食的姿势。"
    luxi "……这是你小说里的事件，因为点外卖漏送了一份餐具，所以……"
    shuyu "啊……是、是这个剧情啊……"
    show CG02_02 onlayer background with dissolve
    "我徒劳地装傻充愣，夹着菜的筷子离我嘴巴又近了一步。"
    luxi "啊——"
    shuyu "……"
    "——这充其量说，就是演戏而已吧！"
    "既然想不出办法说服她，那不如就说服自己。"
    show CG02_03 onlayer background with dissolve
    shuyu "……啊——"
    "我用十分豁达坦荡的表情迎了上去，一口咬了下去。"
    "不熟练被喂食的我，牙齿硬碰硬地落在了筷子上。"
    "我有些难受地皱起了眉。"
    luxi "诶？"
    "她见我露出这样的表情，笨拙地打算从我嘴里抽出筷子。"
    shuyu "唔唔唔！"
    "我连忙更用力地咬住筷子、"
    shuyu "……"
    luxi "……"
    "——于是，两人形成了一股微妙的均势。"
    "但是……奇怪，用筷子吃饭原本是这么麻烦的事情吗？"
    show CG02_04 onlayer background with dissolve
    "我示意她不用动，然后自己慢慢向后，让筷子从我口中脱出，这下我们双方才松了一口气。"
    "然而，紧接着，空气中便弥漫着凝重的气息。"
    scene bg chufangdengguang onlayer background with dissolve
    "鹿溪沮丧地低着头，盯着手里用了将近二十年的餐具，像是忽然对使用它失去了信心。"
    show luxi nanguo at stand_right onlayer role with dissolve
    luxi "……怎么回事呢，是哪里出了问题吗？"
    show shuyu zhengchang at stand_left onlayer role with dissolve
    shuyu "……应该是熟练度的问题吧？"
    shuyu "我没有被喂食的经验，你应该也没有经常喂别人吃饭的经验吧？"
    luxi "这里为什么是疑问句啊！"
    shuyu "只是严谨一点啦。"
    show luxi shengqi at stand_right onlayer role with dissolve
    luxi "一般来说，这是需要熟练度的事情吗？"
    shuyu "我也不知道，毕竟我写的时候，也默认过程会很流畅。"
    show luxi zhengchang at stand_right onlayer role with dissolve
    luxi "原来如此，这是知识上的盲区呢。"
    show shuyu kaixin at stand_left onlayer role with dissolve
    shuyu "……如果这不是理所当然的事，那么这个桥段的处理应该可以更有意思一点才对，我想想……"
    luxi "唔……"
    show shuyu nanguo at stand_left onlayer role with dissolve
    shuyu "……可惜已经发出去的章节也改不了了，哎……"
    show luxi kaixin at stand_right onlayer role with dissolve
    luxi "姐姐！"
    show shuyu zhengchang at stand_left onlayer role with dissolve
    shuyu "嗯？"
    hide luxi kaixin at stand_right onlayer role with dissolve
    hide shuyu zhengchang at stand_left onlayer role with dissolve
    show fj manzhuofancai onlayer background with dissolve
    "我从思考中晃过神，眼前的少女看起来却有些不太高兴。"
    shuyu "……怎么了？"
    luxi "你刚才吃到了我做的菜对吧？"
    shuyu "嗯，吃到了……啊！"
    "我总算是为时未晚地反应了过来。"
    shuyu "……没想到你做饭这么好吃，以后做饭可以拜托给你吗？"
    luxi "诶……"
    "尽管我勉强也算是会做饭，但那水平只能算是为了不让自己饿死而达到的及格线罢了。"
    "如果家里有一个比我更会做饭的人，我自然会选择将厨师的位置拱手相让——"
    "——不，哪怕是硬塞也要让她收下这个头衔。"
    "看得出来，被夸奖的少女心情很不错。"
    luxi "……你先尝尝其它菜吧。"
    "她在努力隐藏自己雀跃的内心，但是嘴角扬起的弧度还是出卖了她。"
    shuyu "唔，可是如果我没记错的话，应该轮到我了吧？"
    luxi "……啊。"
    shuyu "原文里，因为缺少餐具，所以姐妹俩是相互喂对方吃东西的对吧？"
    "现在想来当初这个情节设计得真是相当没有效率——究竟谁会做这么麻烦的事情啊！"
    "这两人的行动逻辑完全就是笨蛋情侣吧！"
    luxi "你说得对。"
    shuyu "……不过本着研究的精神，我想试试看是不是刚才的手法出了问题。"
    luxi "嗯？"
    shuyu "比如说……"
    show CG02_05 onlayer background with dissolve
    "我接过筷子之后，夹了一块，专心地望着鹿溪。"
    shuyu "你试着跟刚才的我一样，接过我手中的土豆看看？"
    luxi "……哦哦，我试试。"
    show CG02_06 onlayer background with dissolve
    "她面向我抬起头，轻轻张开嘴，同时为了防止土豆掉在地上，还用一只手放在嘴边接着。"
    shuyu "嗯。"
    "我很简单地就将食物放入她的口中，双方在这个过程中都没有表现出痛苦的表情。"
    "接着，她合上了嘴。"
    show CG02_07 onlayer background with dissolve
    "筷子感觉到一股明显的外力，她的牙齿似乎跟刚才的我一样死死地咬了上去。"
    "有了刚才经验的我，任由她这样咬住，没有硬拔出来。"
    shuyu "……放松，你这样土豆是不会漏出来的，小心松开牙齿，让筷子退出来。"
    luxi "唔唔！"
    "她不知所措地点了点头，接着开始松开牙齿，我手中的筷子得以缓缓退出。"
    luxi "……唔！"
    show CG02_08 onlayer background with dissolve
    "不知道是因为紧张还是别的什么原因，退出的筷子带出了她的唾液。"
    "附着在餐具上的晶莹液体随着她的退后也拉出了一条银丝。"
    "直到筷子的前端离开她的口腔，那条透明的液体拉丝也拉出了两条弧线。"
    luxi "……嗯？"
    "终于，那条液体拉丝进入了鹿溪的视野，等她意识到那是什么的时候，表情僵住了。"
    shuyu "呃……"
    luxi "……！"
    scene bg chufangdengguang onlayer background with dissolve
    "没等我说点什么，她立马猛地退后几步，把那条银丝扯断了。"
    play sound "audio/effect/快走.ogg"
    "紧接着，少女捂着嘴，一路小跑着进了卫生间。"
    shuyu "……"
    shuyu "说起来，我刚才不会也……？"
    "这可真是不得了，但是看她完全没有心理准备的反应，我似乎不用太担心。"
    "等鹿溪从卫生间出来后，我们非常有默契地都闭口不提刚才的事情。"
    "于是这顿晚饭就在我对她的厨艺赞不绝口中结束了。"

    #黑屏转场
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $ quick_menu = True
    #黑屏转场

    play music "audio/music/Venus.ogg" fadein 1.0
    "完成洗漱后，我少有地直接躺到了床上。"
    "小说那边姑且有一些存稿，责编会帮我发出去，但主要还是……"
    shuyu "好累啊……"
    show fj tianhuaban onlayer background with dissolve
    "我翻过身，仰面朝天，看着熟悉又陌生的天花板。"
    "明明只是在配合她而已，没想到会让自己感受到如此的疲惫。"
    "而且，真的有必要做到这个程度吗……"
    play sound "audio/effect/敲门的声音.ogg"
    shuyu "……？"
    "静谧夜晚中的敲门声显得格外刺耳，让我稍微紧张了一下。"
    luxi "……是我。"
    "——当然也不会有别人了。"
    "………………"
    "…………"
    "……"
    show fj xingkong onlayer background with dissolve
    shuyu "所以，你有什么事吗？"
    luxi "……夜袭？"
    shuyu "……"
    "我一时语塞。"
    "她在我的单人床上蜷成了一团，在夜色下我完全看不清她的脸色，也不知道她说这话有几分是认真的。"
    shuyu "你啊，真的懂什么叫夜袭吗？"
    luxi "唔！"
    luxi "……开、开个玩笑而已，我什么都不会做的啦！"
    "——看来她确实懂。"
    "听她这么说，我总算是放心地躺了下去。"
    play sound "audio/effect/衣服摩擦.ogg"
    scene bg bedroom_black onlayer background with dissolve
    show sd 14_1 at sd onlayer role with dissolve
    "本身就是单人床的大小，两个人躺上去瞬间拥挤了起来。"
    "身体不由地紧贴在了一起。"
    luxi "……我一会儿就走。"
    "似乎发现了我们俩的窘境，鹿溪发出了闷闷的声音。"
    "——这么有礼貌且为他人着想的夜袭，我还是第一次见。"
    shuyu "所以，今天有什么收获吗？"
    luxi "诶？"
    shuyu "……就是你现在在做的这一系列的事。"
    luxi "……哦！"
    "她的声音从床的另一侧传来，背对着我的少女并没有给我看清她表情的机会。"
    luxi "……我觉得，收获还不错！"
    shuyu "真、真的吗？"
    "完全不明白她从今天的行动中体会到了什么。"
    luxi "是啊，想法啊、心情啊之类的……感受到了很多。"
    shuyu "……那就好。"
    "虽然我全程都抱着陪她过家家的心态尽力地配合，但既然她说有收获，那就是有……吧？"
    shuyu "说起来，你没有太勉强自己吧？"
    luxi "没有啊……为什么这么说？"
    shuyu "啊……"
    show sd 14_2 at sd onlayer role with dissolve
    "我翻了个身，用背对着她。"
    shuyu "……呃，你之前，好像挺讨厌我的？"
    luxi "诶……？"
    "一点一滴、一点一滴地，之前的不安与落寞化为语言，情不自禁地从胸中流淌而出。"
    shuyu "之前你几乎没什么表情，话也很少……"
    shuyu "……偶尔我会产生是不是突然闯入你的生活，让你讨厌了……之类的想法。"
    shuyu "但也实在不知道该做什么……"
    luxi "……对不起！"
    "少女忽然提高了声音。"
    luxi "我不知道……原来看起来是这样子的吗……"
    shuyu "……诶？"
    "为什么是她忽然开始了道歉？"
    luxi "我只是不知道该怎么面对……该说是害羞呢还是……但没想到看起来会变成那样……"
    shuyu "害、害羞？"
    "我愣住了。"
    "曾经思考过很多次她对我的态度，但“害羞”这种可能性实在没有被我考虑到。"
    "那样的沉默寡言，那样的冷若冰霜……在那坚硬表面覆盖之下的内心居然是害羞？"
    shuyu "为、为什么是害羞啊……"
    "我心脏砰砰地乱跳，为了掩饰内心的狼狈，只好又把话题抛了回去。"
    show sd 14_3 at sd onlayer role with dissolve
    luxi "那是因为……"
    luxi "……因为……"
    shuyu "……嗯？"
    luxi "总之不是因为讨厌就是了！"
    "她的语气忽然变得凶巴巴的，似乎在暗示我不该问的不要继续问下去。"
    shuyu "……好吧。"
    "我识相地闭上了嘴。"
    hide sd 14_3 at sd onlayer role with dissolve
    "可是在那之后，她却始终没有开口，但也没有要走的样子。"
    "经历了如坐针毡一般的漫长沉默之后，我终于忍不住再一次开口。"
    shuyu "……那个……你还醒着吗？"
    luxi "……"
    shuyu "……鹿溪女士？"
    play sound "audio/effect/衣服摩擦.ogg"
    "我起身探过脑袋，背对着我的娇小身躯蜷缩着，随着呼吸的节奏轻微地起伏。"
    shuyu "……睡着了吗……"
    show fj xingkong onlayer background with dissolve
    "我压低了声音自言自语，生怕吵醒了这个“毁了约”的坏小孩。"
    "她长长的睫毛微微抖动，舒缓地吸气、呼气——看起来半点没有要醒的样子。"
    "……应该是这几天都太累了吧。"
    "为了通过那个试音绞尽脑汁，而且可以想象她或许还有别的工作要完成。"
    "这样长时间的一心两用，要说罪魁祸首的话，是因为有一个无论如何都“感觉不对”的幕后作者从中作梗。"
    "——这可真是坏事做尽。"
    shuyu "……！"
    "一股相当没有道理的愧疚感从胸中升腾而起，最后那一丝想要叫醒她的念头也烟消云散了。"
    "……虽然挤了点，但也不是不能睡……"
    shuyu "……晚安。"

    #无意义停顿
    window hide
    $ quick_menu = False
    pause 3.0
    #无意义停顿

    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene movie_pass onlayer background with dissolve
    $ renpy.pause(6,hard  = True)
    scene black onlayer background
    pause 2.0
    $ quick_menu = True
    window show
    #转场

    play music "audio/music/晨风和阳光.ogg" fadein 1.0
    scene bg bedroom_light onlayer background with dissolve
    show sd 15_1 at sd onlayer role with dissolve
    luxi "啊，通过了。"
    "安静地抱着手机的少女，忽然出了声。"
    "不知道从什么时候开始，鹿溪她空下来就喜欢窝在我房间里。"
    "虽然我是不太习惯码字的时候有人看着，但因为她很安静，也不会没事盯着我的屏幕看，所以倒也接受了这样的状态。"
    shuyu "……嗯？"
    "沉迷敲击键盘的我，一时之间没有反应过来。"
    luxi "上次发过去的试音……通过了。"
    shuyu "啊……恭喜啊。"
    luxi "……"
    show sd 15_2 at sd onlayer role with dissolve
    "她定定地看着手中的屏幕，却没有我想象中的那么兴奋的样子。"
    luxi "……呼……"
    shuyu "那个……你不高兴吗？"
    luxi "高兴呀，我当然是高兴的……"
    "听到我的询问，少女这才挂上了笑容。"
    "——只不过看起来有些勉强的样子。"
    hide sd 15_2 at sd onlayer role with dissolve
    luxi "……虽然是很高兴……不过试音都这么吃力的情况下，实际的录制我真的能做好吗……"
    shuyu "唔……"
    "自己的立场变得有些奇怪，我艰难地挑选措辞。"
    shuyu "既然决定是你了，那应该是觉得你是可以驾驭这个角色的……吧？"
    luxi "……"
    luxi "你说的也是……"
    luxi "不过你在说这句话的时候，是以作者的身份，还是……？"
    show fj huangzhangyanjingtexie at sd onlayer role with dissolve
    "她凑到我面前，水汪汪的眼睛盯着我。"
    luxi "……作为我的姐姐？"
    shuyu "……不管是哪个身份我都是这么想的啊。"
    hide fj huangzhangyanjingtexie at sd onlayer role with dissolve
    "我扭过头避开她炽热的视线——我还是不习惯她这么赤裸裸地展示自己的情感。"
    "比起一开始见面的那段时间简直是判若两人……"
    luxi "……这个回答也太敷衍了。"
    shuyu "事实如此……如果一直不能确定下来人选的话，我也会天天被责编骚扰的啊……"
    luxi "原来是这个理由吗……"
    shuyu "……当然我也是真心觉得你配得好。"
    "看着她瞳孔中的光都黯淡下来，我忙不迭地补上了这一句。"
    show fj tuoxiexiangdui onlayer background with dissolve
    shuyu "……总之既然定下来了就好好努力吧，我相信你！"
    luxi "嗯……"
    luxi "……我回房间了。"
    play sound "audio/effect/慢走.ogg"
    "在若有所思地点了点头之后，她表情严肃地走出了我的房间。"
    show fj tuoxielikai onlayer background with dissolve
    "……看样子多半是去练习了吧……"
    "虽然认真是好事来着……希望她不要给自己太大的压力。"
    shuyu "……嗯？"
    play sound "audio/effect/提示音.ogg"
    show fj windowyoujian onlayer background with dissolve
    "将视线重新拉回到自己的电脑屏幕时，视野角落弹出了邮件的通知。"
    shuyu "……哎呀……"
    "迅速看完了邮件内容，我头开始隐隐作痛。"
    "——虽然早就猜到了这样的结果，但是实际上发生了还是让我有些措手不及。"
    shuyu "……已经决定要完结的故事强行往下写也只会越写越烂而已啊……"
    "因为热度很高，准备好的完结稿大纲被打了回来——我也知道这是因为没有办法的大人的理由。"
    "明知道有很大可能会把《双生》变成虎头蛇尾的烂作，也会让我“晚节不保”，但是做决定的人并不在乎这些。"
    shuyu "……好吧。"
    "而在这所有的环节中，我的意见的被重视程度恐怕连前三都排不上。"
    "我深深地叹了口气，把原定的大纲扔进了另一个文件夹里，开始在新的文档中思考那本不该存在的另一个故事。"

    #夕阳转场
    window hide
    $ quick_menu = False
    scene fj huanghun onlayer background with dissolve
    pause 3.0
    window show
    $ quick_menu = True
    #夕阳转场

    play music "audio/music/心之忆.ogg" fadein 1.0
    scene bg chufangdengguang onlayer background with dissolve
    "今天的晚饭，我们都异常地沉默。"
    "鹿溪大概还沉浸在对角色的研究中，而我则是单纯的疲惫。"
    "要把原本已经决定好的剧情推翻，去构筑另一个画蛇添足般的臃肿世界，这件事比我想象中的还要累人。"
    luxi "后天……你会去吗？"
    shuyu "诶？"
    "我直接把“后天是什么日子”写在了自己的这张脸上，这下反而是轮到她诧异了。"
    luxi "是广播剧的录制啊，难道没有请你去吗？"
    shuyu "呃……"
    "……我仔细回忆了一下，好像还真没有收到类似的通知。"
    show luxisd chijing at sd onlayer role with dissolve
    luxi "……不会吧，连原作者都没有通知吗？"
    "她睁大了眼睛，一脸“你是不是不受重视”的表情。"
    shuyu "……可、可能是还没通知到我吧。"
    hide luxisd chijing at sd onlayer role with dissolve
    "我努力不让她看出来我的内心有些狼狈。"
    luxi "……哦……"
    luxi "那你……会去的吧？"
    shuyu "会、会的吧，毕竟这也是我的作品第一次有声化，我还挺想看看录制现场的……"
    "说着说着我底气也足了起来。"
    "这种事情我完全没听说也挺过分的吧？"
    "大不了等会联系责编要个名额，总不能这点待遇都没有吧。"
    luxi "嗯、嗯……"
    luxi "那就好。"
    shuyu "啊，我应该帮不上什么忙啦。"
    luxi "唔……"
    "她微微摇了摇头。"
    show fj zhuobanshenlihui at sd onlayer role with dissolve
    luxi "……你在现场的话，我会安心很多的。"
    shuyu "……"
    "——这下真的不得不去了。"
    "自家的妹妹都说到这个份上了，身为姐姐的我不去就真的说不过去了。"
    "就算是死皮赖脸地，我也要硬去现场凑热闹。"
    hide fj zhuobanshenlihui at sd onlayer role with dissolve

    #黑屏转场
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $ quick_menu = True
    #黑屏转场

    play music "audio/music/踩高跷.ogg" fadein 1.0
    scene bg black onlayer background with dissolve
    shuyu "这种事居然没有邀请我吗？！"
    "——回到房间后，在确认了后天确实有录制之后，我很震惊地给责编通了电话。"
    show fj shoujitonghua onlayer background with dissolve
    zebian "……可是舍言老师您不是说过这种线下活动都不用通知您吗？"
    zebian "我也是照您的要求直接pass掉了这件事。"
    shuyu "啊……"
    "回想起自己似乎确实这么说过，我尴尬地不知道该说什么。"
    zebian "……所以您是对这个录制感兴趣吗？"
    zebian "您以前绝对会因为嫌麻烦推掉这件事……是有什么特殊的事情吗？"
    "电话那头透着浓浓的怀疑，我的脑中忽然警铃大作。"
    "……要是让别人知道鹿溪或者说“魔法少女小爱”是我的妹妹的话，恐怕氛围会变得有些奇怪吧？"
    "万一传出什么对她不利的舆论就不好了。"
    shuyu "没、没什么，我只是对这个稍微有点兴趣而已……"
    zebian "诶……"
    "她拖长了音调，似乎意见有所保留。"
    shuyu "总之，如果我想去的话，是可以去的吧？"
    zebian "那当然，作者本人想去肯定没什么问题。"
    zebian "……倒不如说现场会有相当欢迎您前去的人……"
    shuyu "嗯？谁？"
    zebian "……您去了就知道了。"
    shuyu "哦……"
    "虽然相处的时间不算太长，但我还是知道责编她并不是一个喜欢故弄玄虚的人。"
    "所以，她提到的这个人可能只是一个喜欢看《双生》的我的粉丝而已。"
    zebian "……说起来，那件事我争取过了。"
    "她声音闷闷地开口。"
    "尽管并没有指明是哪件事，但我依旧马上就领会到了她指的是什么。"
    shuyu "啊……没事的，我不怪你。"
    zebian "毕竟这是“上面的人”下的决定，跟你没什么关系。"
    zebian "……我也想了很多提案，不过……"
    shuyu "我明白的。"
    "反倒是我开始了安慰她。"
    shuyu "即便按照原来的计划开新书，也不一定能有这么好的数据吧。"
    zebian "……"
    shuyu "……所以，保守一点接着写这本书也没什么问题就是了。"
    zebian "……如果你真是这么想的话就好了。"
    shuyu "我的想法……不重要了。"
    "我微微苦笑，对她的说法不予置评。"
    shuyu "……这在业界也不是什么稀罕事，况且客观来说我也没有吃亏。"
    zebian "……"
    shuyu "……好啦，你就别放在心上了，我们后天见吧。"
    zebian "……好吧。"
    "电话那头的声音低落而又沮丧。"
    "我忽然感到心中流过一道暖流。"
    shuyu "……谢谢。"
    shuyu "你对这部作品的付出……不比我少，陈姐。"
    zebian "………………"
    "……"
    "沉默并没有持续太久。"
    "但是听起来那头的声音却有些颤抖。"
    zebian "虽然……我主要的劳动内容只是帮你删东西而已……"
    zebian "你能这么说……我很感动。"
    zebian "只不过……"
    "她深吸了一口气。"
    zebian "……你到底什么时候才能记住我不姓陈啊！"
    "——冷汗流了下来。"
    shuyu "……我、我开玩笑的，刘姐！"
    zebian "……我姓饼，麻烦你备注一下吧。"
    zebian "平时记不住也就算了，上次活动的时候你也堂而皇之地在人群里找张姓编辑……那怎么可能找得到啊……"
    "沉重的叹气声，似乎把那一头扶着额头叹息的样子都传到我的脑海中了。"
    shuyu "……对不起……不过这也不能怪我吧。"
    "我挣扎着试图狡辩。"
    shuyu "你也知道我们网络写手的责编经常换来换去的，写《双生》的过程中都换了三四次来着……"
    zebian "……好好好，但这可不是你不备注的理由。"
    shuyu "是，这是我的疏忽……"
    "看着她的态度有所缓和，我也不再嘴硬，各找了一个台阶下。"
    zebian "……你后天可别到了现场跟工作人员找什么陈姐刘姐马姐了，我作为你的责编很没面子的……"
    shuyu "那肯定不会了……"
    "我胸有成竹地说道。"

    #黑屏转场
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $ quick_menu = True
    #黑屏转场

    play music "audio/music/银河系-欢乐欢快.ogg" fadein 1.0
    scene bg luyinshi onlayer background with dissolve
    shuyu "请问彬姐在吗？"
    "到了录制现场之后，我对着几位工作人员询问道。"
    "几位小姐姐面面相觑，过了好几秒才听明白我的意思，将我领到了录音棚房。"
    "进门的瞬间，我的目光就被一个坐在调音台前，正在全神贯注与录音师交流的女子吸引了。"
    "她披着一头浅蓝色长发，身着一套优雅长裙，妆容端丽，身上还有着淡雅的花香。"
    "无论是常人所说的‘女性魅力’，还是作为专业程度都远胜于我，看来她一定就是……"
    show shuyu zhengchang at stand_left onlayer role with dissolve
    shuyu "您好，您就是彬责编对吧？我是舍言。"
    show binggan zhengchang at stand_right onlayer role with dissolve
    zebian "彬……？您好，我是饼责编。"
    "听到了身后几位员工小姐姐的偷笑声，这种时候，哪怕是我也立马反应过来了当前的状况。"
    shuyu "不好意思不好意思！我前几天电话听错了……不是故意的……"
    zebian "没事，前几天通电话的时候就知道你今天十有八九会叫错我了。"
    shuyu "这个真不好意思！我前几天真的听错了……哎呀！现在的手机通话质量太差了，真的是……"
    zebian "……先坐吧。"
    hide shuyu zhengchang at stand_left onlayer role with dissolve
    hide binggan zhengchang at stand_right onlayer role with dissolve
    show sd 16_1 at sd onlayer role with dissolve
    "饼责编用有些无奈的表情看了我一眼，我便跟着她的指引坐在了调音台前。"
    zebian "舍言老师，今天主要是请你来监修广播剧的录制，这位是配音导演刘老师。"
    "责编伸手去介绍了坐在她旁边的那位戴着黑色鸭舌帽的女录音师，对方微笑着朝我点了点头。"
    zebian "还记得我们磨合了好几次才过的声优吧，她就是声优“魔法少女小爱”，你应该有印象吧？"
    show sd 16_2 at sd onlayer role with dissolve
    "视线跟着责编的手转向了录音棚里的那个少女——她正有些得意地看着我。"
    "那表情仿佛在说：没想到你在外面是个社恐呢。"
    shuyu "那倒是有……"
    zebian "对了，她说她刚好是你的粉丝，想在录完之后请你签个名。"
    shuyu "诶？为什么这种时候要签名，明明在家都……"
    zebian "嗯？老师你认识她吗？"
    shuyu "不认识！"
    "下意识告诉我，最好还是不要暴露我和鹿溪的关系比较好，不然容易会引起什么误会。"
    zebian "反正待会结束了签一个嘛，也算是满足粉丝的心愿咯。"
    shuyu "那好吧……"
    zebian "嗯，那既然原作者已经到了，刘老师，我们开始吧。"
    show sd 16_3 at sd onlayer role with dissolve
    "接着，我们三人戴上了监听耳机，开始了现场录音。"
    "说实话，站在录音室里的鹿溪，和在家里的她简直判若两人。"
    "家里的她面对我有时会有些害羞，但在录音棚里的她却浑身散发出一种自信的气息。"
    "《双生》的主角是一对双胞胎姐妹，也就是说她要一人分饰两角，录音也要连续录制两次。"
    "第一次要在没人对戏的情况下录音，第二次要更换声线，听着自己前一个角色的录音来录制。"
    "比起其他有人能互相对戏的情况来说，难度大了不是一星半点。"
    "但她应对这种情况的熟练程度，已经远远超出了我的想象。"
    "虽然之前老是说自己害怕会配得很差什么的，但实际听起来基本挑不出什么瑕疵。"
    "听着她将文字里的各种复杂情感灌注进声音之后，我不禁入了神。"
    "是我笔下的主角从台本上活过来了吗？不对，是她与主角逐渐融合为同一个人——"
    hide sd 16_3 at sd onlayer role with dissolve

    #时间转场
    window hide
    $ quick_menu = False
    scene fj qingkong onlayer background with dissolve
    pause 2.0
    scene fj huanghun onlayer background with dissolve
    pause 2.0
    scene bg luyinshi onlayer background with dissolve
    pause 2.0
    window show
    $ quick_menu = True
    #时间转场

    play music "audio/music/Venus.ogg" fadein 1.0
    luxi "呼，结束了。"
    "等我终于回过神来时，录音已经结束。"
    "她朝我们鞠了一躬后从棚里走了出来，还不忘向我们道谢。"
    show luxi zhengchang at stand_right onlayer role with dissolve
    luxi "谢谢刘老师，谢谢饼责编，谢谢姐……"
    show shuyu zhengchang at stand_middle onlayer role with dissolve
    shuyu "咳咳，我是舍言老师。"
    luxi "嗯，谢谢舍言老师。"
    show binggan zhengchang at stand_left onlayer role with dissolve
    zebian "今天这么顺利啊，小爱，加起来也就花了不到八个小时，基本算是一遍过了。"
    show luxi gaoxing at stand_right onlayer role with dissolve
    luxi "没有，都是老师教得好。"
    "鹿溪的目光落在了我身上，我赶紧抬头望向天花板假装思考人生。"
    zebian "……老师？你说的是刘老师吧？"
    luxi "唔，对对对，都是刘老师教得好，每次都能最快给出精准又易懂的反馈。"
    zebian "主要还是你比较厉害啦，老师说的点你一下子就能领悟到了，舍言老师也说你配得很完美。"
    luxi "真的吗？舍言老师说我……"
    shuyu "呃——那个饼姐，人家刚配完音就不要让人家一直说话啦，先去楼下喝点什么吧！"
    zebian "对哦，声优还是要注意不能让嗓子太累了，还是先去楼下喝点饮料吧。"
    window hide
    $ quick_menu = False
    hide luxi gaoxing at stand_right onlayer role with dissolve
    hide binggan zhengchang at stand_left onlayer role with dissolve
    hide shuyu zhengchang at stand_middle onlayer role with dissolve

    #黑屏转场
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $ quick_menu = True
    #黑屏转场

    play music "audio/music/日常.ogg" fadein 1.0
    "之后我们就转移到了楼下的一家咖啡厅，开始了边喝边聊模式。"
    scene bg kafeidian onlayer background with dissolve
    "服务员走了过来，端上了我的一杯拿铁，责编的一杯意式浓缩，以及鹿溪的一杯蜂蜜水。"
    "我正打算加点糖，只见责编端起杯子稍微试了一下温度，接着就一口将整杯咖啡都闷了下去然后再续了一杯。"
    shuyu "为什么你能喝出一种喝啤酒的感觉……"
    zebian "意式浓缩这么苦的东西不一口气喝光怎么行，慢慢喝的话可是会苦死人的。"
    luxi "既然饼姐不喜欢苦，为什么还要点它呢？"
    zebian "点它可不是为了味道哦，这个以后你就会明白了。"
    luxi "这样啊……"
    show fj natieyishifengmishui onlayer background with dissolve
    zebian "舍言老师，其实今天叫你来还有另外一个好消息。"
    shuyu "好消息？"
    zebian "嗯，最近有个大平台找我们谈合作，对面点名要买《双生》的动画改编权。"
    zebian "今天趁着这次碰面，我也想找你谈一下这件事。"
    shuyu "动，动画改编？"
    "我有些不敢相信自己的耳朵，从没想过《双生》和“动画改编”这四个字有朝一日能扯上关联。"
    "我放下了刚端起的咖啡，瞪大着眼睛看着责编，鹿溪也和我一样有些惊讶。"
    luxi "也就是说，《双生》要动画化了？"
    zebian "对，只要舍言老师你点头就行了，对面好歹是个大平台，错过可就没机会了。"
    zebian "而且没有意外的话，动画版的主角声优也会请小爱来担任。"
    zebian "对于小爱你来说是个很好的机会吧，也算是正式踏入到声优圈子里了，说不定还会因此小火一把。"
    luxi "这个……"
    shuyu "我同意了，合同什么时候签？"
    luxi "好快！"
    zebian "我就知道你会答应，签合同的时候等我消息吧。"
    "原本我还打算考虑一下，但听到责编说动画女主也会让鹿溪来配音之后，我直接答应了下来。"
    "在我的心目中，鹿溪已经是两位女主角的绝佳人选了，《双生》唯有让她来配才能让我满意。"
    "而且这也是帮助她登上更大舞台的一个机会，我不能让这次机会溜走。"
    luxi "……"
    zebian "怎么了，小爱这边有什么问题吗？"
    luxi "没，没有，我只是还没有反应过来。"
    zebian "不用担心，你就当平时的工作一样对待就行了。"
    shuyu "我们也会在背后支持你的！"
    luxi "那好吧。"
    "责编和我交换了一下眼色，我们俩都看出来鹿溪现在有点紧张了。"
    "虽然表面上还在硬撑，但那越来越小的声音已经出卖了她。"
    play music "audio/music/踩高跷.ogg" fadein 1.0
    zebian "不说这个了，我们来换个话题吧。"
    zebian "小爱你知道吗，舍言老师记性很差的，我当她责编都快半年了都还没记住我叫什么。"
    zebian "所以签名什么的最好现在就要，不然待会她又忘记了。"
    shuyu "哪有半年，顶多就……就五个月嘛……"
    luxi "哦对了，刚才说的签名。舍言老师可以给我签个名吗？"
    show fj shufeng onlayer background with dissolve
    "鹿溪从包里掏出一本《双生》第一卷递给了我，接过书时，我发现书的侧面有由胶布和卡纸做的各色标签。"
    "我记得鹿溪之前没看过我的书来着，莫非她……最近一直在看吗？"
    show fj shufei onlayer background with dissolve
    "我怀着忐忑的心情在扉页签下了自己的名字，交还了这本沉甸甸的《双生》。"
    zebian "小爱我再给你透露点有意思的，你知道在这类题材里，《双生》一直都是擦边之王吧？"
    zebian "实际上她每次给我们的初稿啊……那根本不能说是擦边，全都是直球描写！"
    zebian "所以说为什么舍言老师责编换得快，那都是工伤啊，工伤！"
    luxi "工伤……扑哧！"
    "刚才还显得有些紧张的鹿溪，一听到这里就突然忍不住被逗出了笑声。"
    "责编用一种得意的眼神瞟了我一眼，仿佛在说“看我厉害吧，小爱她立马不紧张了”。"
    "我则用眼神回敬她：“好是好，可是你这样爆料，我很没面子的好不好”。"
    shuyu "彬姐这个你可不要胡说啊，我只是怕读者看不懂那些拐弯抹角，所以才写清楚一点的。"
    zebian "你看，又叫错了，我就说她记性不好吧。"
    shuyu "啊？又搞错了吗？真不好意思……"
    scene bg kafeidian onlayer background with dissolve
    show luxi gaoxing at stand_right onlayer role with dissolve
    "我尴尬地挠了挠头，顺带瞥了一眼鹿溪，她正眼睛眯成一条缝，捂着嘴笑着。"
    luxi "原来舍言老师在外面是这样的呢。"
    show binggan zhengchang at stand_left onlayer role with dissolve
    zebian "呃，在外面……？"
    luxi "啊，不对不对！我是说舍言老师原来是个这么有意思的人。"
    "总感觉她们再说下去，我的糗事都要被一件一件抖搂出来了，是时候该出手了。"
    shuyu "那个饼姐，我看小爱她应该也挺忙的，要不就……"
    zebian "哦对了，我听小爱说最近还接了别的单子，平时应该挺忙的吧，要不今天就聊到这里了？"
    luxi "没事没事，我还想听听更多舍言老师的事呢。"
    zebian "那就好，不过我和舍言老师主要都是线上交流，所以可以说得也不是特别多。"
    shuyu "你已经把我的事说得快一干二净了……"
    hide luxi gaoxing at stand_right onlayer role with dissolve
    hide binggan zhengchang at stand_left onlayer role with dissolve
    show fj xingkong onlayer background with dissolve
    "下面我们又聊了近一个小时，但我也展开了反击，开始吐槽起饼姐的各种奇怪审稿意见。"
    "虽然和饼姐是第一次见面，但在网络上近半年的交流让我们互相吐槽起来是一点都不留情面。"
    "或许这就是责编和作者之间的恩怨情仇吧。"

    #无意义停顿
    window hide
    $quick_menu = False
    pause 3.0
    #无意义停顿

    #黑屏转场
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $ quick_menu = True
    #黑屏转场

    play music "audio/music/心之忆.ogg" fadein 1.0
    scene bg ketingyewan onlayer background with dissolve
    "深夜回到家之后，她正聚精会神地盯着手里的平板电脑。"
    "见我回来了，她摘下耳机一脸不解地看着我。"
    show sd 17 at sd onlayer role with dissolve
    luxi "你们之后怎么了，为什么这么晚回来？"
    shuyu "啊……责编她说什么也要请我吃饭，真是的，差点就跟着她走了。"
    hide sd 17 at sd onlayer role with dissolve
    "没错，出于保险，我和鹿溪回家的时间是错开的。得益于此，饼姐没有发现我们之间的关系。"
    luxi "哦……我看姐姐你和责编关系还挺不错的嘛。"
    "稍稍撅起的嘴角，还有那实在听不出什么好意味的语气，总感觉有一股微微的酸性气息。"
    shuyu "可我转头一想，家里的小醋猫还没吃饭呢，我怎么能抛下她不管呢？所以我就拒绝了她。"
    show sd 18 at sd onlayer role with dissolve
    luxi "谁，谁是小醋猫……我们家里哪里有养猫。"
    shuyu "你说呢？"
    "我一边伸手摸着鹿溪的头，一边坐了下来，然后看见了她手上的平板上，似乎是……台本？"
    shuyu "嗯？广播剧不是已经录完了吗，怎么还在看台本？"
    luxi "这不是广播剧的台本啦，这是我接的其他配音。他们的要求还挺高来着，我在研究呢。"
    luxi "对了，你要不要来……帮我指导一下演技？"
    shuyu "什么配音啊，我看看。"
    hide sd 18 at sd onlayer role with dissolve
    "我伸过头去，发现鹿溪的台本上似乎是一段情侣之间的告白对话。"
    show shuyu zhengchang at stand_left onlayer role with dissolve
    shuyu "一男一女诶……所以你是要我帮忙指导一下女主角的表演吧？"
    "根据台本，男主角给女主角来了一个壁咚，轻轻凑到了女主角的耳边，温柔地向对方告白。"
    "女主角全程只要表达羞涩的感情就行了，好像不是很难啊，为什么要找我指导呢？"
    show luxi zhengchang at stand_right onlayer role with dissolve
    luxi "没啊，我演男主角。"
    shuyu "噗——！你，你说什么，男主角？！"
    "出现了意料之外的情况，幸亏这时我没有在喝水，不然我可能会忍不住全都喷出去。"
    "是女主角已经有人选了吗，迫不得已才硬着头皮接下了这个角色？我一时还真想不明白。"
    luxi "其实也不能叫男主角啦……这个角色其实是个女生，只不过现在大家都不知道而已。"
    shuyu "不知道她是女生，这又是什么设定啊……"
    luxi "总之，这种指导……你应该可以做到的吧？"
    shuyu "我也不太清楚诶……要不试一下？"
    hide shuyu zhengchang at stand_left onlayer role with dissolve
    hide luxi zhengchang at stand_right onlayer role with dissolve
    show CG03_01 onlayer background with dissolve
    "我们盘腿坐在沙发上，面对面地盯着对方。"
    "该说是立马入戏了吗，她的眼神未免太过炙热了些。"
    "从来没见过她这样的眼神，好像我从此刻开始就成为了她的猎物一样。"
    "我顿时下意识地移开了眼神，怎料她突然轻捻住我的下巴，将我的脸转了回去。"
    play music "audio/music/欢桃.ogg" fadein 1.0
    show CG03_02 onlayer background with dissolve
    luxi "小舒，你刚才看我的眼神有些躲闪，为什么？"
    shuyu "没，没有啊？"
    show CG03_03 onlayer background with dissolve
    "娇小的躯体压了过来，我却丝毫没有抵抗地向后退缩着。那阵声音……完全不像之前的她了。"
    luxi "下午的时候也是，为什么刻意地躲着我？"
    shuyu "下午？那是我们说好了要分头行……"
    luxi "难道是我上次没有把心意说清楚吗？好，那我就再说一遍。"
    show CG04_01 onlayer background with dissolve
    "鹿溪轻轻一推，我便不知所措地躺倒在了沙发上。"
    "随后，她几乎是骑在了我的身上，伸手帅气地撑在了我头旁边的沙发上。"
    luxi "小舒。"
    "满脸通红的我，发出的声音也如同呜咽一般颤抖不已。"
    shuyu "怎，怎么了？"
    luxi "从现在开始，我们在一起吧。"
    shuyu "……！"
    shuyu "好，好的……"
    scene bg black onlayer background with dissolve
    "我不免紧张地闭上了眼睛，结果等了好几秒也没有接着发生什么。"
    "睁开了眼，鹿溪便露出了一阵饶有趣味的笑容，从我的身上下来了。"
    show CG04_02 onlayer background with dissolve
    luxi "这一段演得怎么样？语气还都到位吧？"
    shuyu "我，我也不知道啦……"
    "胸膛闷热得不成样子，依然躺在沙发上的我松了松领口，开始大口呼吸。"
    "说真的，刚才的台词还有姿势实在太糟糕了，一时间完全没有注意到她的语气什么的。"
    "但既然杀伤力这么大，应该还算不错吧……？"
    show fj xingkong onlayer background with dissolve
    luxi "我觉得语气好像有点不够强硬呢，要不我们再来一遍吧？"
    shuyu "什么？还要再来一遍，而且更强硬？！"
    "又胡闹了一阵之后，我决定以做饭为由逃离这场危险的戏码，鹿溪则回到房间里继续练习。"
    "被鹿溪按倒那么多次什么的，感觉会沦陷的啊……"

    #无意义停顿
    window hide
    $ quick_menu = False
    pause 3.0
    #无意义停顿

    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene movie_pass onlayer background with dissolve
    $ renpy.pause(6,hard  = True)
    scene black onlayer background
    pause 2.0
    $ quick_menu = True
    window show
    #转场

    play music "audio/music/Venus.ogg" fadein 1.0
    "在厨房忙活了一个小时，总算是鼓捣出来了今天的晚饭，于是我便去敲了敲她的房间门。"
    play sound "audio/effect/敲门的声音.ogg"
    show fj fangjian2men onlayer background with dissolve
    shuyu "来吃饭吧？"
    "里面先是传出了一阵慌乱的声音，接着她便隔着房门回应道。"
    luxi "放，放门口就行了，我自己会吃的！"
    shuyu "嗯？"
    "平时只要一喊她就出来吃饭了，今天这是怎么了？"
    "难道是察觉到了之前对我做的事实在有些过分，不好意思出来面对我吗？"
    "这也是没办法的事，毕竟这是为了帮助她提升演技嘛，我非但不会生气，反而还会兴奋呢。"
    "这就是我的“《双生》女主角养成计划”！"
    shuyu "那你记得吃哦，我做了你喜欢的肉酱意面，放冷了可就不好吃了。"
    scene bg bedroom_light onlayer background with dissolve
    "吃完了晚饭之后，我一个人在房间里赶稿广播剧第二期的台本。"
    play sound "audio/effect/在电脑键盘上打字.ogg"
    "说实话，《双生》的连载已经进入了非常困难的境地，我的灵感开始枯竭，情节也越来越重复。"
    "但没有办法，我只能按照一直以来的方式去写，尽量维持住故事的稳定。"
    "指尖在键盘上飞舞，啪嗒啪嗒地敲击着键盘，一不留神就过去了两个小时。"
    "望着完工了的第二期广播剧台本初稿，我满意地点了点头，将它发给了责编。"
    stop sound
    "伸个懒腰，活动活动下身体，接下来就去上个厕所吧。"
    show fj menxiayimian onlayer background with dissolve
    "路过鹿溪的房间时，我发现那碗肉酱意面居然还原封不动地在鹿溪的房门前放着。"
    "怎么回事，她晚上没有吃饭吗？"
    "我正要去敲她的门，却好像听到里面传出了一些奇奇怪怪的声音。"
    luxi "没事的，我姐还不知道我们的关系，她甚至都不知道你的存在。"
    shuyu "……？"
    "鹿溪和什么人在对话吗，而且是跟一个我没见过的人？"
    luxi "今晚你就睡我房间吧，嗯，睡在我的床上。"
    luxi "害什么羞啊，我的床很大，睡两个人没事的。"
    shuyu "……？！"
    "等一下，她趁我码字的时候，偷偷邀请了一个人和她一起睡觉？"
    show sd 19_1 at sd onlayer role with dissolve
    "感觉情况越来越不对劲了，我决定把耳朵贴在门上再听一听。"
    luxi "不要，不要离开我——今晚你不能走！"
    luxi "总有办法的，我们不能分开！"
    "对方好像不想留在这里，但鹿溪却执意要留下对方。"
    luxi "嗯……我们睡在一起，然后，再摸一摸我这里吧……"
    shuyu "……！"
    "等一下，这是什么情节展开！无论怎么听都感觉不太对劲啊！"
    "正当我准备强行闯进房间的时候，房间门突然咔嚓一声打开了。"
    play sound "audio/effect/开门声.ogg"
    show sd 19_2 at sd onlayer role with dissolve
    play music "audio/music/瓢泼大雨.ogg" fadein 1.0
    luxi "嗯？姐，姐姐……？你怎么站在我房间门口？"
    shuyu "啊？！鹿溪，我……我……！"
    hide sd 19_2 at sd onlayer role with dissolve
    "完全没能反应过来，我顿时有些乱了阵脚。"
    show fj menkuanglianhong2 onlayer background with dissolve
    shuyu "你……你，你怎么出来了？"
    luxi "我出来洗澡啊，不过为什么你会站在我房间门口？难道说你……在偷听我？"
    shuyu "呃，我，我只是有些好奇，就是说为什么你一直在房间里不出来……"
    scene bg fangjiandengguang onlayer background with dissolve
    "我探头往房间里面看，却发现里面没有看见人的身影。"
    "好家伙……你绝对是藏起来了对吧？"
    luxi "可是……就算你是姐姐也不能偷听吧？"
    "只顾着看房间里情况的我，没能听出鹿溪语气中的不高兴。"
    luxi "我在问你问题呢，你在看什么啊？"
    shuyu "那家伙是不是藏在衣柜里了？还是藏在窗户外面？"
    luxi "什么衣柜窗外的……"
    shuyu "就是那个你要一起睡觉的人啊！那家伙在哪里？"
    luxi "一起睡觉？等一下，姐姐你不会是……好吧。"
    show fj xingkong onlayer background with dissolve
    "鹿溪露出了一脸无奈的表情，随后就向我解释了刚才的情况。"
    "原来她刚才是在练习配音，只不过配的桥段刚好有些特殊罢了。"
    "一号女主准备要和父母搬离这个城市，于是她当晚跑去二号女主家里向她告别。"
    "不知情的二号女主将她留下过夜，一号女主中途将实情和盘托出。于是两人就开始讨论解决办法，接着抱在一起痛哭。"
    "最后一号女主决定向父母摊牌，想办法说服父母让自己留下，总之就是这么一段情节。"

    #黑屏转场
    window hide
    $quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $quick_menu = True
    #黑屏转场

    play music "audio/music/踩高跷.ogg" fadein 1.0
    scene bg fangjianyewan onlayer background with dissolve
    show sd 14_1 at sd onlayer role with dissolve
    luxi "所以说，睡在一起不是那个意思，至于摸一摸，那当然是摸头了。"
    "此刻我们俩都躺在她的床上，只不过她的样子像个老师，我神色窘迫得像个做错事的学生。"
    shuyu "对，对不起啦，我一不小心就……"
    luxi "一不小心就想歪了是吗，我看你是因为写的东西不健康，所以一听到什么就会往那方面想吧？"
    shuyu "谁，谁说的，我的思想绝对健康得很。"
    luxi "哼，还在装正人君子，《双生》不堪入目的剧情难道还少吗，要不要我找一段念出来啊……"
    shuyu "哎呀别说了别说了，是做姐姐的我不对，我不该偷听你的。"
    shuyu "但你练习配音为什么要神神秘秘地躲在房间里啊，像之前一样找我不就行了吗？"
    "难道是因为我实在给不出什么好意见，鹿溪开始嫌弃我了？千万别啊……"
    show sd 14_3 at sd onlayer role with dissolve
    "没想到鹿溪听了我的提问后，居然一时间有些扭扭捏捏。"
    luxi "我？我，我就是……不好意思嘛。"
    luxi "要在姐姐面前配哭戏什么的……我也没有准备过啊……"
    shuyu "没有准备……"
    "等一下，她是不是……害羞了？"
    "目光不敢与我接触，脸颊两侧透出些许红晕，抱着双手躺在我身边，无论怎么看都是害羞了。"
    "的确，她从来没有在我面前配过哭戏，在家人面前表演哭什么的也难免会有些放不开。"
    hide sd 14_3 at sd onlayer role with dissolve
    shuyu "咳咳，我明白了，是我的问题，之后你在房间里配音的话，我不会再来偷听了。"
    luxi "我也不是这个意思啦，而且我也一直没有找到感觉，要不……还是姐姐你来帮我一下？"
    shuyu "啊，帮你一下？这么说你不生气了？"
    luxi "一开始是有点生气……但你说的也有道理，我也不该一直窝在房间里的，害你担心了。"
    shuyu "没事，误会解开了就好。"
    luxi "嗯，今晚你就继续来指导我吧，不过我演哭戏的时候，你不准取笑我。"
    shuyu "怎么会呢，我可是你姐姐啊。"
    shuyu "不过指导开始之前，你是不是忘了什么？"
    luxi "什么？"
    "鹿溪歪了歪头，然而刚问出来的瞬间，她的肚子开始咕咕咕地叫了起来。"
    luxi "啊！"
    shuyu "就是这个，我再去给你做一份吧，先把饭吃了才有精力练习啊。"
    luxi "那就拜托你了……"

    #黑屏转场
    window hide
    $quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $quick_menu = True
    #黑屏转场

    play music "audio/music/晨风和阳光.ogg" fadein 1.0
    show fj fangjian2tianhuaban onlayer background with dissolve
    shuyu "唔……"
    "从一个熟悉而又陌生的房间里醒来。"
    "地板反射着早晨的阳光，显得格外刺眼，窗纱也被风吹得一起一落。"
    "这好像不是我的房间，但又感觉非常熟悉……"
    shuyu "嗯？"
    "这不是鹿溪的房间吗？！"
    scene bg fangjianbaitian onlayer background with dissolve
    show sd 20_1 at sd onlayer role with dissolve
    "我赶紧扭头一看，鹿溪居然就在一旁安静地睡着觉，手和脚都还抱着我，仿佛我是一个抱枕一样。"
    "我想起来了，昨晚和她练习两个角色同睡一张床的戏码，结果练着练着就真的在床上睡着了。"
    "和自己的妹妹睡一起了这种事，这要是传出去了可不得了……"
    shuyu "……"
    "但反省了不到一秒，我的目光又沉沦在了她的睡脸之中。"
    "莹洁而光滑的肌肤，在反射光的照射下显得红润通透，完美的五官保留着绝妙的稚嫩感。"
    "不知为何，那一刻我有了想亲她一口的冲动。"
    "不……不能这样，再看下去我会受不了的，还是趁她没发现赶紧走掉吧。"
    show sd 20_2 at sd onlayer role with dissolve
    luxi "嗯……别走……绒绒熊……"
    "鹿溪发出了呓语般的哼叫声，将我抱得更紧了，然而依然没有要醒过来的意思。"
    "怎么回事，她是把我当做什么公仔熊玩偶了吧？跟个小孩子一样，反而更加可爱了……"
    "本来还想挣扎两下，但被鹿溪这样抱着还是第一次，于是我决定——躺平享受。"
    "有这么一个妹妹实在是太好了！"
    hide sd 20_2 at sd onlayer role with dissolve
    shuyu "嗯？"
    show fj laidian onlayer background with dissolve
    play sound "audio/effect/手机震动.ogg"
    "正当我躺平没两分钟时，手机突然不凑巧响了起来，鹿溪也被这响声惊扰得开始醒了过来。"
    "我掏出手机一看，上面的备注写着「责编」两字。"
    "责编她居然在这种时候打电话过来扰人清梦，我们家鹿溪还没睡够呢！"
    stop sound
    show fj shoujitonghua onlayer background with dissolve
    shuyu "喂，怎么了？"
    zebian "没有打扰吧？是这样的，我们传达了你的意见之后，平台那边的反应比较满意。"
    zebian "他们好像想尽快完成签约，然后立马开始动画化流程。"
    luxi "姐姐，是谁在打电话啊……？"
    "鹿溪一边用手擦着眼睛一边慵懒地问道。"
    zebian "咦，我怎么好像听到了小爱的声音？"
    shuyu "没有没有没有，那是……那是我妹妹！"
    zebian "妹妹？第一次听你说有个妹妹，你妹妹知道你写这种不健康的姐妹百合小说吗？"
    "我瞥了仍然睡眼惺忪的鹿溪一眼。"
    shuyu "之前不知道的，现在知道了……"
    zebian "那你妹妹多大了？"
    shuyu "呃，六岁？"
    "为了不让她怀疑，我决定将这个虚构妹妹的年纪报小一点。"
    zebian "六岁？！等一下，《双生》里的情节不会都是真的吧？你居然对一个六岁女孩出手……"
    shuyu "不，不要乱说啊，我思想再怎么不纯洁也不会做这种事吧？"
    zebian "这谁知道呢，一个有妹妹的女作者写的姐妹百合小说，很难让人不怀疑有从现实里取材。"
    shuyu "反正我不是那种人啦……"
    zebian "哼。不过，动画化这块应该是没有什么阻力了，估计这两天就能签约。"
    zebian "接下来就是平台那边的事了，可能会开一些会，但我们只要稍微配合着露个脸就好。"
    shuyu "这两天吗……是不是有点太快了？"
    shuyu "说实在的，我们昨天才开始讨论这件事，怎么这两天就要签约了？"
    zebian "这个我也不清楚，平台的事我们不太好过问。不过快一点不是挺好的吗？说明人家重视。"
    shuyu "也有可能是完全不重视，准备把《双生》当做流水线量产式动画来做……"
    zebian "怎么可能……《双生》在这个题材里好歹也是头部作品，虽然这个题材有点小众就是啦……"
    zebian "总之你就别担心那么多了，动画化之后绝对会有很多的流量曝光，你就等着赚大钱吧。"
    play sound "audio/effect/电话 挂.ogg"
    "饼姐充满自信地说完之后，便挂了电话。"
    scene bg fangjianbaitian onlayer background with dissolve
    show sd 14_1 at sd onlayer role with dissolve
    luxi "是饼姐的电话吧，她说什么了？"
    shuyu "她说这几天就要签约，怕是下周连动画公司都找好了，再过一两个月动画都要开播了。"
    luxi "这，这么快的吗？那我岂不是要加紧练习？"
    shuyu "诶，还要练习的吗？明明我听你录广播剧的时候就已经配得挺好的了。"
    luxi "当然要了，就是因为和姐姐你在家里实际演练过之后，我才能一遍过的。"
    shuyu "好像也有道理啊……那好吧，这几天反正也没有赶稿的需求，我们接着一起展开练习吧。"
    hide sd 14_1 at sd onlayer role with dissolve
    "说干就干，接下来的这两周里，我们决定重新研究《双生》的前几卷小说。"

    #无意义停顿
    window hide
    $ quick_menu = False
    pause 3.0
    #无意义停顿


    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene movie_pass onlayer background with dissolve
    $ renpy.pause(6,hard  = True)
    scene black onlayer background
    pause 2.0
    $ quick_menu = True
    window show
    #转场

    play music "audio/music/Venus.ogg" fadein 1.0
    scene bg ketingbaitian onlayer background with dissolve
    luxi "谕，为什么刚才你不帮我说话？我们不是姐妹吗？"
    shuyu "这次不行，溪，你伤害的人不仅仅是他们，还有我这个姐姐。"
    "念完了这句词之后，我放下了手中的小说。"
    show shuyu zhengchang at stand_left onlayer role with dissolve
    shuyu "配得很好，这也是两人第一次遇到这种事，所以姐姐会显得非常伤心，妹妹呢就要有一种难以置信的语气。"
    shuyu "虽然是双胞胎，但她们的性格并不是完全一样的，会有属于自己的个性。"
    "虽然实际配音的时候两姐妹都是由她来配音，但我觉得还是一次只练习一个角色就好。"
    "因此我也要暂时扮演姐姐或妹妹，和她一起对戏。"
    show luxi zhengchang at stand_right onlayer role with dissolve
    luxi "呼……正篇里的情感比广播剧里的要复杂好多啊，看书的时候还不觉得，现在才发现好难啊。"
    shuyu "话说……你是从什么时候开始读我的小说的？"
    "我记得一开始鹿溪是没看过《双生》的，但上次和饼姐一起聊天时，她却掏出了一本带着许多小书签的《双生》。"
    "最近也没怎么看她看过小说，是窝在房间里偷偷看的吗？"
    show luxi kaixin at stand_right onlayer role with dissolve
    luxi "是在最近吧，自从我知道姐姐就是《双生》的作者之后，我就在追了。"
    shuyu "那……你觉得姐姐写得怎么样？"
    "对于《双生》，我听过太多赞美或批评，然而现在我只想知道她的评价。"
    "如果是好评的话，我或许能松一口气吧。但如果是差评的话，我可能会承受不住打击。"
    "虽然说不清为什么，但我现在真的很在意她的看法，倒不如说只在意她的看法。"
    luxi "起初呢我觉得是个强调擦边球的百合故事，但越读下去就越觉得有意思。"
    luxi "既有甜蜜温馨的日常，也会有成长路上的挫折和烦恼，对了，中途加入的三角恋设定也不错。"
    shuyu "那你觉得这算好还是算坏呢？"
    show luxi zhengchang at stand_right onlayer role with dissolve
    luxi "我还没有看完，不太好评价，但能得到这么多读者喜欢，我觉得那肯定是好的。"
    show shuyu kaixin at stand_left onlayer role with dissolve
    shuyu "……好耶！"
    "终于，终于得到她的好评了！就连鹿溪都给我好评了，说明我写得真的还可以！"
    "那些批评我的人……果然不听他们的话是对的！"
    luxi "不过，也有一些明显的瑕疵。"
    show shuyu nanguo at stand_left onlayer role with dissolve
    shuyu "诶？"
    luxi "之前的剧情里面有很多有意思的互动，但现在这些互动都变成简单粗暴的……身体动作了。"
    luxi "现在两姐妹之间只剩下发糖，缺了一些情感联系上的证明，我觉得那样还不够。"
    shuyu "啊？我，我不行了……"
    hide luxi zhengchang at stand_right onlayer role with dissolve
    hide shuyu nanguo at stand_left onlayer role with dissolve
    show sd 21 at sd onlayer role with dissolve
    "仿佛从天堂坠入地狱一般，我瘫倒在了沙发上，脑袋一片空白。"
    luxi "你，你没事吧，姐姐？"
    shuyu "我写得真的有这么差吗……"
    hide sd 21 at sd onlayer role with dissolve
    "本来外面那些差评我都可以当做没看见，可是就连鹿溪也这么说，我……"
    "感觉人生失去了意义，我蜷缩成一团，脸深深埋在沙发靠枕里。"
    luxi "也，也没有那么夸张啦！只要找对方法，我觉得是可以写得比原来更好的！"
    shuyu "比如呢……"
    luxi "比如适当减少一下擦边球的量，适当更换一下相处方式？"
    shuyu "怎么换啊……我一开始写《双生》只是为了满足对妹妹的幻想。"
    shuyu "和妹妹互动什么的只不过是前菜，像现在这样互相扑倒才是我想要的啊……"
    luxi "……姐姐你真的是这么想的吗，整天只想要和妹妹这样那样？"
    show fj zhuobanshenlihui at sd onlayer role with dissolve
    "鹿溪抬起了眉毛，嘴角微微翘起。"
    "糟了，好像说了什么不该说的，我立马松开了靠枕。"
    shuyu "呃！我的意思是说——你不一样，你和我主要是……"
    luxi "我哪不一样了？"
    shuyu "你看，我们是现实里的姐妹啊，和小说里的肯定是不一样的。"
    shuyu "现在的读者都喜欢直来直往，说不定在小说里直白一点才是大家喜欢的呢？"
    luxi "是吗，我看现在读者都说《双生》后面的情节太重复了，没有什么新鲜感。"
    luxi "或许一开始大家会喜欢看这种剧情，但是写多了大家就都会看腻了吧。"
    hide fj zhuobanshenlihui at sd onlayer role with dissolve
    shuyu "说得……也有道理呢……"
    show luxi gaoxing at stand_right onlayer role with dissolve
    luxi "整天只知道摸来摸去的可不行，她们需要更加不一样的互动！"
    show shuyu zhengchang at stand_left onlayer role with dissolve
    shuyu "不一样的互动……可我想象不出来啊……"
    luxi "咳咳，我的意思是说，既然我现在是你的妹妹了，不如……不如就拿我做参考吧？"
    shuyu "你说什么……？"
    hide luxi gaoxing at stand_right onlayer role with dissolve
    hide shuyu zhengchang at stand_left onlayer role with dissolve
    show luxisd lianhong at sd onlayer role with dissolve
    "我不由得一脸惊讶地看着鹿溪，鹿溪转过了头去，脸颊有些泛红。"
    luxi "以前姐姐你没有妹妹所以只能那么写，现在我不是和你一起了嘛……"
    luxi "所以……不如写点我们的事嘛……"
    shuyu "我们的事……"
    hide luxisd lianhong at sd onlayer role with dissolve
    "对哦，从一开始的相顾无言，到现在的无话不谈，我和鹿溪之间经历了太多太多。"
    "如果将这些经历化作文字写进《双生》中，是不是就能给这个故事注入新的活力呢？"
    shuyu "有道理啊，我好像知道该怎么写了。"
    "如同久旱逢甘霖一般，脑子里忽然涌现出了很多新的想法，仿佛就在那一瞬间，我开窍了。"
    "这都是鹿溪的功劳——"
    show sd 22 at sd onlayer role with dissolve
    shuyu "谢谢你，妹妹！"
    "我紧紧地抱住了鹿溪，就连她也吓了一跳。"
    luxi "诶？姐姐你怎么突然……"
    shuyu "我知道怎么写了！我现在就去码字，你要不要来我旁边给些意见？"
    luxi "可以是可以，不过我一会还要去试音……"
    shuyu "试音……你又接了新的工作吗？"
    luxi "没有，饼姐和我说动画版要重新试音，说是最好今晚把文件交过去。"
    shuyu "诶，为什么要重新试音啊，不是说沿用广播剧的主角吗？"
    hide sd 22 at sd onlayer role with dissolve
    "责编好像没和我提过这件事，但应该不会有什么问题吧？"
    show luxi zhengchang at stand_right onlayer role with dissolve
    luxi "我也不太清楚，但有了姐姐教我的东西之后，我感觉这次试音我会配得比之前更好。"
    show shuyu zhengchang at stand_left onlayer role with dissolve
    shuyu "嗯！说得也是呢，这次试音就当是最近这段时间的成果检验吧。"
    shuyu "现在的你已经对原作角色了解得更加透彻，绝对能做得比上次更好。"
    show luxi kaixin at stand_right onlayer role with dissolve
    luxi "嗯，这都是姐姐你的功劳。"
    shuyu "不不不，我怎么说是一回事，重点还是看你自己的领悟能力。"
    shuyu "那你赶紧去做试音吧，我就在这里开始码字了。"
    play sound "audio/effect/慢走.ogg"
    show luxi kaixin at right_to_right onlayer role with dissolve
    "鹿溪点点头，从沙发上起身走回了自己的房间。"
    show shuyu zhengchang at left_to_left onlayer role with dissolve
    hide luxi kaixin at right_to_right onlayer role with dissolve
    hide shuyu zhengchang at left_to_left onlayer role with dissolve

    #无意义停顿
    window hide
    $ quick_menu = False
    pause 3.0
    #无意义停顿

    #黑屏转场
    window hide
    $ quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $ quick_menu = True
    #黑屏转场

    scene fj windowworld onlayer background with dissolve
    play music "audio/music/日常.ogg" fadein 1.0
    "为了不让打字的声音传到她的房间里，我决定把笔记本抱回房间里开始码字。"
    play sound "audio/effect/电话等待.ogg"
    "霹雳吧啦地敲完了《双生》新的一章后，我赶紧把它发给了责编，接着给她打了一个电话。"
    stop sound
    shuyu "饼姐你在线吧，快看看我新发给你的那一章！这次没有那么多动作戏了！"
    zebian "是吗，我看看，话说你是怎么把一件理所应当的事说得这么千难万险的？"
    shuyu "你不明白，现在我已经明白该怎么写姐妹了！"
    zebian "哦？这样吗，那你前两年写的是什么？"
    shuyu "这……不要在意这种事啦，总之最近我会尽量减少肉戏，回归到早期那种风格的！"
    zebian "早这么做不就好了……也省得我这边总给你打回，唉，我们这边忙死了。"
    shuyu "哦对了，饼姐，听说现在动画版要重新开始试音？"
    zebian "……你是从哪里知道的，我这边还没通知你吧？"
    shuyu "呃……就是有一些传闻……"
    zebian "唉，算了，反正我也正要打算和你讲的——你的消息没错，现在要重新试音。"
    shuyu "可你上次不是说女主会是鹿……呃，小爱吗？她可是广播剧的女主诶！"
    zebian "我们也是这么说的，但平台还是想要重新试音，可能是打算亲自确认小爱的能力？"
    shuyu "我觉得小爱挺OK的啊，倒不如说除了小爱之外，我是真想不出来还有谁可以了。"
    zebian "谁不是呢，不过情况可能不止这么简单，我看最近网上有一些风声。"
    shuyu "风声？"
    voice start_28caaa08
    zebian "嗯，动画化的消息曝光之后，网上对女主声优的讨论一直没停过，但最近开始有些大V下场了。"
    shuyu "什么意思？"
    zebian "众所周知，大V就是收钱办事，当他们都集中开始讨论同一个话题时，多半就是有公司在开始造势了。"
    shuyu "造势……这不是好事吗，估计是平台开始搞宣传了吧？现在的平台，鸡毛蒜皮的小事都能炒作成重大新闻，不用管它。"
    "说实在的，我完全没有担心过鹿溪的能力。"
    "重新试音？那就让它试好了，就连原作者都认可而且亲自指导的声优，我就不信还能出岔子。"
    zebian "希望如此吧。总之大概明天试音文件就会到，除了主角之外，你还要把配角的声优都选出来，到时候我转发给平台。"
    shuyu "好。"
    play sound "audio/effect/电话 挂.ogg"
    "嘀——我挂掉了电话。"

    window hide
    nvl clear
    $ quick_menu = True
    kongbai_s "最近动画化相关的杂事越来越多了，我也开始忙碌了起来，时间越来越少。"
    kongbai_s "平时和鹿溪的交流也只剩下了角色的练习，总觉得缺了点什么。"
    kongbai_s "对了，等动画的前期工作结束之后，我带鹿溪去旅游一趟怎么样？就当是动画化的庆祝活动。"
    kongbai_s "只要趁现在提前把稿囤好，到时候就能出门好好玩一圈了。"
    kongbai_s "不过，是只在国内逛一逛呢，还是干脆跑到国外去玩呢？好难抉择啊……"
    shuyu_s "到时候再说吧，现在码字要紧。"
    kongbai_s "放弃了纠结，我转而继续投入到码字当中。"
    nvl hide
    nvl clear

    #黑屏转场
    window hide
    $quick_menu = False
    stop music
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $quick_menu = True
    #黑屏转场

    play sound "audio/effect/敲门的声音.ogg"
    "咚咚咚——"
    "第二天晚上，正当我在房间里码字的时候，房间门响起了几次轻轻的叩击声。"
    shuyu "进来吧。"
    scene bg bedroom_light onlayer background with dissolve
    play sound "audio/effect/慢走.ogg"
    show sd 23 at sd onlayer role with dissolve
    "只见鹿溪地端着手机走了进来，然后站在房间里一言不发。"
    luxi "……"
    "本以为她会开口告诉我她进门的缘由，但始终都没能听见那悦耳的声线。"
    "刚才还在键盘上跳跃的手悬在了半空中，我疑惑地扭过头去看她。"
    "明明找上门却迟迟没有说话，只是站在原地不动。"
    hide sd 23 at sd onlayer role with dissolve
    shuyu "……怎么了？"
    luxi "姐姐，我有件事想要告诉你。我可能……让你失望了。"
    shuyu "失望……？是摔破碗了吗，还是冰箱门一直开着没关？没什么大不了的，下次注意点就好。"
    "除了这些事之外，我实在想不出她有啥能会让我失望的。她可是我理想中的妹妹啊。"
    luxi "不是的，姐姐。我……被淘汰了。"
    shuyu "淘汰了是什么意思啊……你参加了什么……等一下，你是说——试音被淘汰了？！"
    luxi "嗯。"
    play music "audio/music/瓢泼大雨.ogg" fadein 1.0
    show shuyu shengqi at stand_left onlayer role with dissolve
    "我当场惊讶得一下就站了起来，走到了她的面前。而她就像个可怜的小动物一般，低着头不敢看我。"
    "绝对没错，最近她所参加过的试音只有一个……那就是《双生》的动画女主角试音。"
    shuyu "怎么可能，是不是弄错了？！我怎么不知道这件事？"
    show luxi nanguo at stand_right onlayer role with dissolve
    luxi "不知道……他们给我发了份邮件，说配得的确不错，但是他们已经找到了更好的选择。"
    shuyu "怎么可能会有更好的？试音我都听过了，是有几个人竞选了女主配音，但全都不如你啊！"
    shuyu "我给平台的说法也是，一直都在说你是所有人选里面最棒的一个，哪里还有其他人选？"
    shuyu "不行，我得给责编打个电话。"
    hide shuyu shengqi at stand_left onlayer role with dissolve
    hide luxi nanguo at stand_right onlayer role with dissolve
    show fj nanguotexie at sd onlayer role with dissolve
    "我从口袋中掏出手机，然而鹿溪却连忙伸手来阻止我——"
    luxi "不要！"
    "她下意识抬起了头，这时我才完全看清楚她的表情——"
    "她的眼眶周围以及鼻子都已经哭得红肿，就连眼睛都还是湿润的。"
    "这是我第一次见她哭。"
    hide fj nanguotexie at sd onlayer role with dissolve
    shuyu "鹿溪，你……"
    "她见我发现了她的哭脸，赶紧又扭过头去，用手背擦拭着眼睛。"
    "但声音却带着一股哭腔，整个人也开始抽泣起来。"
    show sd 24 at sd onlayer role with dissolve
    luxi "姐姐你真的全都听过了吗？万一里面真的有人比我更优秀呢？"
    luxi "会不会是你一直以来都带着滤镜看我，所以才觉得我更好？"
    shuyu "没，没有！"
    luxi "其实我配得很烂，你为了顾及我的感受才不说的对不对？"
    shuyu "不可能……你一直都是我心目中最好的，不可能有人比你更合适。"
    shuyu "绝对是哪里搞错了，我要去是问问怎么回事。"
    luxi "求你了，姐，不要。"
    shuyu "为什么？"
    luxi "输了就是输了，说明我还不够好。我不想你用这种方式帮我，我想靠自己你明白吗？"
    shuyu "……！"
    hide sd 24 at sd onlayer role with dissolve
    "看见我那难以置信的表情，她不愿再多说什么，只是扭头就朝着自己的房间跑了过去。"
    shuyu "等一下，鹿溪！"
    "没有回头，她一路跑回了自己的卧室里，然后紧紧地关上了房门。"
    scene bg bedroom_light onlayer background with dissolve
    play sound "audio/effect/关车门.ogg"
    "——砰，房门关上之后，屋子里就只留下了死一般的寂静。"

    #无意义停顿
    window hide
    $quick_menu = False
    pause 3.0
    window show
    $quick_menu = True
    #无意义停顿

    shuyu "……"
    "我深深地呼吸了一口，尽量尝试缓和那难以平复的心情，接着依然还是举起了手机。"
    shuyu "……对不起，虽然你叫我别打这个电话，但我必须要打。"
    play sound "audio/effect/电话等待.ogg"
    "拨通了责编的电话号码。"
    show fj shoujitonghua onlayer background with dissolve
    stop sound
    zebian "喂，舍言老师，怎么了？"
    shuyu "饼姐，听说动画试音的人选出来了？"
    zebian "啊？我才刚接到消息，你怎么又知道了？"
    shuyu "这你就不用管了，我就想问一下女主角配音的事。听说……换了？"
    zebian "你也知道得太清楚了吧……不过，嗯，换了。"
    shuyu "为什么，小爱她配得不够好吗？"
    zebian "好啊，她要是配得不好，怎么可能被我们选来配广播剧。"
    shuyu "那为什么要换她，我们不是都说她是最适合当主角的了吗？"
    zebian "等一下，你先别激动……首先动画和广播剧是不一样的，不是说声音合适就行了，有时候也要考虑别的因素。"
    shuyu "别的因素……什么意思？"
    zebian "简单说的话，就是平台那边有自己的考量。"
    zebian "《双生》是他们现在最重视的项目，无论是质量，还是宣发的噱头都要做到最好。"
    zebian "我听到的说法是……他们打算指定一个大牌声优来配女主角，这样宣传起来也更有效果。"
    shuyu "哪一个大牌声优？"
    zebian "就是现在最火的那个。"
    shuyu "……等一下，我在试音文件里没找到那个声优的名字啊？"
    zebian "要不然怎么叫指定呢？"
    shuyu "喂，要这么说的话，那他们重新试音到底有什么意义？"
    shuyu "五六个人来试音女主角，最后女主角居然是空降过来的！"
    zebian "就是为了让大家觉得她不是空降的，所以才开了这次试音会，你懂吧？"
    zebian "别说女主角了，就连配角都早就内定好了，不过好像都是些平台捧的新人，不算什么大牌。"
    zebian "你也不用太气馁，这种事是这样的，放宽心，平和对待就好。"
    voice start_28e5e5cd
    shuyu "原作者的选角都被忽略了，这要我怎么和平对待？"
    zebian "合同都签了，你还想怎么样？还不是要当做没这回事。"
    zebian "以后合作的时间还长，没必要对这种事太过认真，不然到时候弄得大家都下不了台。"
    window hide
    nvl clear
    $ quick_menu = True
    kongbai_s "她好像对这种事习以为常。"
    kongbai_s "上次和她一起在咖啡厅说说笑笑的鹿溪，现在仿佛是个和她素未谋面的陌生人。"
    kongbai_s "看到她面对如此不公的待遇，只知道站在一旁袖手旁观。"
    kongbai_s "不……是我产生了错觉，居然觉得她会站在鹿溪这一边，那根本是痴心妄想。"
    kongbai_s "现在能帮鹿溪的，就只剩我了。"
    nvl hide
    window show
    nvl clear
    shuyu "选角的事现在还没对外公布吧？"
    zebian "对啊，他们估计要让大V先发半个月的预热稿，怎么了？"
    shuyu "你把平台这个项目负责人的电话给我，我去和他说。"
    zebian "等一下，你想干什么？别去争这种事，我不会把电话给你的。"
    shuyu "那我就去找那些被换下来的声优，和他们一起把这件事曝光出来。"
    zebian "你这是要干嘛？至于做到这种地步吗？"
    shuyu "不然你就把负责人的电话给我，我来说，后面的就和你没什么关系了。"
    zebian "我是你的责编，你闹出什么事我们整个公司都要遭殃，怎么没关系？"
    zebian "我知道你在气头上，所以就更不能给你了。这样吧，你想说什么和我说，我来帮你转达。"
    shuyu "那你就跟他们说，原作作者要求选用试音里选出来的声优，不管是主角还是配角。"
    zebian "……好，我会转达的，但你要想清楚，不要被冲昏头脑。"
    zebian "你的决定不只会影响你自己，所有人也会被牵连进去的。"
    shuyu "我知道，你只管把我的意思传达过去就行了。"
    play sound "audio/effect/电话 挂.ogg"
    window hide
    nvl clear
    $ quick_menu = True
    kongbai_s "饼姐也有些心烦，没再多说什么就挂掉了电话。我放下手机，沮丧地坐在了床上。"
    kongbai_s "这种做法真的有用吗？其实我也不知道。比起平台来说，我个人的力量实在太有限了。"
    kongbai_s "但我不想鹿溪因为这种不公平的待遇而落泪，甚至把落选当做是自己的错。"
    kongbai_s "身为她的姐姐，我必须要帮她，哪怕代价是粉身碎骨。"
    nvl hide
    nvl clear

    #星空转场
    window hide
    $quick_menu = False
    stop music
    scene fj xingkong onlayer background with dissolve
    pause 3.0
    window show
    $quick_menu = True
    #星空转场

    show fj fangjian2men onlayer background with dissolve
    "我来到了她的房间门前，轻轻地敲了敲门。"
    play sound "audio/effect/敲门的声音.ogg"
    shuyu "鹿溪……鹿溪？"
    "里面传出了一句沙哑的回应。"
    luxi "别进来，让我自己一个人待会吧。"
    shuyu "我知道，你现在心情很不好，但我想告诉你，这次落选真的不是你的问题。"
    shuyu "我已经问过了，你落选是因为声优早就内定了，和你试音配得好不好根本没有关系。"
    shuyu "我只想让你知道，姐姐我是站在你这一边的，我现在也在想办法。"
    shuyu "鹿溪你先开门吧！鹿溪？"
    luxi "……"
    "原地等了好几秒，房间门依然没有要开的迹象。"
    "我垂下了头，看来今晚只能让她自己一个人在房间里平复心情了。"
    "但就在我转身离开的时候，门咔地一声开了——"
    play sound "audio/effect/开门声.ogg"
    scene bg fangjianyewan onlayer background with dissolve
    show sd 25 at sd onlayer role with dissolve
    "鹿溪头发散乱，泪眼婆娑地站在没有开灯的房间里。"
    luxi "姐姐，你说的……是真的吗？"
    shuyu "当然是真的，我都已经问清楚了，他们真的很过分！就为了一点话题度居然使用这种手段。"
    luxi "所以……我配得真的不差吗……？"
    shuyu "你配得很好，大家都觉得你配得是最完美的。我又不是没听过试音，只有你能把两姐妹的差异表现得这么出色。"
    hide sd 25 at sd onlayer role with dissolve
    "双手抓住鹿溪的肩膀，将自己的肯定与赞美用最直接的语句说出来。"
    "她盯着我的眼神依然楚楚可怜，但至少她能听得进我说话了。"
    luxi "真的吗……你不会是为了安慰我才这么说的吧？"
    shuyu "我什么时候骗过你？"
    luxi "……"
    play music "audio/music/银河系-欢乐欢快.ogg" fadein 1.0
    "她抽了抽鼻子，然后突然向前一步，张开双臂紧紧地抱住了我。"
    show sd 26 at sd onlayer role with dissolve
    luxi "对不起，姐姐，我刚才不该那样和你说话的！"
    shuyu "……没事，谁遇到烦心事的时候没说过几句泄气话呢？我不会怪你的。"
    "同样紧紧地抱住了她，拍着她的后背安慰她。"
    "然而抽鼻子的声音依然在耳边萦绕着，那是带着后悔而哭的声音。"
    hide sd 26 at sd onlayer role with dissolve
    shuyu "我听说哭对喉咙很不好哦……"
    luxi "……那，那我不哭了。"
    shuyu "乖妹妹……"
    show fj tuoxiexiangdui onlayer background with dissolve
    "我松开了拥抱，用手拂去她脸上的泪水，她的视线在我的脸上来回扫动着。"
    luxi "……姐姐，你也在哭吗？"
    shuyu "怎么可能，我可是你姐姐啊。"
    luxi "可你真的在——"
    show fj mohulihui onlayer background with dissolve
    "——眼前的一切都飞速变得模糊，就连鹿溪的脸都如同隔了一层雾般模糊不清。"
    "为什么这种时候，我的眼泪会莫名其妙掉出来呢？"
    "明明是我在安慰鹿溪，明明我没有任何理由哭的啊？但为什么……？"
    "我明白了，一定是因为天气太干燥了，所以我的眼睛才会干涩流泪。"
    luxi "姐姐……其实你已经做得够好了。"
    luxi "实在没办法的话，不如——就算了吧。"
    "她伸手擦去了我的泪水，随后向我挤出了一抹苦笑。"
    show fj jiajiao onlayer background with dissolve
    "我立刻再次将她拥入怀中，强撑着自己作为姐姐的坚强。"
    shuyu "没事，我一定会帮你的，相信我，我有办法，一切都会好起来的。"
    "一切都会好起来的……从小到大每次遇到什么伤心的事，我都会这么想。"
    "但这次不一样，我没法保证自己的做法真的能起到什么作用。"
    "或许就算我真的用尽浑身解数，最后也不过是以卵击石，落得个惨败的下场。"
    "所以对不起，鹿溪，我骗了你。"
    "其实——我也很害怕……"

    #无意义停顿
    window hide
    $ quick_menu = False
    pause 3.0
    #无意义停顿

    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene movie_pass onlayer background with dissolve
    $ renpy.pause(6,hard  = True)
    scene black onlayer background
    pause 2.0
    $ quick_menu = True
    window show
    #转场

    play music "audio/music/日常.ogg" fadein 1.0
    show fj fangjian2tianhuaban onlayer background with dissolve
    "第二天早上，我从鹿溪的床上醒了过来。"
    "她的房间还是老样子，窗帘也不拉上，每次阳光都将房间照得亮堂堂的，和我那24小时都昏暗无比的房间不一样。"
    "至于昨晚的事情我有些记不太清，只记得我们最后在床上互相倾诉心声，接着我就稀里糊涂地睡着了。"
    shuyu "嗯？"
    "话说回来，鹿溪她人呢？"
    "我朝周围看了看，床上就只有我一个人，鹿溪不在这里。"
    shuyu "鹿溪，鹿溪？"
    "回应我的只有风吹起窗纱的沙沙声。"
    play sound "audio/effect/衣服摩擦.ogg"
    "我从床头柜处抓起自己的眼镜戴上，一边抓着毛躁的头发一边下床，朝房间外走去。"
    stop sound
    scene bg ketingbaitian onlayer background with dissolve
    shuyu "鹿溪，你在吗？"
    show sd 27 at sd onlayer role with dissolve
    "从厨房冒出了一张圆圆的脸，脸上还带着疑惑的表情。"
    luxi "怎么了，姐姐？"
    shuyu "你是在……做早餐？"
    luxi "对啊，之前一直都是姐姐你在做早餐，今天也该让我来做一次了。"
    "听到厨房里响着滋滋的油声，她似乎是在做煎蛋。"
    hide sd 27 at sd onlayer role with dissolve
    luxi "刚好，新鲜出炉！"

    show fj tusijiandanwukafei onlayer background with dissolve
    "她将锅里的食物铲出，接着在厨房摆弄了一小会，就端出了两个盘子放在餐桌上。"
    luxi "看，这是我发现的最新吃法，吐司包夹煎蛋！"
    "只见两片白吐司之间夹着一片油煎蛋，里面还挤了鸡蛋酱和沙拉酱。"
    luxi "姐姐你试吃一下吧。"
    "这个做法让我有些不解，吐司就是吐司，煎蛋就是煎蛋，为什么能夹在一起？"
    "我皱着眉抓起了吐司，然后在鹿溪期待的目光下张嘴咬了一口。"
    shuyu "——哦！有种汉堡的感觉！"
    "真是奇妙……煎蛋夹在两片吐司中间，居然有了肉饼一般的质感。"
    "原本昏昏沉沉的脑子，瞬间就因这神奇的口感变得清醒了。"
    luxi "怎么样姐姐，好吃吧？"
    shuyu "太，太厉害了，要是再来杯咖啡就完美了！"
    luxi "我就知道姐姐你会这么说，所以我已经泡好了。"
    show fj tusijiandan onlayer background with dissolve
    "鹿溪回到厨房里端出一杯奶咖递给了我。我尝了一口，温度和味道都刚刚好。"
    shuyu "和我平时做的一模一样……奶和糖的量都堪称完美，你是怎么知道的？"
    luxi "因为每天都能看见姐姐你泡咖啡，所以我就偷偷记下了咖啡豆，还有糖和奶的量。"
    luxi "手法是在网上学的，不过我也没有想到做一杯手冲咖啡居然有这么多门道。"
    shuyu "其实也不用在意什么门道啦，我自己也只是随便做做，只要好喝就行。"
    shuyu "对了，你也坐下来一起吃嘛。"
    luxi "我已经吃过哦，就算没吃过，只要看见姐姐你吃东西的表情，也感觉已经饱了呢。"
    shuyu "唔……！"
    scene bg chufangbaitian onlayer background with dissolve
    show shuyusd lianhong at sd onlayer role with dissolve
    "看着她一边眯着眼冲我笑一边这么说，我的脸不由得升起了一股红晕。"
    "她现在怎么这么会撩啊？不过，我还挺喜欢的……"
    play sound "audio/effect/手机震动.ogg"
    "——嗡嗡嗡。"
    "手机震动了起来，我看了一眼来电显示，上面写着“责编”二字。"
    show shuyusd zhoumei at sd onlayer role with dissolve
    stop sound
    shuyu "……"
    "原本的笑容瞬间收敛，眉头也不由得皱了起来。"
    "这种时候给我打电话，看来是昨天的事有回复了。"
    luxi "是谁啊？"
    shuyu "……责编，可能是催稿吧，我先回屋接电话了。"
    play sound "audio/effect/快走.ogg"
    hide shuyusd zhoumei at sd onlayer role with dissolve
    "我朝鹿溪笑了笑，然后立即起身，朝着房间一路小跑过去。"
    stop sound
    scene bg ketingbaitian onlayer background with dissolve
    luxi "……"
    "鹿溪看着吃到一半的煎蛋吐司和咖啡，刚才的笑容也渐渐地消解——"
    luxi "姐姐……我也不是什么都不懂的啊……"

    #黑屏转场
    stop sound
    stop music
    window hide
    $quick_menu = False
    scene bg black onlayer background with dissolve
    pause 3.0
    window show
    $quick_menu = True
    #黑屏转场


    "将门关上之后，立马反锁。"
    show fj shoujitonghua onlayer background with dissolve
    shuyu "喂，饼姐，怎么样了？"
    zebian "我将你的话原封不动地转告给了他们，这已经是我能做到的极限了。"
    shuyu "那他们同意了吗？"
    zebian "他们很生气。"
    play music "audio/music/乡愁.ogg" fadein 1.0
    shuyu "诶？！"
    zebian "对不起，不过现实就是这样，签了约之后，原作作者就只是个给建议的人。"
    zebian "对平台来说，地位可能连一个小策划都不如，大概就比电脑前的观众好那么一点。"
    zebian "你也别太指望我了，你至少还能给建议，我们连给建议的资格都没有。"
    zebian "光是给你当传话筒，就已经是我们公司今年来最大的风险了。"
    shuyu "那难道就这样让他们黑幕吗？"
    zebian "黑幕到处都是，不差你这一次。"
    zebian "你一直窝在家里写小说可能不知道这一点，我提醒你一下。"
    shuyu "可是……我……"
    "我就像要把它捏碎般抓住手机，身体却又背靠在房间门上，慢慢滑坐下来。"
    "霎时间一股巨大的无力感贯穿了我，我想说点什么，但又什么都说不出来。"
    zebian "不过，也不是说你什么都做不了。"
    zebian "只要你不拼个鱼死网破，事情总是可能会有那么一丝转机的。"
    shuyu "……都这样了还能有转机吗？"
    zebian "我也不清楚算不算转机，但是……那个大牌声优的联系方式，我拿到了。"
    shuyu "什么？你的意思是说——？"
    zebian "我可以把它给你，但是你要答应我一件事。"
    shuyu "什么事，我可以答应。"
    zebian "如果你期待的转机没有到来的话，你就永远放弃追究这件事，听懂了吗？"
    shuyu "……我明白了。"
    zebian "哼……答应就好，也不枉费我帮你找那么多关系去要联系方式。"
    zebian "我只想告诉你，人是会变通的，以后不要再这样动不动就想着去和别人撕破脸皮了。"
    shuyu "好，你快发给我吧。"
    zebian "而且，说话的措辞要注意，态度要诚恳，不要冒犯别人。"
    zebian "我可不想明天看到新闻，说有著名声优遭遇某作家电话威胁。"
    voice start_967e976c
    shuyu "我保证不会，你看我平时说话哪里有威胁过别人？"
    zebian "是吗，我看你老在威胁我啊。"
    shuyu "怎么可能，那都是错觉……那个，谢谢你了饼姐，你可真是我的大救星！"
    zebian "好了好了，别再说恭维话了，号码我一会就发到你手机上。"
    zebian "不过你要记住，这个号码是你不知道从哪拿到的，不是我给你的，明白吗？"
    shuyu "明白了，我就说我是从一个不愿透露姓名的蓝头发责编口袋里偷来的。"
    zebian "你可真是……算了，我先挂了，之后再聊吧。"
    play sound "audio/effect/电话 挂.ogg"
    show fj qingkong onlayer background with dissolve
    "饼姐挂断了电话，我也长舒了一口气。"
    "好，这是最后一次机会了，如果能在这方面找到突破点的话……"
    "心里组织了一阵语言之后，我决定拨通这个电话号码。"
    play sound "audio/effect/电话等待.ogg"
    "嘟——嘟——嘟——"
    "铃声稍微响了一会之后，便有人接起了电话。"
    stop sound
    "接通的一瞬间，才发现自己的心情有多忐忑，但这种时候就只能上了。"
    shuyu "喂，您好，我是舍言，小说《双生》的原作作者……"

    #无意义停顿
    window hide
    $ quick_menu = False
    pause 3.0
    #无意义停顿

    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene black onlayer background with dissolve
    pause 2.0
    scene movie_pass onlayer background with dissolve
    $ renpy.pause(6,hard  = True)
    scene black onlayer background
    pause 2.0
    $ quick_menu = True
    window show
    #转场

    play music "audio/music/花落-勇气悲壮.ogg" fadein 1.0
    scene bg luyinshi onlayer background with dissolve
    "在那之后又过了两天，恰逢录制广播剧第二期的日子。"
    "似乎是为了我和错开到录音现场的时间，鹿溪半个小时前就一个人离开了。"
    "刚刚赶完新一章的我，没时间再做打扮就急忙戴上了黑帽黑口罩，抓起包包出门了。"
    "然而当我一脚踏入录音场地时，却发现周围的人都在用诧异的眼神盯着我看。"
    shuyu "……？"
    "说实话，我就是为了避免让人发现我没化妆才这么穿的，为什么反而大家都在看我啊？"
    "难道是把我认作是什么可疑分子了吗？这有点伤人诶……"
    shuyu "呃，我是舍言，今天是要录广播剧对吧？"
    "对着前台的小姐姐们询问，几位小姐姐却开始面面相觑。"
    "接着她们露出了有些尴尬的笑容，把我朝录音棚的方向领。"
    "但刚走没几步，一个熟悉的身影便拦在了路上。"
    zebian "舍言老师，你这是什么意思？"
    show CG05_01 onlayer background with dissolve
    "责编双手交叉在胸前，一副很生气的模样死盯着我，看起来像是要吃了我一样。"
    shuyu "怎，怎么了？你说这个口罩和帽子吗？我只是没化……"
    zebian "为什么要骗我？！"
    shuyu "……我骗你什么了？总不会我戴个口罩也算骗吧……"
    zebian "现在网上已经全曝光了，你说你骗我什么？"
    shuyu "曝光了……？"
    "等一下，不会是我前天打出去的那个电话被人曝光了吧？"
    "我赶紧掏出手机，搜索自己的笔名，然而出现在新闻第一条的居然是——"
    shuyu "等一下……这个是……？！"
    window hide
    nvl clear
    $ quick_menu = True
    kongbai_s "“《双生》广播剧曝黑幕，原作者舍言强塞妹妹当女主，观众：粉转黑了。”"
    kongbai_s "一条这样的新闻莫名其妙地出现在了网络上，而且点击量异常高。"
    kongbai_s "新闻不仅曝光了我和鹿溪的真实关系，还把鹿溪当上广播剧女主说成是我“强塞”进去的。"
    kongbai_s "甚至采访了在广播剧选角阶段落选的声优，表示我“在选角上只手遮天，让试音没有意义”。"
    kongbai_s "下面的评论区更是惨不忍睹，大量路人对我和鹿溪群起而攻之，骂得要多难听有多难听，仿佛我是个十恶不赦的坏人。"
    kongbai_s "甚至还有自称“知情者”的人开始歪曲事实，说我肆意干扰动画方的创作，让制作组“喘不过气”来。"
    kongbai_s "看完之后我当场愣在了原地，一时间不知道究竟该说些什么好。"
    nvl hide
    window show
    nvl clear
    show CG05_02 onlayer background with dissolve
    shuyu "鹿……小爱她现在在哪？她知道这件事吗？"
    zebian "她今天根本就没来，你说她知不知道？"
    shuyu "什么……？"
    zebian "我问你，小爱真的是你妹妹对吧？"
    shuyu "我……是，她是我妹妹。"
    zebian "你们明明是姐妹关系，但在我们面前假装不认识是吗？"
    shuyu "……嗯。"
    zebian "你之所以这么坚持让她去配动画女主，也是因为这个原因吧？"
    shuyu "……不，不对！我在选完角之前真的不知道她是我妹妹，我是后来才知道的！我选她真的是因为她很适合！"
    zebian "适合？谁会信你这句话？"
    shuyu "你啊！最早的声优名单不就是你给我的吗？而且是你给我推荐的小爱，说她声线最像！"
    zebian "我……我确实是这么说过没错，那是因为我不知道情况！要是我知道的话……"
    shuyu "还是会选小爱吧？"
    zebian "……"
    zebian "……确实，还是会选她。"
    show CG05_03 onlayer background with dissolve
    "饼姐脸上的严肃和怒意，此刻突然转变为了不好意思的赔笑。"
    "这点我倒完全不担心，毕竟事实就是——当初向我推荐鹿溪的人其实是她。"
    shuyu "别以为我不知道，你推荐她除了声线原因之外，还有一个原因是她和你合作过很多次了。"
    shuyu "在《双生》广播剧八字还没一撇之前，她就给你们配过不少有声漫画，还有别的广播剧。"
    shuyu "如果非要说小爱是被“黑幕”进来的话，那“黑幕”她的人应该是饼姐你才对吧！"
    zebian "咳咳咳咳……你说话这么大声干嘛，搞得大家都在看我们，这多不好，我们到一边聊吧。"
    "饼姐神色张皇地连忙把我推到了一边，然后压低了声音。"
    zebian "……那现在怎么办？这件事要是搞不定的话，别说你了，我们全公司都得跟着陪葬！"
    shuyu "别着急，我在想办法……话说这消息到底是从哪冒出来的……？"
    zebian "消息肯定是一个知道你和小爱关系的人泄露出去的，你都和谁说过你们的关系了？"
    shuyu "没啊，好像谁都没有说……等一下——"
    "突然间，我想到了一个人。看到我的表情后，责编也立马反应了过来。"
    hide CG05_03 onlayer background with dissolve
    show CG05_01 onlayer background with dissolve
    zebian "你是不是把这件事告诉了那个知名声优？"
    shuyu "我……我……"
    "难道真的是她……"
    zebian "我是让你去沟通，看能不能让她放弃动画女主角这个位置，你怎么把自己的弱点都泄露给别人了？"
    shuyu "我……我只是想着要真诚一些，用真心话去打动她……"
    zebian "真心话？这下完了……这么呆的作者为什么偏偏让我给摊上了啊……"
    play sound "audio/effect/慢走.ogg"
    "饼姐不由得扶住额头，然后一边叹气一边走开了。"
    scene fj qingkong onlayer background with dissolve
    shuyu "诶，饼姐你要去哪里啊？"
    zebian "我去写个声明，就说小爱是我选进来的，你之前不知情，不过大概没多少人会信就是了。"
    zebian "所以，我还得顺便把我的辞职信也写好。"
    shuyu "……好吧。"
    window hide
    nvl clear
    $ quick_menu = True
    kongbai_s "看来饼姐也没有什么办法，现在局面已经陷入了相当危急的情况了。"
    kongbai_s "可是……为什么她会把这件事情曝光出去？"
    kongbai_s "难道真的是我太幼稚了？轻易就相信了这个社会没有那么多尔虞我诈？"
    kongbai_s "啊……不行了，脑子太乱了，我得赶紧去找到鹿溪才行。"
    kongbai_s "她比我早半个小时出门，但却根本没有来录音现场，那她去了哪里？"
    kongbai_s "我决定给她拨个电话。"
    play sound "audio/effect/电话等待.ogg"
    nvl clear
    kongbai_s "对不起，您所拨打的用户已关机……"
    stop sound
    kongbai_s "怎么回事，她居然关机了……"
    kongbai_s "不在家也不在录音现场，手机也还关机了，她该不会是——"
    kongbai_s "一阵不好的预感涌上心头，我顾不上想太多，拔腿就跑出了录音现场。"
    nvl hide
    nvl clear

    #时间转场
    window hide
    $quick_menu = False
    stop music
    scene fj qingkong onlayer background with dissolve
    pause 2.0
    scene fj huanghun onlayer background with dissolve
    pause 2.0
    window show
    $quick_menu = True
    #时间转场

    scene bg jiangbianxiyang onlayer background with dissolve
    "天色渐渐变晚，我一个人在小区附近的街道来回寻找着她的踪影。"
    shuyu "鹿溪！鹿溪——！你在哪里？！"
    shuyu "鹿溪——鹿溪——！"
    "路边的行人都把我当做是傻子，个个都唯恐避之不及。"
    "而我的喉咙都开始喊哑了，但却依然没有找到她的身影。"
    "鹿溪她和我不一样，不会对出远门这种事有抵触，她要是想走的话，现在说不定已经离开本市了。"
    "看来只能打电话报警求助了。"
    "正当我刚刚拨打了报警电话时，一个有些熟悉的身影出现在了我的视野范围内。"
    play music "audio/music/真实的泪滴.ogg" fadein 1.0
    show fj yigerenbeiying onlayer background with dissolve
    "鹿溪她——抓着栏杆正在远眺着前方的江面。"
    shuyu "鹿溪！"
    "我欣喜若狂地冲到了她的身后，真的是她！她就在这里！"
    shuyu "原来你在这里，我一直在找你啊，跟我回去吧。"
    "然而，她却没有回过头来。"
    luxi "……我爸和我说过，这是他和你妈妈一见钟情的地方。"
    luxi "每次太阳落下的时候，从这边看的样子是最美的，姐姐，一起来看吧。"
    shuyu "唔……"
    show fj lianggerenbeiying onlayer background with dissolve
    "刚才的兴奋现在只剩下了茫然，我只好站在她左边，和她一起抓住这江边岸上的栏杆。"
    "太阳将余晖散落在江面上，而本身却在地平线上渐渐隐去。"
    shuyu "对不起……是我不小心暴露了我们的关系，你要生气的话就骂我吧。"
    "我原本只是想挣扎一下，为鹿溪找到那可能的一丝转机。"
    "但因为我的天真，事情变成了现在这个样子，我和鹿溪成了争议的风暴中心。"
    "我的读者开始取关，连载也到了岌岌可危的地步，恐怕就连鹿溪的工作也要一起葬送掉。"
    "就算那个声明发布出去，恐怕也只会越描越黑。"
    "我已经做过太多不理智的事了，不能再这样下去了。"
    luxi "我没有生气，其实我……已经想好了。"
    shuyu "想好……什么？"
    luxi "这件事是因我而起，如果我当初没有接下这份工作的话，事情也不会变成这样。"
    luxi "所以我决定……以后不当声优了。"
    shuyu "你说什么……？！"
    "突如其来的发言，让我一时间愣在了原地，完全反应不过来。"
    "以后不当声优了？为什么……？"
    luxi "你知道吗？最近你每次笑的时候，眉头都挤在了一起，笑得真的很勉强。"
    luxi "如果我的离开能够解决所有问题的话，我觉得我应该离开，至少，能挽回你的名誉……"
    shuyu "不行，成为声优不是你一直追求的目标吗？怎么能说不干就不干了？"
    luxi "比起姐姐你已经取得的成就来说，我不过是刚刚才起步，现在退出对我们两个都是最好的选择。"
    shuyu "不行，你不能就这样轻易放弃，这次就听我的，让我来解决好不好？我有办法。"
    show fj liangshuangxie onlayer background with dissolve
    "我抓住鹿溪的双臂，将她的身体转了过来，然而她的眼神依然望着地面。"
    luxi "你的办法，就是想硬扛过去对吧？"
    shuyu "没错，无论有多少人说我的不是，就算《双生》会掉再多粉甚至腰斩，我都不会改变态度。"
    shuyu "因为我知道你是最适合的，你只要用实力让那些质疑你的人闭嘴就行了。"
    luxi "你怎么就知道我是最适合的呢？说不定动画的声优才是最好的，只是配音还没有开始而已。"
    luxi "姐姐，强扭的瓜不甜，我是不会因为几句话就改变想法的，我又不是小孩子了。"
    shuyu "……好吧，我明白了。"
    "……她说得对，她已经不是小孩子了，她也比我想象中的要固执很多。"
    "难道真的没有挽回余地了吗？难道我这个姐姐哪怕一星半点也帮不了她吗？"
    "就这样让她放弃声优活动，不再参与配音，以此尽可能减少我个人的损失？"
    "可要是我强行让她继续当声优，她真的会感到开心吗？"
    "这种痛苦感仿佛要将我撕成两半，而我却陷入了根本看不清楚未来的迷惘。"
    "根本不知道该说什么好，该选什么好。"
    "就这样沉默着，任由落日最后的余晖洒在她的侧脸上，最后消失于地平线下。"
    luxi "先回家吧，姐姐。"
    shuyu "……"
    "我低着头，默默接受这个事实。"
    play sound "audio/effect/手机震动.ogg"
    "就在我们准备出发回家时，手机恰好响了起来。"
    stop sound
    shuyu "……饼姐？"
    "这种时候突然打电话给我，总有种要在火上浇油的预感，但接电话总比蒙在鼓里好，于是我接通了电话。"
    show fj huanghun onlayer background with dissolve
    shuyu "喂，不会是又有什么坏消息了吧？"
    zebian "——你到底和那个声优都说了什么？！"
    "耳边传来了超高分贝的激动质问，我瞬间把手机拉开了半米远。"
    shuyu "怎，怎么了？"
    zebian "她发声明了！说她要放弃动画女主，还夸了小爱配得好！"
    shuyu "什么……？！"
    zebian "你自己去网上看啊，她在网上帮你们说话了，还帮你们澄清了流言！"
    zebian "有了她帮忙发声，这下事情变得简单多了，我也不用写辞职信了！"
    "我赶紧切换了出去，在网上开始搜索起了这件事，随后一则动态出现在了眼前。"
    show fj shoujidongtai onlayer background with dissolve
    "看着我盯着屏幕的紧张神情，鹿溪不由得把头探了过来。"
    luxi "到底怎么了，姐姐？"
    shuyu "不是她曝光的……"
    luxi "不是她……？"
    shuyu "前几天我给动画版的声优打了电话，把事情的所有经过，还有你的配音文件都发给她了。"
    shuyu "你看，她现在站出来帮我们说话了！所以说肯定不是她，是别人干的！"
    "鹿溪一边看着屏幕，一边念着屏幕上的文字。"
    luxi "作为舍言老师的忠实粉丝，我希望《双生》的动画版配音能够契合原作的表现……"
    luxi "听了试音文件之后，我也认为小爱是最适合女主角的人选，所以我决定自愿退出企划，把机会让给小爱……"
    luxi "在小爱成为广播剧女主之前，舍言老师和小爱都不知道对方实际上是自己的姐姐和妹妹。"
    luxi "因此我以声誉担保，舍言老师是出于对作品负责的态度才选择的小爱，和她们之间的关系无关……"
    luxi "能看到自己喜欢的作品能以最好的方式呈现，是给作为《双生》粉丝的我最好的礼物……"
    "……"
    "鹿溪念到最后，眼里竟然泛出了些许泪光。"
    shuyu "你……还好吧？"
    luxi "为什么……为什么要帮我到这种地步？"
    shuyu "你说呢……？"
    play music "audio/music/前进吧少女.ogg" fadein 1.0
    show fj yongbaojianying onlayer background with dissolve
    "我伸出手想去摸她的头，然而她直接一把过来抱住了我。"
    luxi "姐姐……"
    shuyu "那你呢，你一开始对我不是挺冷淡的吗，为什么刚才又愿意为了我放弃当声优？"
    "我想，这两个问题一定都有着同一个答案吧？"
    luxi "那是因为……因为我害羞。"
    shuyu "诶……害羞？"
    "出现了预料之外的回答。"
    luxi "其实姐姐你……一直都是我的理想型，我其实从一开始就……喜欢你。"
    shuyu "啊，喜欢？你说的这个喜欢难道是……！"
    luxi "姐姐你不是一直都很擅长写这种剧情吗，难道你听不懂我的意思？"
    shuyu "我，我……！"
    show CG06_01 onlayer background with dissolve
    "还没来得及反应过来，鹿溪松开了怀抱，露出满脸通红却又坚定的表情盯着我。"
    show CG06_02 onlayer background with dissolve
    "紧接着，身体的重量压了过来，我们的双唇就这样紧紧地贴在了一起——"
    shuyu "……！"
    "我不由得被她压得连连后退，最后靠在了栏杆上。"
    "周围的路人也发出了惊讶的叫声，开始纷纷掏出手机拍照。"
    "经历了极其漫长的三秒钟之后，她稍稍松开了我。"
    hide CG06_02 onlayer background with dissolve
    luxi "怎么样，姐姐，你接受我的表白吗？"
    shuyu "我……我……"
    "我把早已热得发烫的脸转向一边，已经完全任由她宰割了。"
    show CG06_02 onlayer background with dissolve
    "鹿溪露出了满意的笑容，然后把我的头扭了过去，再一次吻了上来。"
    "这一次，我完全没有反抗，就连我自己也没有弄清楚缘由。"
    "明明我才是姐姐……为什么会变成这样啊……"

    #无意义停顿
    window hide
    $ quick_menu = False
    pause 3.0
    #无意义停顿

    #转场
    stop sound
    stop music
    window hide
    $ quick_menu = False
    scene ED onlayer background with dissolve
    $ renpy.pause(61,hard  = True)
    scene black onlayer background
    pause 2.0
    #转场

    return
