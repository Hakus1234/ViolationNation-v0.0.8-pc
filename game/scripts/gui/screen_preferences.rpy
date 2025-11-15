init offset = -1








init python:
    def delete_saved_games(notify=True):
        for i in renpy.list_slots():
            renpy.unlink_save(i)
        if notify:
            renpy.notify(_("Saved games deleted"))
        return

    def clear_all_data():
        renpy.show_screen("main_menu")
        delete_saved_games(notify=False)
        persistent._clear(progress=True)
        Quit(confirm=False)()
        return

    def rename(character, name):
        renpy.retain_after_load()
        globals()[character] = name
        
        global char_name
        char_name = None

    def _clamp(value, min_value, max_value):
        return max(min_value, min(value, max_value))

    def ensure_dialogue_font_size():
        min_size = 24
        max_size = 48
        default_size = gui.text_size
        if not hasattr(persistent, "say_dialogue_font_size") or persistent.say_dialogue_font_size is None:
            persistent.say_dialogue_font_size = default_size
        value = persistent.say_dialogue_font_size
        if not isinstance(value, (int, float)):
            try:
                value = float(value)
            except (TypeError, ValueError):
                value = default_size
        value = int(round(value))
        value = _clamp(value, min_size, max_size)
        persistent.say_dialogue_font_size = value
        style.say_dialogue.size = value

    def change_dialogue_font_size(delta):
        ensure_dialogue_font_size()
        new_size = _clamp(persistent.say_dialogue_font_size + delta, 24, 48)
        if new_size != persistent.say_dialogue_font_size:
            persistent.say_dialogue_font_size = new_size
            style.say_dialogue.size = new_size
            renpy.restart_interaction()

    if ensure_dialogue_font_size not in config.after_load_callbacks:
        config.after_load_callbacks.append(ensure_dialogue_font_size)

    ensure_dialogue_font_size()

default char_name = None

screen screen_char_name(txt, character):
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

            label txt style "confirm_prompt"

            input:
                value VariableInputValue('char_name')
                length 30
                xalign 0.5

            hbox:
                xalign 0.5
                textbutton _("Yes") action Function(rename, character=character, name=char_name), Hide("screen_char_name")
                textbutton _("No") action Hide("screen_char_name")


    key "game_menu" action Hide("screen_char_name")
    key "K_RETURN" action Function(rename, character=character, name=char_name), Hide("screen_char_name")

define preferences_lorem_ipsum = "Lorem ipsum dolor sit amet. Ea assumenda corrupti ea itaque enim qui illo labore et maiores cumque! Et dolor recusandae ut dignissimos delectus et temporibus nihil non dolores facilis sed possimus voluptatem."

screen preferences():
    tag menu
    style_prefix "screen_preferences"

    use game_menu(_("Settings"), scroll="viewport"):
        vbox style "screen_preferences_vbox_main":
            if not main_menu:
                vbox:
                    frame style "screen_preferences_header_frame":
                        has hbox style "screen_preferences_header_hbox"
                        label _("CHARACTER NAMES")
                        frame style "screen_preferences_header_line"
                    side "l r":
                        text _("My name is")
                        textbutton "[mc_name]" action SetVariable('char_name', mc_name), Show("screen_char_name", txt=_("My name is"), character="mc_name")
                    side "l r":
                        text _("My [stepdaughter_var] is")
                        textbutton "[sophie_name]" action SetVariable('char_name', sophie_name), Show("screen_char_name", txt=_("My [stepdaughter_var] is"), character="sophie_name")
                    side "l r":
                        text _("My ex-wife is")
                        textbutton "[piper_name]" action SetVariable('char_name', piper_name), Show("screen_char_name", txt=_("My ex-wife is"), character="piper_name")

                    label _("Language")
                    hbox:
                        spacing 10
                        textbutton "English" action Language(None)
                        for lang in renpy.known_languages():
                            textbutton lang.capitalize() action Language(lang)

            vbox:
                if renpy.variant("pc") or renpy.variant("web"):
                    frame style "screen_preferences_header_frame":
                        has hbox style "screen_preferences_header_hbox"
                        label _("DISPLAY")
                        frame style "screen_preferences_header_line"
                    side "l r":
                        text _("Display mode")
                        hbox:
                            textbutton _("Window") action SelectedIf(SetVariable("preferences.fullscreen", False)), Preference("display", "window")
                            textbutton _("Fullscreen") action Preference("display", "fullscreen")

            if len(game_languages) > 0:
                vbox:
                    frame style "screen_preferences_header_frame":
                        has hbox style "screen_preferences_header_hbox"
                        label _("LANGUAGE")
                        frame style "screen_preferences_header_line"
                    hbox:
                        box_wrap True
                        textbutton "English" action Language(None)
                        for lang in game_languages:
                            textbutton lang.capitalize() action Language(lang)

            vbox:
                frame style "screen_preferences_header_frame":
                    has hbox style "screen_preferences_header_hbox"
                    label _("GAMEPLAY")
                    frame style "screen_preferences_header_line"
                side "l r":

                    text _("Skip")
                    hbox:
                        textbutton _("Unseen Text") action Preference("skip", "toggle")
                        textbutton _("After Choices") action Preference("after choices", "toggle")
                        textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle"))

                side "l r":

                    text _("Rollback Side")
                    hbox:
                        textbutton _("Disable") action Preference("rollback side", "disable")
                        textbutton _("Left") action Preference("rollback side", "left")
                        textbutton _("Right") action Preference("rollback side", "right")

                vbox style "screen_preferences_vbox":
                    style_prefix "slider"
                    box_wrap True
                    side "l r":
                        text _("Text Speed")
                        bar value Preference("text speed") yalign 0.5 xfill True xalign 1.0

                    side "l r":
                        text _("Auto-Forward Time")
                        bar value Preference("auto-forward time") yalign 0.5

                    side "l r":
                        text _("Walkthrough Mode")
                        hbox:
                            textbutton _("On") action [SetField(persistent, "walkthrough_mode", True), Function(renpy.restart_interaction)]
                            textbutton _("Off") action [SetField(persistent, "walkthrough_mode", False), Function(renpy.restart_interaction)]

            vbox style "screen_preferences_vbox":
                style_prefix "slider"
                box_wrap True

                frame style "screen_preferences_header_frame":
                    has hbox style "screen_preferences_header_hbox"
                    label _("AUDIO")
                    frame style "screen_preferences_header_line"

                if config.has_music:
                    side "l r":
                        text _("Music Volume")
                        bar value Preference("music volume") yalign 0.5

                if config.has_sound:
                    side "l r":
                        text _("Sound Volume")
                        bar value Preference("sound volume") yalign 0.5
                        if config.sample_sound:
                            textbutton _("Test") action Play("sound", config.sample_sound)


                if config.has_voice:
                    side "l r":
                        text _("Voice Volume")
                        bar value Preference("voice volume") yalign 0.5
                        if config.sample_voice:
                            textbutton _("Test") action Play("voice", config.sample_voice)

                if config.has_music or config.has_sound or config.has_voice:
                    side "r":
                        textbutton _("Mute All") style "mute_all_button" action Preference("all mute", "toggle")

            vbox style "screen_preferences_vbox":
                frame style "screen_preferences_header_frame":
                    has hbox style "screen_preferences_header_hbox"
                    label _("ACCESSIBILITY")
                    frame style "screen_preferences_header_line"
                side "l r":
                    text _("Dialogue kerning")
                    bar value FieldValue(persistent, 'say_dialogue_kerning', range=5, step=1) yalign 0.5 style "slider_slider"
                side "l r":
                    text _("Dialogue font size")
                    hbox:
                        spacing 10
                        textbutton "-" style "slider_button" action Function(change_dialogue_font_size, -2)
                        text "[persistent.say_dialogue_font_size] pt" style "slider_button_text"
                        textbutton "+" style "slider_button" action Function(change_dialogue_font_size, 2)
                side "l r":
                    text _("Dialogue background")
                    bar value FieldValue(persistent, 'say_window_alpha', range=1.0, step=.2) yalign 0.5 style "slider_slider"
                side "l r":
                    text _("Choice background")
                    bar value FieldValue(persistent, 'choice_window_alpha', range=1.0, step=.2) yalign 0.5 style "slider_slider"
                side "l r":
                    text _("Quick menu alpha")
                    bar value FieldValue(persistent, 'quickmenu_alpha', range=1.0, step=.2) yalign 0.5 style "slider_slider"

                if not renpy.variant('web'):
                    frame:
                        top_margin 40
                        xysize (1400, gui.textbox_height + 100)
                        background gui.textbox
                        frame:
                            align (0.5, 1.0)
                            xysize (1200, gui.textbox_height)
                            padding (26, 10)
                            background Transform('gradient_textbox', alpha=persistent.say_window_alpha)
                            text preferences_lorem_ipsum style "say_dialogue" kerning persistent.say_dialogue_kerning size persistent.say_dialogue_font_size

                        vbox style "quick_vbox":
                            for img, name, action1, action2 in quickmenu_buttons['left'][2:]:
                                imagebutton:
                                    idle Transform("gui/quickmenu/%s_idle.webp" % img, alpha=persistent.quickmenu_alpha)
                                    hover "gui/quickmenu/%s_hover.webp" % img
                                    action NullAction()
                        vbox style "quick_vbox":
                            xoffset -12
                            xalign 1.0
                            for img, name, action1, action2 in quickmenu_buttons['right'][1:]:
                                imagebutton:
                                    idle Transform("gui/quickmenu/%s_idle.webp" % img, alpha=persistent.quickmenu_alpha)
                                    hover "gui/quickmenu/%s_hover.webp" % img
                                    action NullAction()

            vbox:
                frame style "screen_preferences_header_frame":
                    has hbox style "screen_preferences_header_hbox"
                    label _("DATA")
                    frame style "screen_preferences_header_line"
                side "l r":
                    text _("Reset progress")
                    hbox:
                        textbutton _("Clear saved games") action Confirm(_("Are you sure you want to delete your saved games?"), yes=delete_saved_games) text_layout "nobreak"
                        textbutton _("Clear all data") action Confirm(_("You are about to clear all your progress.\nIn order to do that, {color=#f22}the game must close{/color}.\nDo you wish to continue?"), yes=clear_all_data) text_layout "nobreak"

            null height 0


style screen_preferences_header_frame is empty:
    ypadding 12

style screen_preferences_header_hbox:
    spacing 32

style screen_preferences_header_line:
    background "#fff9"
    ysize 2
    yalign 0.5

style screen_preferences_vbox_main:
    xsize 1400
    xalign 0.5
    spacing 140










style mute_all_button is check_button
style mute_all_button_text is check_button_text








style radio_button is gui_button:
    properties gui.button_properties("radio_button")
    foreground "gui/button/radio_[prefix_]foreground.png"

style radio_button_text is gui_button_text:
    properties gui.button_text_properties("radio_button")











style slider_slider is gui_bar:
    xsize 525

style slider_button is gui_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 15

style slider_button_text is gui_button_text:
    yalign 0.5
    properties gui.button_text_properties("slider_button")







style screen_preferences_hbox is hbox:
    spacing 20

style check_vbox is screen_preferences_vbox
style slider_vbox is screen_preferences_vbox
style slider_pref_vbox is screen_preferences_vbox
style screen_preferences_vbox is vbox:
    xfill True
    spacing 0

style slider_side is screen_preferences_side
style screen_preferences_side:
    xfill True

style slider_label_text is screen_preferences_label_text
style screen_preferences_label_text is gui_label_text



style slider_text is screen_preferences_text:
    yalign 0.5


style check_text is slider_text

style screen_preferences_text is gui_text:
    size gui.interface_text_size
    xoffset 40
    yalign 0.5
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
