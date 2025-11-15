init offset = -1














screen say(who, what):
    style_prefix "say"

    window id "window":
        background Transform('gradient_textbox', alpha=persistent.say_window_alpha)
        if who is not None:
            window:
                id "namebox"
                style "namebox"
                text who id "who" kerning persistent.say_dialogue_kerning

        text what id "what" kerning persistent.say_dialogue_kerning size persistent.say_dialogue_font_size




    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0



init python:
    config.character_id_prefixes.append('namebox')


style window is default:
    align (0.5, 1.0)
    xysize (gui.dialogue_width, gui.textbox_height)
    padding (34, 13)

style namebox_label is say_label
style namebox is default:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height
    padding gui.namebox_borders.padding

style say_label is default:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_thought is say_dialogue
style say_dialogue is default:
    properties gui.text_properties("dialogue")
    outlines [(2, "#0009", 1, 1)]
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
