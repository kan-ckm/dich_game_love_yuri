## 快捷菜单界面 ######################################################################
##
## 快捷菜单显示于游戏内，以便于访问游戏外的菜单。

screen quick_menu():

    ## 确保该菜单出现在其他界面之上，
    zorder 100

    if quick_menu:
        #Hide Interface
        # button pos (1641, 738):
        button pos (1483, 977):
            background Image("gui/button/dialog/hide.png", xalign = 0.5, yalign = 0.5)
            add "gui/button/dialog/hide_hover.png" at button_fadeinout
            hover_sound "audio/click/hover1.wav"
            activate_sound "audio/click/activate.wav"
            action HideInterface()

        #Skip
        #auto
        button pos (1239, 977):
            background Image("gui/button/dialog/auto.png", xalign = 0.5, yalign = 0.5)
            if (renpy.is_skipping() == True):
                add "gui/button/dialog/auto_hover.png"
            else:
                add "gui/button/dialog/auto_hover.png" at button_fadeinout
            hover_sound "audio/click/hover4.wav"
            activate_sound "audio/click/activate.wav"
            #action Skip() alternate Skip(fast=True, confirm=True)
            action Preference("auto-forward", "toggle")

        #History
        button pos (1564, 977):
            background Image("gui/button/dialog/history.png", xalign = 0.5, yalign = 0.5)
            add "gui/button/dialog/history_hover.png"at button_fadeinout
            hover_sound "audio/click/hover7.wav"
            activate_sound "audio/click/activate.wav"
            action ShowMenu('history')

        # # button pos (hideposx, hideposy):
        # button pos (1315, 985):
        #     background Image("gui/button/dialog/Hide-Normal.png", xalign = 0.5, yalign = 0.5)
        #     add "gui/button/dialog/Hide-Touch.png" at button_fadeinout
        #     # hover_sound "audio/click/hover1.wav"
        #     # activate_sound "audio/click/activate.wav"
        #     action HideInterface()

        # #auto-forward
        # button pos (1726, 740):
        #     background Image("gui/button/dialog/Next-Normal.png", xalign = 0.5, yalign = 0.5)
        #     if (preferences.afm_enable == True):
        #         add "gui/button/dialog/Next-Touch.png"
        #     else:
        #         add "gui/button/dialog/Next-Touch.png" at button_fadeinout
        #     # hover_sound "audio/click/hover2.wav"
        #     # activate_sound "audio/click/activate.wav"
        #     action Preference("auto-forward", "toggle")



        #Save
        button pos (1320, 977):
            background Image("gui/button/dialog/save.png", xalign = 0.5, yalign = 0.5)
            add "gui/button/dialog/save_hover.png" at button_fadeinout
            hover_sound "audio/click/hover5.wav"
            activate_sound "audio/click/activate.wav"
            action ShowMenu('save')

        #Load
        button pos (1402, 977):
            background Image("gui/button/dialog/load.png", xalign = 0.5, yalign = 0.5)
            add "gui/button/dialog/load_hover.png" at button_fadeinout
            hover_sound "audio/click/hover6.wav"
            activate_sound "audio/click/activate.wav"
            action ShowMenu('load')

        #Setting
        button pos (1645, 977):
            background Image("gui/button/dialog/system.png", xalign = 0.5, yalign = 0.5)
            add "gui/button/dialog/system_hover.png" at button_fadeinout
            hover_sound "audio/click/hover1.wav"
            activate_sound "audio/click/activate.wav"
            action ShowMenu('preferences')

        #back
        button pos (1726, 977):
            background Image("gui/button/dialog/title.png", xalign = 0.5, yalign = 0.5)
            add "gui/button/dialog/title_hover.png" at button_fadeinout
            hover_sound "audio/click/hover1.wav"
            activate_sound "audio/click/activate.wav"
            #action ShowMenu("main_menu")
            action MainMenu(confirm = True)

## 此语句确保只要玩家没有明确隐藏界面，就会在游戏中显示“quick_menu”界面。
init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True
