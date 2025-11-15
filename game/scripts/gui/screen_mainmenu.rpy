init offset = -1







define debug_mode = False

screen main_menu():
    tag menu
    style_prefix "main_menu"

    add gui.main_menu_background

    use navigation(bottom=True)

    text "[config.name!t]" style "main_menu_title" at trans_alpha(0.5, 0.0)

    textbutton "[config.version]" style "main_menu_version_button" action SelectedIf(ToggleVariable('debug_mode'))

style main_menu_frame is empty:
    xsize 420
    yfill True

style main_menu_text is gui_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title is main_menu_text:
    properties gui.text_properties("title")
    align (0.0, 1.0)
    offset (100, -80)
    outlines [ (1, "#fff", 0, 0) ]
    font "fonts/ariblk.ttf"

style main_menu_version_button:
    align (1.0, 1.0)
    offset (-10, -6)

style main_menu_version_button_text is main_menu_text:
    size 16
    color "#ccc"
    outlines [ (1, "#0009", 0, 0) ]
    selected_color gui.hover_color

transform trans_main_menu_title:
    on show:
        alpha 0.0
        ease 0.5 alpha 1.0

transform trans_alpha(t=0.3, t_pause=1.0):
    on show:
        alpha 0
        pause t_pause
        ease t alpha 1.0
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
