## 标题菜单界面 ######################################################################
##
## 用于在 Ren'Py 启动时显示标题菜单。
image BG = Movie(play="movie/Bg.webm")
screen main_menu():

    ## 此语句可确保替换掉任何其他菜单界面。
    tag menu
    #主视图
    add "BG"
    #add "gui/overlay/Bg.png" pos(0,0)
    add "gui/overlay/tlogo.png" pos(640,0)
    add "gui/overlay/miniLogo.png" pos(1524,942)
    add "gui/overlay/light.png" pos(0,0)

    #start
    button pos (820, 709):
        background Image("gui/overlay/start.png", xalign = 0.5, yalign = 0.5)
        add "gui/overlay/startH.png" at button_fadeinout
        hover_sound hover_musics1
        activate_sound "audio/click/activate.wav"
        action Start()

    #load
    button pos (820,781):
        background Image("gui/overlay/load.png", xalign = 0.5, yalign = 0.5)
        add "gui/overlay/loadH.png" at button_fadeinout
        hover_sound hover_musics2
        activate_sound "audio/click/activate.wav"
        action ShowMenu("load")

    #album
    button pos (820,852):
        background Image("gui/overlay/album.png", xalign = 0.5, yalign = 0.5)
        add "gui/overlay/albumH.png" at button_fadeinout
        hover_sound hover_musics3
        activate_sound "audio/click/activate.wav"
        action ShowMenu("gallery")

    #system
    button pos (820,924):
        background Image("gui/overlay/system.png", xalign = 0.5, yalign = 0.5)
        add "gui/overlay/systemH.png" at button_fadeinout
        hover_sound hover_musics4
        activate_sound "audio/click/activate.wav"
        action ShowMenu("preferences")

    #exit
    if renpy.variant("pc"):
        ## “退出”按钮在 iOS 上被禁止设置，在安卓和网页上也不是必需的。
        button pos (820, 995):
            background Image("gui/overlay/exit.png", xalign = 0.5, yalign = 0.5)
            add "gui/overlay/exitH.png" at button_fadeinout
            hover_sound hover_musics4
            activate_sound "audio/click/activate.wav"
            action Quit(confirm=not main_menu)
