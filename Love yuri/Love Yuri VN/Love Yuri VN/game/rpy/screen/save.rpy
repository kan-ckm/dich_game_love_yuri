define config.save_directory = "game\saves\yurisaves"

screen save():

    tag menu

    add "gui/bg.png"
    add "gui/SAVEx.png" pos(42,29)
    #返回
    button pos (1640, 967):
        background Image("gui/button/menu/iback.png", xalign = 0.5, yalign = 0.5)
        add "gui/button/menu/ibackH.png" at button_fadeinout
        hover_sound "audio/click/hover5.wav"
        activate_sound "audio/click/decide.wav"
        action Return()

    #slot1
    imagebutton:
        pos (400,320)
        anchor (0.5,0.5)
        idle  FileScreenshot(1, empty = "gui/button/saveload/lock-Nromal.png")
        hover FileScreenshot(1, empty = "gui/button/saveload/lock-Touch.png")
        at saveslot_tint
        action FileSave(1)

    imagebutton pos (550,190):
        anchor (0,0)
        idle "gui/button/dialog/Hide-Normal.png"
        hover "gui/button/dialog/Hide-Touch.png"
        action FileDelete(1, confirm=True, page=None)

    #slot2
    imagebutton:
        pos (950,320)
        anchor (0.5,0.5)
        idle  FileScreenshot(2, empty = "gui/button/saveload/lock-Nromal.png")
        hover FileScreenshot(2, empty = "gui/button/saveload/lock-Touch.png")
        at saveslot_tint
        action FileSave(2)

    imagebutton pos (1100,190):
        anchor (0,0)
        idle "gui/button/dialog/Hide-Normal.png"
        hover "gui/button/dialog/Hide-Touch.png"
        action FileDelete(2, confirm=True, page=None)

    #slot3
    imagebutton:
        pos (1450,320)
        anchor (0.5,0.5)
        idle  FileScreenshot(3, empty = "gui/button/saveload/lock-Nromal.png")
        hover FileScreenshot(3, empty = "gui/button/saveload/lock-Touch.png")
        at saveslot_tint
        action FileSave(3)

    imagebutton pos (1600,190):
        anchor (0,0)
        idle "gui/button/dialog/Hide-Normal.png"
        hover "gui/button/dialog/Hide-Touch.png"
        action FileDelete(3, confirm=True, page=None)

    #slot4
    imagebutton:
        pos (400,570)
        anchor (0.5,0.5)
        idle  FileScreenshot(4, empty = "gui/button/saveload/lock-Nromal.png")
        hover FileScreenshot(4, empty = "gui/button/saveload/lock-Touch.png")
        at saveslot_tint
        action FileSave(4)

    imagebutton pos (550,440):
        anchor (0,0)
        idle "gui/button/dialog/Hide-Normal.png"
        hover "gui/button/dialog/Hide-Touch.png"
        action FileDelete(4, confirm=True, page=None)

    # slot5
    imagebutton:
        pos (950,570)
        anchor (0.5,0.5)
        idle  FileScreenshot(5, empty = "gui/button/saveload/lock-Nromal.png")
        hover FileScreenshot(5, empty = "gui/button/saveload/lock-Touch.png")
        at saveslot_tint
        action FileSave(5)

    imagebutton pos (1100,440):
        anchor (0,0)
        idle "gui/button/dialog/Hide-Normal.png"
        hover "gui/button/dialog/Hide-Touch.png"
        action FileDelete(5, confirm=True, page=None)

    #slot6
    imagebutton:
        pos(1450,570)
        anchor (0.5,0.5)
        idle  FileScreenshot(6, empty = "gui/button/saveload/lock-Nromal.png")
        hover FileScreenshot(6, empty = "gui/button/saveload/lock-Touch.png")
        at saveslot_tint
        action FileSave(6)

    imagebutton pos (1600,440):
        anchor (0,0)
        idle "gui/button/dialog/Hide-Normal.png"
        hover "gui/button/dialog/Hide-Touch.png"
        action FileDelete(6, confirm=True, page=None)

    #slot7
    imagebutton:
        pos (400,820)
        anchor (0.5,0.5)
        idle  FileScreenshot(7, empty = "gui/button/saveload/lock-Nromal.png")
        hover FileScreenshot(7, empty = "gui/button/saveload/lock-Touch.png")
        at saveslot_tint
        action FileSave(7)

    imagebutton pos (550,690):
        anchor (0,0)
        idle "gui/button/dialog/Hide-Normal.png"
        hover "gui/button/dialog/Hide-Touch.png"
        action FileDelete(7, confirm=True, page=None)

    #slot8
    imagebutton:
        pos (950,820)
        anchor (0.5,0.5)
        idle  FileScreenshot(8, empty = "gui/button/saveload/lock-Nromal.png")
        hover FileScreenshot(8, empty = "gui/button/saveload/lock-Touch.png")
        at saveslot_tint
        action FileSave(8)

    imagebutton pos (1100,690):
        anchor (0,0)
        idle "gui/button/dialog/Hide-Normal.png"
        hover "gui/button/dialog/Hide-Touch.png"
        action FileDelete(8, confirm=True, page=None)

    #slot9
    imagebutton:
        pos (1450,820)
        anchor (0.5,0.5)
        idle  FileScreenshot(9, empty = "gui/button/saveload/lock-Nromal.png")
        hover FileScreenshot(9, empty = "gui/button/saveload/lock-Touch.png")
        at saveslot_tint
        action FileSave(9)

    imagebutton pos (1600,690):
        anchor (0,0)
        idle "gui/button/dialog/Hide-Normal.png"
        hover "gui/button/dialog/Hide-Touch.png"
        action FileDelete(9, confirm=True, page=None)
