# ## 确认界面 ########################################################################
# ##
# ## 当 Ren'Py 需要询问玩家有关确定或取消的问题时，会调用确认界面。
# ##

screen confirm(message, yes_action, no_action):

    ## 显示此界面时，确保其他界面无法输入。
    modal True

    zorder 200

    style_prefix "confirm"

    add "gui/overlay/confirm_idle.png"

    fixed:

        label _(message):
            text_size 32
            text_color '000000'
            text_font "font/站酷仓耳渔阳体-W03.ttf"
            align (0.5, 0.5)
            pos (960, 432)

        hbox:
            pos (756, 557)
            spacing 21

            button :
                background Image("gui/button/yes.png", xalign = 0.5, yalign = 0.5)
                add "gui/button/yes_hover.png" at button_fadeinout
                action yes_action
                hover_sound hover_musics6
                activate_sound "audio/click/cancel1.wav"

            button:
                background Image("gui/button/no.png", xalign = 0.5, yalign = 0.5)
                add "gui/button/no_hover.png" at button_fadeinout
                action no_action
                hover_sound hover_musics7
                activate_sound "audio/click/decide.wav"

    ## 右键点击退出并答复“no”（取消）。
    key "game_menu" action no_action

style confirm_prompt is gui_prompt
