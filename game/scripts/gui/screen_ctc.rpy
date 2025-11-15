screen ctc(arg=None):
    zorder 100
    text "▸" at ctc_blink:
        align (0.5, 1.0)
        xoffset gui.dialogue_width * 0.5 - 26
        size 48
        font gui.default_font

transform ctc_blink:
    alpha 0.0
    block:
        linear .5 alpha 1.0
        pause .8
        linear .5 alpha 0.0
        pause .2
        repeat
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
