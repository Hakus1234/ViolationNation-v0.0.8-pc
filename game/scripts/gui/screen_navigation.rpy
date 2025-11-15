init offset = -1






screen navigation(bottom=False):
    style_prefix "navigation"

    vbox at trans_subscribestar:
        imagebutton:
            idle "gui/subscribestar.webp"
            hover im.MatrixColor("gui/subscribestar.webp", im.matrix.brightness(0.2))
            hovered SetScreenVariable('icon', 'Subscribestar')
            unhovered SetScreenVariable('icon', None)
            action OpenURL("https://subscribestar.adult/burstoutgames")

        imagebutton:
            idle "gui/discord.webp"
            hover im.MatrixColor("gui/discord.webp", im.matrix.brightness(0.2))
            hovered SetScreenVariable('icon', 'Discord')
            unhovered SetScreenVariable('icon', None)
            action OpenURL("https://discord.gg/sEHzgex")

    hbox:
        if bottom:
            at trans_navigation(-1)
            align (0.0, 1.0)
            offset (60, -12)
        else:
            at trans_navigation

        if main_menu:
            textbutton _("START") action Start()
        else:
            textbutton _("HISTORY") action ShowMenu("history")
            textbutton _("SAVE") action ShowMenu("save")

        textbutton _("LOAD") action ShowMenu("load")
        textbutton _("Language") action ShowMenu("language")
        textbutton _("SETTINGS") action ShowMenu("preferences")




        if _in_replay:
            textbutton _("END REPLAY") action EndReplay(confirm=True)

        textbutton _("ABOUT") action ShowMenu("about")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

            textbutton _("HELP") action ShowMenu("help")

        if not main_menu:
            textbutton _("MAIN MENU") action MainMenu()
        elif renpy.variant("pc"):

            textbutton _("QUIT") action Quit(confirm=not main_menu)


style navigation_vbox:
    offset (18, 20)
    spacing 20

style navigation_hbox:
    align (0.5, 0.0)

    yoffset 12

style navigation_hbox:
    variant "small"
    spacing 28

style navigation_button is gui_button:
    properties gui.button_properties("navigation_button")
    padding (32, 12)
    margin (32, 12)
    hover_padding (40, 16)
    hover_margin (24, 8)
    selected_padding (64, 24)
    selected_margin (0, 0)
    idle_background "gradient_main"
    hover_background "gradient_main"
    selected_background "gradient_main"
    yalign 1.0

style navigation_button:
    variant "small"
    padding (40, 16)
    margin (24, 8)
    hover_padding (40, 16)
    hover_margin (24, 8)
    selected_padding (64, 24)
    selected_margin (0, 0)

style navigation_button_text is gui_button_text:
    properties gui.button_text_properties("navigation_button")
    bold True
    size 22
    color gui.interface_text_color

style navigation_button_text:
    variant "small"
    size 30


transform trans_navigation(mul=1):
    on show:
        yoffset -60 * mul
        ease 0.3 yoffset 10 * mul
        ease 0.1 yoffset 0

transform trans_subscribestar:
    on show:
        xoffset -100
        ease 0.3 xoffset 10
        ease 0.1 xoffset 0
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
