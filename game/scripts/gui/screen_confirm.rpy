init offset = -1








screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    style_prefix "confirm"

    add "#0009"

    frame:
        has vbox
        label _(message) style "confirm_prompt"
        hbox:
            textbutton _("Yes") action yes_action
            textbutton _("No") action no_action


    key "game_menu" action no_action


style confirm_frame is gui_frame:
    background 'gradient_main'
    padding gui.confirm_frame_borders.padding
    align (0.5, 0.5)

style confirm_vbox:
    align (0.5, 0.5)
    spacing 60

style confirm_hbox:
    xalign 0.5
    spacing 200

style confirm_prompt is gui_prompt:
    xalign 0.5

style confirm_prompt_text is gui_prompt_text:
    text_align 0.5
    layout "subtitle"

style confirm_button is gui_medium_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text is gui_medium_button_text:
    properties gui.button_text_properties("confirm_button")
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
