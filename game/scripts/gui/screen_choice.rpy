init offset = -1









screen choice(items):
    style_prefix "choice"
    vbox:
        for i in items:
            $ caption = i.caption
            if persistent.walkthrough_mode:
                $ hint_text = ""

                $ positive = i.kwargs.get('p', '')
                if positive:
                    if hint_text:
                        $ hint_text += " | "
                    $ hint_text += "{color=#00FF00}" + positive + "{/color}"

                $ positive = i.kwargs.get('p2', '')
                if positive:
                    if hint_text:
                        $ hint_text += " | "
                    $ hint_text += "{color=#00FF00}" + positive + "{/color}"

                $ negative = i.kwargs.get('n', '')
                if negative:
                    if hint_text:
                        $ hint_text += " | "
                    $ hint_text += "{color=#FF0000}" + negative + "{/color}"

                $ negative = i.kwargs.get('n2', '')
                if negative:
                    if hint_text:
                        $ hint_text += " | "
                    $ hint_text += "{color=#FF0000}" + negative + "{/color}"

                $ variable = i.kwargs.get('wt', '')
                if variable:
                    if hint_text:
                        $ hint_text += " + "
                    $ hint_text += "{color=#00FFFF}" + variable + "{/color}"

                if hint_text:
                    $ caption += "\n{size=18}" + hint_text + "{/size}"


            textbutton caption:
                idle_background Transform(gui.roundedbox, alpha=persistent.say_window_alpha)
                action i.action

screen choice2(items):
    style_prefix "choice2"
    vbox:
        for r in range(0, len(items), 4):
            hbox:
                for i in range(r, r+4):
                    if len(items) > i:
                        textbutton items[i].caption:
                            idle_background Transform(gui.roundedbox, alpha=persistent.say_window_alpha)
                            action items[i].action




define config.narrator_menu = True


style choice_vbox is vbox:
    xalign 0.5
    ypos 0.95
    yanchor 1.0
    spacing gui.choice_spacing

style choice2_vbox is vbox:
    xalign 0.5
    yalign 0.875
    spacing gui.choice_spacing

style choice2_hbox is hbox:
    xalign 0.5
    spacing gui.choice_spacing

style choice_button is button:
    properties gui.button_properties("choice_button")
    hover_background 'gradient_main'

style choice_button:
    variant "touch"
    idle_background 'gradient_main'

style choice2_button:
    padding (106, 13)
    hover_background 'gradient_main'

style choice2_button:
    variant "touch"
    idle_background 'gradient_main'

style choice_button_text is button_text:
    properties gui.button_text_properties("choice_button")
    outlines [ (2, "#0009", 1, 1) ]

style choice2_button_text is button_text:
    properties gui.button_text_properties("choice_button")
    outlines [ (2, "#0009", 1, 1) ]
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
