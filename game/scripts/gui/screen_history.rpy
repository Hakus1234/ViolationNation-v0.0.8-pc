init offset = -1









screen history():
    tag menu


    predict False

    use game_menu(_("History"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0):
        style_prefix "history"
        if not _history_list:
            label _("The dialogue history is empty.")
        else:
            for h in _history_list:
                window:

                    has fixed
                    yfit True

                    if h.who:
                        label h.who:
                            style "history_name"
                            substitute False

                            if "color" in h.who_args:
                                text_color h.who_args["color"]

                    $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                    text what:
                        substitute False
                        size persistent.say_dialogue_font_size



define gui.history_allow_tags = set()

style history_window is empty:
    xysize (2226, gui.history_height)

style history_name is gui_label:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text is gui_label_text:
    min_width gui.history_name_width
    text_align gui.history_name_xalign
    outlines [(2, "#0009", 1, 1)]

style history_text is say_dialogue:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    text_align gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label is gui_label:
    xfill True

style history_label_text is gui_label_text:
    xalign 0.5
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
