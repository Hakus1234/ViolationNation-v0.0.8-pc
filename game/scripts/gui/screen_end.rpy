screen screen_center_text(txt):
    style_prefix "screen_end"
    add "#0005"

    text _("Save your game before this screen.") yalign 1.0 yoffset -53 color "#aaa"

    vbox:
        text txt


screen screen_end(txt, save_msg=True):
    style_prefix "screen_end"
    add "#0005"

    if save_msg:
        text _("Save your game before this screen.") yalign 1.0 yoffset -53 color "#aaa"

    vbox:
        vbox style "empty":
            xalign 0.5
            spacing 18
            imagebutton:
                xalign 0.5
                idle "gui/subscribestar.webp"
                hover im.MatrixColor("gui/subscribestar.webp", im.matrix.brightness(0.2))
                action OpenURL("https://subscribestar.adult/burstoutgames")
            text "Support us on Subscribestar!"
        text txt

style screen_end_vbox:
    spacing 53
    align (0.5, 0.4)
    xmaximum 2133

style screen_end_text is gui_text:
    outlines [(1, "#000", 0, 0)]
    xalign 0.5
    color "#eee"
    text_align 0.5
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
