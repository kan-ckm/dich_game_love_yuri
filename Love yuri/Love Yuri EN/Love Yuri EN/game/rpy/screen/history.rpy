style vslider xysize (10, 812) bottom_gutter 15 thumb "gui/slider/vertical_idle_thumb.png" bar_invert True thumb_offset 23 top_gutter 15 xoffset 15

screen history():

    tag menu

    # 不使用预加载
    predict False

    add "gui/bg.png"
    add "gui/history.png" pos(39,31)
    #返回
    button pos (1640, 967):
        background Image("gui/button/no.png", xalign = 0.5, yalign = 0.5)
        add "gui/button/no_hover.png" at button_fadeinout
        hover_sound "audio/click/hover5.wav"
        activate_sound "audio/click/decide.wav"
        action Return()

    #add im.AlphaMask("gui/Bg.png", "gui/Bg.png")


    frame:
        background None
        xpadding 200
        ypadding 200
        xfill True

        vpgrid id "log":

            yinitial 1.0
            cols 1

            # scrollbars "vertical"
            mousewheel True
            draggable True
            pagekeys True

            # vbar value YScrollValue("log") pos(0, 0)

            for h in _history_list:
                window:
                    has fixed:
                        yfit True
                    $ who = h.who
                    if who is not None:
                        text who:
                            # 直接使用history_text，也可以自定义其他样式
                            # style "log_text_style"
                            size 30
                            pos(60,10)
                            xsize 200
                            substitute False
                    $ what = h.what
                    if what is not None:
                        text what:
                            # 直接使用history_text，也可以自定义其他样式
                            # style "log_text_style"
                            size 30
                            pos(250,10)
                            xsize 1250
                            substitute False

                    if h.voice.filename:
                        imagebutton:
                            pos(20,20)
                            idle "gui/button/vocal.png"
                            hover "gui/button/vocal.png"
                            action Play('voice', h.voice.filename)

    vbar style "vslider" pos (1750,200) xysize(20,650) value YScrollValue("log")
