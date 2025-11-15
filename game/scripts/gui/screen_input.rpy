init offset = -1











screen input(prompt):
    style_prefix "input"

    window:
        background Transform('gradient_textbox', alpha=persistent.say_window_alpha)
        has vbox
        hbox:
            text prompt style "input_prompt" kerning persistent.say_dialogue_kerning
            input id "input" kerning persistent.say_dialogue_kerning color gui.hover_color

style input_vbox:
    xalign gui.dialogue_text_xalign
    xsize gui.dialogue_width

style input_window:
    yalign gui.input_yalign

style input_prompt is default:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")
    outlines [ (2, "#0009", 1, 1) ]

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width
    outlines [ (2, "#0009", 1, 1) ]
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
