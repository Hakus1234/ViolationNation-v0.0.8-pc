init offset = -1










screen game_menu(title, scroll=None, yinitial=0.0, cols=1, spacing=0):
    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background

    frame style "game_menu_outer_frame":
        has hbox
        frame style "game_menu_content_frame":


            if scroll == "viewport":
                viewport:
                    xalign 0.5
                    xfill False
                    yinitial yinitial
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    pagekeys True

                    side_yfill True

                    has vbox
                    xfill True
                    null height 60
                    transclude
                    null height 60
            elif scroll == "vpgrid":
                vpgrid:
                    xalign 0.5
                    cols cols
                    yinitial yinitial

                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    pagekeys True

                    spacing spacing

                    side_yfill True

                    ymargin 40

                    transclude
            else:
                vbox:
                    xfill True
                    yfill True
                    null height 40
                    transclude
                    null height 40

    use navigation

    textbutton "X" style "return_button" action Return()

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty:
    xpadding 100
    top_padding 100
    bottom_padding 40

style game_menu_content_frame is empty:
    background "gradient_main"
    xfill True
    yfill True
    ypadding 1

style game_menu_viewport is gui_viewport:
    xsize 1670

style game_menu_scrollbar is gui_vscrollbar
style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side
style game_menu_side is gui_side:
    spacing 15










style return_button is navigation_button:
    align (1.0, 0.0)
    xanchor 0.5
    offset (-50, 12)


    xpadding 20


    hover_xpadding 24

style return_button_text is navigation_button_text
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
