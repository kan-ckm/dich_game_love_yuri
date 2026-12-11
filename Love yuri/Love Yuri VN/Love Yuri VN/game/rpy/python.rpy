init -2 python:
    style.pref_slider.left_bar = "gui/slider/horizontal_hover_bar.png"
    style.pref_slider.right_bar = "gui/slider/horizontal_idle_bar.png"

    style.pref_slider.xmaximum = 480
    style.pref_slider.ymaximum = 0

    style.pref_slider.thumb = "gui/slider/horizontal_idle_thumb.png"
    style.pref_slider.thumb_offset = 3
    style.pref_slider.left_gutter = 30
    style.pref_slider.right_gutter = 50
    style.pref_slider.thumb_shadow = None


    style.pref_slider.bottom_bar = "gui/slider/vertical_hover_bar.png"
    style.pref_slider.top_bar = "gui/slider/vertical_idle_bar.png"
transform cg_fade:
    anchor (0.5,0.5)
    pos (960,540)
    alpha 0.0
    zoom 0.9
    ease 0.5 alpha 1.0 zoom 1.0

init python:



    import pygame
    import math
    import random

    config.thumbnail_width = 350
    config.thumbnail_height = 197

    #自动配音
    config.auto_voice = "audio/voice/{id}.ogg"

    #随机音乐
    #max_musics = 2 # 最多有多少title音乐
    #menu_musics = "audio/splashscreen/" + str(random.randint(1,max_musics)) + ".ogg"

    max_hover_musics = 7 # 最多有多少title音乐
    hover_musics = [1,2,3,4,5,6,7]
    random.shuffle(hover_musics)
    hover_musics1 = "audio/click/" + "hover" +str(hover_musics[0]) + ".wav"
    hover_musics2 = "audio/click/" + "hover" +str(hover_musics[1]) + ".wav"
    hover_musics3 = "audio/click/" + "hover" +str(hover_musics[2]) + ".wav"
    hover_musics4 = "audio/click/" + "hover" +str(hover_musics[3]) + ".wav"
    hover_musics5 = "audio/click/" + "hover" +str(hover_musics[4]) + ".wav"
    hover_musics6 = "audio/click/" + "hover" +str(hover_musics[5]) + ".wav"
    hover_musics7 = "audio/click/" + "hover" +str(hover_musics[6]) + ".wav"

    #跟随鼠标运动
    # class TrackCursor(renpy.Displayable):
    #     def __init__(self, child, paramod, **kwargs):
    #
    #         super(TrackCursor, self).__init__()
    #
    #         self.child = renpy.displayable(child)
    #         self.x = 0
    #         self.y = 0
    #         self.actual_x = 0
    #         self.actual_y = 0
    #
    #         self.paramod = paramod
    #         self.last_st = 0
    #
    #     def render(self, width, height, st, at):
    #         rv = renpy.Render(width, height)
    #         minimum_speed = 0.5
    #         maximum_speed = 3
    #         speed = 1 + minimum_speed
    #         mouse_distance_x = min(maximum_speed, max(minimum_speed, (self.x - self.actual_x)))
    #         mouse_distance_y = (self.y - self.actual_y)
    #         if self.x is not None:
    #             st_change = st - self.last_st
    #             self.last_st = st
    #             self.actual_x = math.floor(self.actual_x + ((self.x - self.actual_x) * speed * (st_change )) * self.paramod)
    #             self.actual_y = math.floor(self.actual_y + ((self.y - self.actual_y) * speed * (st_change)) * self.paramod)
    #
    #             if mouse_distance_y <= minimum_speed:
    #                 mouse_distance_y = minimum_speed
    #             elif mouse_distance_y >= maximum_speed:
    #                 mouse_distance_y = maximum_speed
    #
    #             cr = renpy.render(self.child, width, height, st, at)
    #             cw, ch = cr.get_size()
    #             rv.blit(cr, (self.actual_x, self.actual_y))
    #
    #         renpy.redraw(self, 0)
    #         return rv
    #     def event(self, ev, x, y, st):
    #         hover = ev.type == pygame.MOUSEMOTION
    #         click = ev.type == pygame.MOUSEBUTTONDOWN
    #         mousefocus = pygame.mouse.get_focused()
    #         if hover:
    #             if (x != self.x) or (y != self.y) or click:
    #                 self.x = -x /self.paramod
    #                 self.y = -y /self.paramod

    #Gallery
    # 步骤1，创建Gallery对象。
    g = Gallery()

    # 未解锁的图片，尺寸与CG缩略图相同。
    # g.locked_button = "gui/button/saveload/lock-Nromal.png"

    # 步骤2，在画廊中添加按钮和图像。

    g.button("CG01_01")
    g.unlock_image("CG01_01")
    g.transform(cg_fade)
    g.unlock_image("CG01_02")
    g.unlock_image("CG01_03")

    g.button("CG02_01")
    g.unlock_image("CG02_01")
    g.transform(cg_fade)
    g.unlock_image("CG02_02")
    g.unlock_image("CG02_03")
    g.unlock_image("CG02_04")
    g.unlock_image("CG02_05")
    g.unlock_image("CG02_06")
    g.unlock_image("CG02_07")
    g.unlock_image("CG02_08")

    g.button("CG03_01")
    g.unlock_image("CG03_01")
    g.transform(cg_fade)
    g.unlock_image("CG03_02")
    g.unlock_image("CG03_03")

    g.button("CG04_01")
    g.unlock_image("CG04_01")
    g.transform(cg_fade)
    g.unlock_image("CG04_02")

    g.button("CG05_01")
    g.unlock_image("CG05_01")
    g.transform(cg_fade)
    g.unlock_image("CG05_02")
    g.unlock_image("CG05_03")

    g.button("CG06_01")
    g.unlock_image("CG06_01")
    g.transform(cg_fade)
    g.unlock_image("CG06_02")
#
    g.button("sd01")
    g.unlock_image("sd 01")
    g.transform(cg_fade)
    g.unlock_image("sd 02")
    g.unlock_image("sd 04")
    g.unlock_image("sd 05")

    g.button("sd02")
    g.unlock_image("sd 03_1")
    g.transform(cg_fade)
    g.unlock_image("sd 03_2")
    g.unlock_image("sd 03_3")

    g.button("sd03")
    g.unlock_image("sd 06_1")
    g.transform(cg_fade)
    g.unlock_image("sd 06_2")
    g.unlock_image("sd 06_3")

    g.button("sd04")
    g.unlock_image("sd 07_1")
    g.transform(cg_fade)
    g.unlock_image("sd 07_2")
    g.unlock_image("sd 07_3")

    g.button("sd05")
    g.unlock_image("sd 08")
    g.transform(cg_fade)
    g.unlock_image("sd 09")
    g.unlock_image("sd 10")

    g.button("sd06")
    g.unlock_image("sd 11")
    g.transform(cg_fade)
    g.unlock_image("sd 12")
    g.unlock_image("sd 13")

    g.button("sd07")
    g.unlock_image("sd 14_1")
    g.transform(cg_fade)
    g.unlock_image("sd 14_2")
    g.unlock_image("sd 14_3")

    g.button("sd08")
    g.unlock_image("sd 15_1")
    g.transform(cg_fade)
    g.unlock_image("sd 15_2")

    g.button("sd09")
    g.unlock_image("sd 16_1")
    g.transform(cg_fade)
    g.unlock_image("sd 16_2")
    g.unlock_image("sd 16_3")

    g.button("sd10")
    g.unlock_image("sd 17")
    g.transform(cg_fade)
    g.unlock_image("sd 18")
    g.unlock_image("sd 19_1")
    g.unlock_image("sd 19_2")

    g.button("sd11")
    g.unlock_image("sd 20_1")
    g.transform(cg_fade)
    g.unlock_image("sd 20_2")

    g.button("sd12")
    g.unlock_image("sd 21")
    g.transform(cg_fade)
    g.unlock_image("sd 22")
    g.unlock_image("sd 23")
    g.unlock_image("sd 24")

    g.button("sd13")
    g.unlock_image("sd 25")
    g.transform(cg_fade)
    g.unlock_image("sd 26")
    g.unlock_image("sd 27")
    g.unlock_image("sd 29")

    g.button("sd14")
    g.unlock_image("sd 28_1")
    g.transform(cg_fade)
    g.unlock_image("sd 28_2")
    g.unlock_image("sd 28_3")
    g.unlock_image("sd 28_4")
