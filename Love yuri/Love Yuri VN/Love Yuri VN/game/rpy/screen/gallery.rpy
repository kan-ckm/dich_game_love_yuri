screen gallery():
    tag menu

    add "gui/bg.png"
    add "gui/ALBUMx.png" pos(58,31)

    #返回
    button pos (1640, 967):
        background Image("gui/button/menu/iback.png", xalign = 0.5, yalign = 0.5)
        add "gui/button/menu/ibackH.png" at button_fadeinout
        hover_sound "audio/click/hover5.wav"
        activate_sound "audio/click/decide.wav"
        action ShowMenu("main_menu")

    imagebutton pos (495,252):
        anchor (0,0)
        idle "gui/button/gallery/left.png"
        hover "gui/button/gallery/left.png"
        activate_sound "audio/click/decide.wav"
        action ShowMenu("gallery2")

    imagebutton pos (1478,735):
        anchor (0,0)
        idle "gui/button/gallery/right.png"
        hover "gui/button/gallery/right.png"
        activate_sound "audio/click/decide.wav"
        action ShowMenu("gallery2")

    # add g.make_button(name="CG01_1", unlocked="images/cg/CG01_1.png", locked="gui/button/saveload/lock-Nromal.png", hover_border=None, idle_border=None, xalign=0.5, yalign=0.5)
    # add g.make_button("CG01_1", "cg 01thumb", xalign=0.5, yalign=0.5)

    add g.make_button(name="CG01_01", unlocked="thumb 01", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb 01Bright", idle_border=None, align=(0,0),pos=(633,193))

    add g.make_button(name="CG02_01", unlocked="thumb 02", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb 02Bright", idle_border=None, align=(0,0),pos=(1022,193))

    add g.make_button(name="CG03_01", unlocked="thumb 03", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb 03Bright", idle_border=None, align=(0,0),pos=(1411,193))

    add g.make_button(name="CG04_01", unlocked="thumb 04", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb 04Bright", idle_border=None, align=(0,0),pos=(245,432))

    add g.make_button(name="CG05_01", unlocked="thumb 05", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb 05Bright", idle_border=None, align=(0,0),pos=(633,432))

    add g.make_button(name="CG06_01", unlocked="thumb 06", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb 06Bright", idle_border=None, align=(0,0),pos=(1022,432))

    add g.make_button(name="sd01", unlocked="thumb sd01", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb sd01Bright", idle_border=None, align=(0,0),pos=(1411,432))

    add g.make_button(name="sd02", unlocked="thumb sd02", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb sd02Bright", idle_border=None, align=(0,0),pos=(245,671))

    add g.make_button(name="sd03", unlocked="thumb sd03", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb sd03Bright", idle_border=None, align=(0,0),pos=(633,671))

    add g.make_button(name="sd04", unlocked="thumb sd04", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb sd04Bright", idle_border=None, align=(0,0),pos=(1022,671))


screen gallery2():

    tag menu

    add "gui/bg.png"
    add "gui/ALBUMx.png" pos(58,31)

    #返回
    button pos (1640, 967):
        background Image("gui/button/menu/iback.png", xalign = 0.5, yalign = 0.5)
        add "gui/button/menu/ibackH.png" at button_fadeinout
        hover_sound "audio/click/hover5.wav"
        activate_sound "audio/click/decide.wav"
        action ShowMenu("main_menu")

    imagebutton pos (495,252):
        anchor (0,0)
        idle "gui/button/gallery/left.png"
        hover "gui/button/gallery/left.png"
        activate_sound "audio/click/decide.wav"
        action ShowMenu("gallery")

    imagebutton pos (1478,735):
        anchor (0,0)
        idle "gui/button/gallery/right.png"
        hover "gui/button/gallery/right.png"
        activate_sound "audio/click/decide.wav"
        action ShowMenu("gallery")

    add g.make_button(name="sd05", unlocked="thumb sd05", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb sd05Bright", idle_border=None, align=(0,0),pos=(633,193))

    add g.make_button(name="sd06", unlocked="thumb sd06", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb sd06Bright", idle_border=None, align=(0,0),pos=(1022,193))

    add g.make_button(name="sd07", unlocked="thumb sd07", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb sd07Bright", idle_border=None, align=(0,0),pos=(1411,193))

    add g.make_button(name="sd08", unlocked="thumb sd08", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb sd08Bright", idle_border=None, align=(0,0),pos=(245,432))

    add g.make_button(name="sd09", unlocked="thumb sd09", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb sd09Bright", idle_border=None, align=(0,0),pos=(633,432))

    add g.make_button(name="sd10", unlocked="thumb sd10", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb sd10Bright", idle_border=None, align=(0,0),pos=(1022,432))

    add g.make_button(name="sd11", unlocked="thumb sd11", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb sd11Bright", idle_border=None, align=(0,0),pos=(1411,432))

    add g.make_button(name="sd12", unlocked="thumb sd12", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb sd12Bright", idle_border=None, align=(0,0),pos=(245,671))

    add g.make_button(name="sd13", unlocked="thumb sd13", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb sd13Bright", idle_border=None, align=(0,0),pos=(633,671))

    add g.make_button(name="sd14", unlocked="thumb sd14", locked="gui/button/gallery/lock-Normal.png", hover_border="thumb sd14Bright", idle_border=None, align=(0,0),pos=(1022,671))
