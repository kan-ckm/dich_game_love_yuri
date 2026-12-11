transform stand_left:
    anchor (0.5,0.5)
    pos (400,1000)
    zoom 0.5

transform stand_middle:
    anchor (0.5,0.5)
    pos (960,1000)
    zoom 0.5

transform stand_right:
    anchor (0.5,0.5)
    pos (1520,1000)
    zoom 0.5

transform middle_to_left:
    pos (920,1000)
    ease 1.0 pos (400,1000)

transform left_to_left:
    pos (400,1000)
    ease 1.0 pos (0,1000) alpha 0.0

transform middle_to_right:
    pos (960,1000)
    ease 1.0 pos (1520,1000)

transform right_to_right:
    pos (1520,1000)
    ease 1.0 pos (1920,1000) alpha 0.0

transform left_to_middle:
    pos (400,1000)
    ease 1.0 pos (960,1000)

transform right_to_middle:
    pos (1520,1000)
    ease 1.0 pos (960,1000)

transform left_to_middleright:
    pos (400,1000)
    ease 1.0 pos (1520,1000)

transform middleright_to_left:
    pos (1520,1000)
    ease 1.0 pos (400,1000)

#sd
transform sd:
    xcenter 0.5
    ypos 50
    zoom 0.5

#LOGO
image logo llht = "gui/splashscreen/制作组logo.png"
image logo mf = "gui/splashscreen/公司logo.png"

#movie
image movie_main = Movie(play="movie/Bg.webm")

#op
image op = Movie(play="movie/op.webm")
#ED
image ED = Movie(play="movie/ED.webm")
#pass
image movie_pass = Movie(play="movie/pass.webm")


#Character
#鹿溪
#高兴
image luxi gaoxing = "images/character/luxi/gaoxing.png"
#开心
image luxi kaixin = "images/character/luxi/kaixin.png"
#难过
image luxi nanguo = "images/character/luxi/nanguo.png"
#生气
image luxi shengqi = "images/character/luxi/shengqi.png"
#正常
image luxi zhengchang = "images/character/luxi/zhengchang.png"

#舒谕
#开心
image shuyu kaixin = "images/character/shuyu/kaixin.png"
#难过
image shuyu nanguo = "images/character/shuyu/nanguo.png"
#生气
image shuyu shengqi = "images/character/shuyu/shengqi.png"
#兴奋
image shuyu xingfen = "images/character/shuyu/xingfen.png"
#正常
image shuyu zhengchang = "images/character/shuyu/zhengchang.png"

#饼干
#开心
image binggan kaixin = "images/character/binggan/kaixin.png"
#难过
image binggan nanguo = "images/character/binggan/nanguo.png"
#伤心
image binggan shangxin = "images/character/binggan/shangxin.png"
#着急
image binggan zhaoji = "images/character/binggan/zhaoji.png"
#正常
image binggan zhengchang = "images/character/binggan/zhengchang.png"

#CG
#CG01
image CG01_01 = "images/cg/CG1-1.png"
image CG01_02 = "images/cg/CG1-2.png"
image CG01_03 = "images/cg/CG1-3.png"
# #CG02
image CG02_01 = "images/cg/CG2-1.png"
image CG02_02 = "images/cg/CG2-2.png"
image CG02_03 = "images/cg/CG2-3.png"
image CG02_04 = "images/cg/CG2-4.png"
image CG02_05 = "images/cg/CG2-5.png"
image CG02_06 = "images/cg/CG2-6.png"
image CG02_07 = "images/cg/CG2-7.png"
image CG02_08 = "images/cg/CG2-8.png"
#CG03
image CG03_01 = "images/cg/CG3-1.png"
image CG03_02 = "images/cg/CG3-2.png"
image CG03_03 = "images/cg/CG3-3.png"
#CG04
image CG04_01 = "images/cg/CG4-1.png"
image CG04_02 = "images/cg/CG4-2.png"
#CG05
image CG05_01 = "images/cg/CG5-1.png"
image CG05_02 = "images/cg/CG5-2.png"
image CG05_03 = "images/cg/CG5-3.png"
#CG06
image CG06_01 = "images/cg/CG6-1.png"
image CG06_02 = "images/cg/CG6-2.png"

#thumb
#thumb 01
#CG01thumb
image thumb 01 = "images/thumb/CG1-1.png"
image thumb 01Bright:
    "images/thumb/CG1-1.png"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb 02
#CG02thumb
image thumb 02 = "images/thumb/CG2-1.png"
image thumb 02Bright:
    "images/thumb/CG2-1.png"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb 03
#CG03thumb
image thumb 03 = "images/thumb/CG3-1.png"
image thumb 03Bright:
    "images/thumb/CG3-1.png"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb 04
#CG04thumb
image thumb 04 = "images/thumb/CG4-1.png"
image thumb 04Bright:
    "images/thumb/CG4-1.png"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb 05
#CG05thumb
image thumb 05 = "images/thumb/CG5-1.png"
image thumb 05Bright:
    "images/thumb/CG5-1.png"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb 06
#CG06thumb
image thumb 06 = "images/thumb/CG6-1.png"
image thumb 06Bright:
    "images/thumb/CG6-1.png"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)

#thumb sd01
#sd01thumb
image thumb sd01 = "images/thumb/1.jpg"
image thumb sd01Bright:
    "images/thumb/1.jpg"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb sd02
#sd02thumb
image thumb sd02 = "images/thumb/3_1.jpg"
image thumb sd02Bright:
    "images/thumb/3_1.jpg"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb sd03
#sd03thumb
image thumb sd03 = "images/thumb/6_1.jpg"
image thumb sd03Bright:
    "images/thumb/6_1.jpg"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb sd04
#sd04thumb
image thumb sd04 = "images/thumb/7_1.jpg"
image thumb sd04Bright:
    "images/thumb/7_1.jpg"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb sd05
#sd05thumb
image thumb sd05 = "images/thumb/8.jpg"
image thumb sd05Bright:
    "images/thumb/8.jpg"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb sd06
#sd06thumb
image thumb sd06 = "images/thumb/11.jpg"
image thumb sd06Bright:
    "images/thumb/11.jpg"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb sd07
#sd07thumb
image thumb sd07 = "images/thumb/14_1.jpg"
image thumb sd07Bright:
    "images/thumb/14_1.jpg"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb sd08
#sd08thumb
image thumb sd08 = "images/thumb/15_1.jpg"
image thumb sd08Bright:
    "images/thumb/15_1.jpg"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb sd09
#sd09thumb
image thumb sd09 = "images/thumb/16_1.jpg"
image thumb sd09Bright:
    "images/thumb/16_1.jpg"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb sd10
#sd10thumb
image thumb sd10 = "images/thumb/17.jpg"
image thumb sd10Bright:
    "images/thumb/17.jpg"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb sd11
#sd11thumb
image thumb sd11 = "images/thumb/20_1.jpg"
image thumb sd11Bright:
    "images/thumb/20_1.jpg"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb sd12
#sd12thumb
image thumb sd12 = "images/thumb/21.jpg"
image thumb sd12Bright:
    "images/thumb/21.jpg"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb sd13
#sd13thumb
image thumb sd13 = "images/thumb/25.jpg"
image thumb sd13Bright:
    "images/thumb/25.jpg"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)
#thumb sd14
#sd14thumb
image thumb sd14 = "images/thumb/28_1.jpg"
image thumb sd14Bright:
    "images/thumb/28_1.jpg"
    linear 0.2 matrixcolor BrightnessMatrix(0.05)


#bg
#舒谕房间
image bg bedroom_day = "images/bg/bedroom_day.png"
image bg bedroom_light = "images/bg/bedroom_light.png"
image bg bedroom_sunset = "images/bg/bedroom_sunset.png"
image bg bedroom_black = "images/bg/bedroom_black.png"
#客厅
image bg ketingbaitian = "images/bg/ketingbaitian.png"
image bg ketingyewan = "images/bg/ketingyewan.png"
image bg ketingxiyang = "images/bg/ketingxiyang.png"
#黑屏
image bg black = "images/bg/black.png"
#厨房
image bg chufangbaitian = "images/bg/chufangbaitian.png"
image bg chufangdengguang = "images/bg/chufangdengguang.png"
image bg chufangxiyang = "images/bg/chufangxiyang.png"
image bg chufangyewan = "images/bg/chufangyewan.png"
#鹿溪房间
image bg fangjianbaitian = "images/bg/fangjianbaitian.png"
image bg fangjiandengguang = "images/bg/fangjiandengguang.png"
image bg fangjianxiyang = "images/bg/fangjianxiyang.png"
image bg fangjianyewan= "images/bg/fangjianyewan.png"
#江边
image bg jiangbianbaitian = "images/bg/jiangbianbaitian.png"
image bg jiangbianxiyang = "images/bg/jiangbianxiyang.png"
#咖啡厅
image bg kafeidian = "images/bg/kafeidian.png"
#录音室
image bg luyinshi = "images/bg/luyinshi.png"
#浴室
image bg yushi = "images/bg/yushi.png"
image bg yushishuiqi = "images/bg/yushishuiqi.png"

#sd
#SD01
image sd 01 = "images/sd/1.jpg"
#sd02
image sd 02 = "images/sd/2.jpg"
#sd03
image sd 03_1 = "images/sd/3_1.jpg"
image sd 03_2 = "images/sd/3_2.jpg"
image sd 03_3 = "images/sd/3_3.jpg"
#sd04
image sd 04 = "images/sd/4.jpg"
#sd05
image sd 05 = "images/sd/5.jpg"
#sd06
image sd 06_1 = "images/sd/6_1.jpg"
image sd 06_2 = "images/sd/6_2.jpg"
image sd 06_3 = "images/sd/6_3.jpg"
#sd07
image sd 07_1 = "images/sd/7_1.jpg"
image sd 07_2 = "images/sd/7_2.jpg"
image sd 07_3 = "images/sd/7_3.jpg"
#sd08
image sd 08 = "images/sd/8.jpg"
#sd09
image sd 09 = "images/sd/9.jpg"
#sd10
image sd 10 = "images/sd/10.jpg"
#sd11
image sd 11 = "images/sd/11.jpg"
#sd12
image sd 12 = "images/sd/12.jpg"
#sd13
image sd 13 = "images/sd/13.jpg"
#sd14
image sd 14_1 = "images/sd/14_1.jpg"
image sd 14_2 = "images/sd/14_2.jpg"
image sd 14_3 = "images/sd/14_3.jpg"
#sd15
image sd 15_1 = "images/sd/15_1.jpg"
image sd 15_2 = "images/sd/15_2.jpg"
#sd16
image sd 16_1 = "images/sd/16_1.jpg"
image sd 16_2 = "images/sd/16_2.jpg"
image sd 16_3 = "images/sd/16_3.jpg"
#sd17
image sd 17 = "images/sd/17.jpg"
#sd18
image sd 18 = "images/sd/18.jpg"
#sd19
image sd 19_1 = "images/sd/19_1.jpg"
image sd 19_2 = "images/sd/19_2.jpg"
#sd20
image sd 20_1 = "images/sd/20_1.jpg"
image sd 20_2 = "images/sd/20_2.jpg"
#sd21
image sd 21 = "images/sd/21.jpg"
#sd22
image sd 22 = "images/sd/22.jpg"
#sd23
image sd 23 = "images/sd/23.jpg"
#sd24
image sd 24 = "images/sd/24.jpg"
#sd25
image sd 25 = "images/sd/25.jpg"
#sd26
image sd 26 = "images/sd/26.jpg"
#sd27
image sd 27 = "images/sd/27.jpg"
#sd28
image sd 28_1 = "images/sd/28_1.jpg"
image sd 28_2 = "images/sd/28_2.jpg"
image sd 28_3 = "images/sd/28_3.jpg"
image sd 28_4 = "images/sd/28_4.jpg"
#sd29
image sd 29 = "images/sd/29.jpg"

#luxisd
image luxisd buzhikefou = "images/character/luxisd/buzhikefou.png"
image luxisd chijing = "images/character/luxisd/chijing.png"
image luxisd duzui = "images/character/luxisd/duzui.png"
image luxisd huaixiao = "images/character/luxisd/huaixiao.png"
image luxisd kaixin = "images/character/luxisd/kaixin.png"
image luxisd lianhong = "images/character/luxisd/lianhong.png"
image luxisd mizhiweixiao = "images/character/luxisd/mizhiweixiao.png"
image luxisd ruoyousuosi = "images/character/luxisd/ruoyousuosi.png"
image luxisd shengqi = "images/character/luxisd/shengqi.png"
image luxisd songkouqi = "images/character/luxisd/songkouqi.png"
image luxisd waitou = "images/character/luxisd/waitou.png"
image luxisd xiao = "images/character/luxisd/xiao.png"
image luxisd yansu = "images/character/luxisd/yansu.png"
image luxisd zuiying = "images/character/luxisd/zuiying.png"

#shuyusd
image shuyusd duzui = "images/character/shuyusd/duzui.png"
image shuyusd ganga = "images/character/shuyusd/ganga.png"
image shuyusd huangzhang = "images/character/shuyusd/huangzhang.png"
image shuyusd kaixin = "images/character/shuyusd/kaixin.png"
image shuyusd lianhong = "images/character/shuyusd/lianhong.png"
image shuyusd mizhiweixiao = "images/character/shuyusd/mizhiweixiao.png"
image shuyusd shengqi = "images/character/shuyusd/shengqi.png"
image shuyusd siyuyan = "images/character/shuyusd/siyuyan.png"
image shuyusd weixiao = "images/character/shuyusd/weixiao.png"
image shuyusd yansu = "images/character/shuyusd/yansu.png"
image shuyusd zhoumei = "images/character/shuyusd/zhoumei.png"

#fj
#冰箱
image fj bingxiangguan = "images/fj/bingxiangguan.png"
image fj bingxiangkai = "images/fj/bingxiangkai.png"
#手机
image fj bohao = "images/fj/bohao.png"
image fj laidian = "images/fj/laidian.png"
image fj shoujitonghua = "images/fj/shoujitonghua.png"
#天花板
image fj tianhuaban = "images/fj/tianhuaban.png"
#windows
image fj windowzhuomian = "images/fj/windowzhuomian.png"
image fj windowxiping = "images/fj/windowxiping.png"
image fj windowworld = "images/fj/windowworld.png"
image fj windowyoujian = "images/fj/windowyoujian.png"
image fj windowduihuajieshou = "images/fj/windowduihuajieshou.png"
image fj windowduihuashuru = "images/fj/windowduihuashuru.png"
image fj windowduihuahuanren = "images/fj/windowduihuahuanren.png"
#饮料
image fj zhuoshangkele = "images/fj/zhuoshangkele.png"
#天空
image fj baoyu = "images/fj/baoyu.png"
image fj huanghun = "images/fj/huanghun.png"
image fj qingkong = "images/fj/qingkong.png"
image fj xingkong = "images/fj/xingkong.png"
#非人物分镜
image fj kuaidi = "images/fj/kuaidi.png"
image fj lajitong = "images/fj/lajitong.png"
image fj manzhuofancai = "images/fj/manzhuofancai.png"
image fj manzhuofancaishaoyige = "images/fj/manzhuofancaishaoyige.png"
image fj menxiayimian = "images/fj/menxiayimian.png"
image fj shoujidongtai = "images/fj/shoujidongtai.png"
image fj shufeng = "images/fj/shufeng.png"
image fj shufei = "images/fj/shufei.png"

#混搭
image fj fangjian2men = "images/fj/fangjian2men.png"
image fj jiajiao = "images/fj/jiajiao.png"


image fj lianggerenbeiying = "images/fj/lianggerenbeiying.png"
image fj liangshuangxie = "images/fj/liangshuangxie.png"


image fj menkuanglianhong = "images/fj/menkuanglianhong.png"
image fj menkuanglianhong2 = "images/fj/menkuanglianhong2.png"

image fj mohulihui = "images/fj/mohulihui.png"

image fj natieyishifengmishui = "images/fj/natieyishifengmishui.png"
image fj pengdaoshuibei = "images/fj/pengdaoshuibei.png"



image fj shuiqirenwulunkuo = "images/fj/shuiqirenwulunkuo.png"
image fj suogushuidi1 = "images/fj/suogushuidi1.png"
image fj suogushuidi = "images/fj/suogushuidi.png"

image fj tuoxielikai = "images/fj/tuoxielikai.png"
image fj tuoxiexiangdui = "images/fj/tuoxiexiangdui.png"
image fj tusijiandan = "images/fj/tusijiandan.png"
image fj tusijiandanwukafei = "images/fj/tusijiandanwukafei.png"

image fj yaohuangdeshou = "images/fj/yaohuangdeshou.png"
image fj yigerenbeiying = "images/fj/yigerenbeiying.png"
image fj yongbaojianying = "images/fj/yongbaojianying.png"
image fj yushimen = "images/fj/yushimen.png"

image fj zhuobanshenlihui = "images/fj/zhuobanshenlihui.png"
image fj huangzhangyanjingtexie = "images/fj/huangzhangyanjingtexie.png"
image fj baozhen = "images/fj/baozhen.png"
image fj zhangzui = "images/fj/zhangzui.png"

image fj lianhong = "images/fj/lianhong.png"
image fj zhuomianshangdeshu = "images/fj/zhuomianshangdeshu.png"
image fj fangjian2tianhuaban = "images/fj/fangjian2tianhuaban.png"
image fj nanguotexie = "images/fj/nanguotexie.png"
