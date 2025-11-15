init offset = -1








screen screen_chapter(num):
    style_prefix "screen_chapter"
    vbox at trans_screen_chapter:
        text "Day [num]" style "screen_chapter_text" at trans_screen_chapter_title

screen screen_text(txt):
    style_prefix "screen_chapter"
    vbox at trans_screen_chapter:
        text txt style "screen_chapter_text_ch"

style screen_chapter_vbox:
    align (0.5, 0.4)

style screen_chapter_text is gui_text:
    size 160
    xalign 0.5

style screen_chapter_text:
    variant "small"
    size 240

style screen_chapter_text_ch is screen_chapter_text:
    size 53
    xalign 0.5

style screen_chapter_text_ch:
    variant "small"
    size 80

transform trans_screen_chapter:
    on show:
        alpha 0.0
        linear 0.5 alpha 1.0
    on hide:
        linear 1.0 alpha 0.0

transform trans_screen_chapter_title:
    shader "darkpy.gradient"
    blend "normal"
    u_color_left color_hex_to_float(gui.my_accent_color)
    u_color_right color_hex_to_float(gui.hover_color)
    u_angle grad_angle
    u_mul 1.0
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
