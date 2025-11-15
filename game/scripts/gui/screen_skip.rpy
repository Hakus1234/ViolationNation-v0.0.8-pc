init offset = -1








screen skip_indicator():

    zorder 100
    style_prefix "skip"

    hbox:
        spacing 9
        text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
        text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
        text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"



transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat



style skip_hbox is empty
style skip_hbox:
    align (0.015, 0.01)

style skip_text is gui_text
style skip_text:
    size gui.name_text_size

style skip_triangle is skip_text
style skip_triangle:


    font "DejaVuSans.ttf"
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
