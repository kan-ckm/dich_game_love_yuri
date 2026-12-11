## 设置画面######################################################################
##

screen game_menu(title, scroll=None, yinitial=0.0):

    style_prefix "game_menu"

    add "gui/main_menu.png"


    # #主界面
    # button pos (1093, 969):
    #     background Image("gui/button/menu/title.png", xalign = 0.5, yalign = 0.5)
    #     add "gui/button/menu/title_hover.png" at button_fadeinout
    #     hover_sound "audio/click/hover4.wav"
    #     activate_sound "audio/click/decide.wav"
    #     action ShowMenu("main_menu")
    #     #action [ShowMenu("main_menu"), Play(channel='music',  file='audio/music/忧伤.ogg')]


    #返回
    button pos (1640, 967):
        background Image("gui/button/menu/iback.png", xalign = 0.5, yalign = 0.5)
        add "gui/button/menu/ibackH.png" at button_fadeinout
        hover_sound "audio/click/hover5.wav"
        activate_sound "audio/click/decide.wav"
        action Return()

    #全屏
    imagebutton:
        pos (482, 316)
        idle "gui/button/menu/fullScreen.png"
        selected_hover "gui/button/menu/fullScreen_check.png"
        selected_idle "gui/button/menu/fullScreen_check.png"
        hover "gui/button/menu/fullScreen_check.png"
        hover_sound "audio/click/hover1.wav"
        activate_sound "audio/click/decide.wav"
        action Preference("display", "fullscreen")

    #窗口
    imagebutton:
        pos (482, 447)
        idle "gui/button/menu/windowed.png"
        selected_hover "gui/button/menu/windowed_check.png"
        selected_idle "gui/button/menu/windowed_check.png"
        hover "gui/button/menu/windowed_check.png"
        hover_sound "audio/click/hover2.wav"
        activate_sound "audio/click/cancel3.wav"
        action Preference("display", "window")


    #所有文字
    imagebutton:
        pos (482, 681)
        idle "gui/button/menu/allText.png"
        selected_hover "gui/button/menu/allText_check.png"
        selected_idle "gui/button/menu/allText_check.png"
        hover "gui/button/menu/allText_check.png"
        hover_sound "audio/click/hover3.wav"
        activate_sound "audio/click/decide.wav"
        action Preference("skip", "all")

    #已读文字
    imagebutton:
        pos (482, 812)
        idle "gui/button/menu/readText.png"
        selected_hover "gui/button/menu/readText_check.png"
        selected_idle "gui/button/menu/readText_check.png"
        hover "gui/button/menu/readText_check.png"
        hover_sound "audio/click/hover7.wav"
        activate_sound "audio/click/cancel3.wav"
        action Preference("skip", "seen")

    #音乐音量
    bar pos (1304, 260) value Preference("music volume") style "pref_slider"
    #文本速度
    bar pos (1304, 727) value Preference("text speed") style "pref_slider"
    #音效音量
    bar pos (1304, 374) value Preference("sound volume") style "pref_slider"
    #自动速度
    # bar pos (1219, 628) value Preference("auto-forward time") True style "pref_slider"
    bar value Preference("auto-forward time") pos (1304, 843) bar_invert True style "pref_slider"
    #语音音量
    bar pos (1304, 489) value Preference("voice volume") style "pref_slider"



    # frame:
    #     style "game_menu_outer_frame"

    #     hbox:

    #         ## 导航部分的预留空间。
    #         frame:
    #             style "game_menu_navigation_frame"

    #         frame:
    #             style "game_menu_content_frame"

    #             if scroll == "viewport":

    #                 viewport:
    #                     yinitial yinitial
    #                     scrollbars "vertical"
    #                     mousewheel True
    #                     draggable True
    #                     pagekeys True

    #                     side_yfill True

    #                     vbox:
    #                         transclude

    #             elif scroll == "vpgrid":

    #                 vpgrid:
    #                     cols 1
    #                     yinitial yinitial

    #                     scrollbars "vertical"
    #                     mousewheel True
    #                     draggable True
    #                     pagekeys True

    #                     side_yfill True

    #                     transclude

    #             else:

    #                 transclude

    # use navigation

    # textbutton _("返回"):
    #     style "return_button"

    #     action Return()

    # label title

    # if main_menu:
    #     key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 45
    top_padding 180

    background "gui/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin 60
    right_margin 30
    top_margin 15

style game_menu_viewport:
    xsize 1380

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    size gui.title_text_size
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45
