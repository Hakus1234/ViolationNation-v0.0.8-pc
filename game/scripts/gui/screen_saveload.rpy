init offset = -1










screen screen_save_name(slot):
    modal True
    zorder 200
    style_prefix "confirm"

    add "#0006"

    frame:
        if renpy.variant('touch'):
            yalign 0.1
        vbox:
            spacing 25
            xsize 650

            label _("Save name:") style "confirm_prompt"

            input:
                value VariableInputValue('save_name')
                length 30
                xalign 0.5

            hbox:
                xalign 0.5
                textbutton _("Yes") action FileAction(slot), Hide("screen_save_name")
                textbutton _("No") action Hide("screen_save_name")


    key "game_menu" action Hide("screen_save_name")
    key "K_RETURN" action FileAction(slot), Hide("screen_save_name")

screen save():
    tag menu
    use file_slots(_("Save"))

screen load():
    tag menu
    use file_slots(_("Load"))

screen file_slots(title):
    default page_name_value = FilePageNameInputValue(pattern=_("Page {}"), auto=_("Automatic saves"), quick=_("Quick saves"))
    use game_menu(title):
        vbox:
            align (0.5, 0.5)
            spacing 42

            order_reverse True


            button style "page_label":
                key_events True
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value


            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"
                align (0.5, 0.5)
                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):
                    $ slot = i + 1
                    button:
                        if renpy.current_screen().screen_name[0] == "load":
                            action FileAction(slot)
                        else:
                            if FileSaveName(slot) is not None and FileSaveName(slot) != '':
                                action SetVariable('save_name', FileSaveName(slot)), Show("screen_save_name", slot=slot)
                            else:
                                action SetVariable('save_name', "Save %s-%d" % (FilePageName(), slot)), Show("screen_save_name", slot=slot)

                        vbox:

                            add FileScreenshot(slot) xalign 0.5

                            text FileTime(slot, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("empty slot")):
                                style "slot_time_text"

                            text FileSaveName(slot):
                                style "slot_name_text"

                            key "save_delete" action FileDelete(slot)


            hbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0

                spacing gui.page_spacing

                textbutton _("<") action FilePagePrevious()

                if config.has_autosave:
                    textbutton _("{#auto_page}A") action FilePage("auto")

                if config.has_quicksave:
                    textbutton _("{#quick_page}Q") action FilePage("quick")


                for page in range(1, 10):
                    textbutton "[page]" action FilePage(page)

                textbutton _(">") action FilePageNext()


style page_label is gui_label:
    xalign 0.5
    xpadding 75
    ypadding 5

style page_label_text is gui_label_text:
    text_align 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button is gui_button:
    properties gui.button_properties("page_button")

style page_button_text is gui_button_text:
    properties gui.button_text_properties("page_button")
    size gui.label_text_size

style slot_button is gui_button:
    properties gui.button_properties("slot_button")


style slot_button_text is gui_button_text:
    properties gui.button_text_properties("slot_button")
    layout "nobreak"

style slot_button_text:
    variant "small"
    size 24
    layout "nobreak"

style slot_time_text is slot_button_text
style slot_name_text is slot_button_text
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
