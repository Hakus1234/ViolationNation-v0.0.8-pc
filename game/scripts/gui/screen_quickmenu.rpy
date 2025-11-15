init offset = -1






define quickmenu_buttons = {
    'left': [
        ('hide', 'Hide', [SelectedIf(HideInterface()), SetScreenVariable("tooltip", None)], None),
        ('auto', 'Auto', Preference("auto-forward", "toggle"), None),
        ('skip', 'Skip', Skip(), Skip(fast=True, confirm=True)),
        ('history', 'History', [SelectedIf(ShowMenu('history')), SetScreenVariable("tooltip", None)], None),
        ('back', 'Back', Rollback(), None),
    ],
    'right': [
        ('load', 'Q. Load', [SelectedIf(QuickLoad()), SetScreenVariable("tooltip", None)], None),
        ('save', 'Q. Save', QuickSave(), None),
        ('floppy', 'Save', [SelectedIf(ShowMenu('save')), SetScreenVariable("tooltip", None)], None),
        ('cog', 'Settings', [SelectedIf(ShowMenu('preferences')), SetScreenVariable("tooltip", None)], None),
    ],
}

screen quick_menu():
    zorder 100
    style_prefix "quick"

    default tooltip = None

    if quick_menu:
        if persistent.walkthrough_mode:
            vbox style "empty":
                xalign 1.0
                offset (-10, 6)
                for char_name, char_points in screen_debug_chars:
                    if eval(char_points):
                        hbox style "empty":
                            xalign 1.0
                            text char_name size gui.text_size * 0.8 color gui.text_color outlines [ (3, "#000", 1, 1) ]
                            text "[%s]" % char_points size gui.text_size * 0.8 color '#ee3' outlines [ (3, "#000", 1, 1) ]

        vbox:
            for img, name, action1, action2 in quickmenu_buttons['left']:
                hbox:
                    imagebutton:
                        if renpy.variant('touch'):
                            idle Transform("gui/quickmenu/%s_hover.webp" % img, alpha=persistent.quickmenu_alpha)
                        else:
                            idle Transform("gui/quickmenu/%s_idle.webp" % img, alpha=persistent.quickmenu_alpha)
                            hover "gui/quickmenu/%s_hover.webp" % img
                            selected_idle "gui/quickmenu/%s_hover.webp" % img

                        hovered SetScreenVariable("tooltip", img)
                        unhovered SetScreenVariable("tooltip", None)

                        if action2 is not None:
                            action action1 alternate action2
                        else:
                            action action1

                    if tooltip == img:
                        text name yalign 0.5

        vbox:
            xoffset -24
            xalign 1.0

            for img, name, action1, action2 in quickmenu_buttons['right']:
                hbox:
                    box_reverse True
                    xalign 1.0
                    imagebutton:
                        if renpy.variant('touch'):
                            idle Transform("gui/quickmenu/%s_hover.webp" % img, alpha=persistent.quickmenu_alpha)
                        else:
                            idle Transform("gui/quickmenu/%s_idle.webp" % img, alpha=persistent.quickmenu_alpha)
                            hover "gui/quickmenu/%s_hover.webp" % img
                            selected_idle "gui/quickmenu/%s_hover.webp" % img

                        hovered SetScreenVariable("tooltip", img)
                        unhovered SetScreenVariable("tooltip", None)

                        if action2 is not None:
                            action action1 alternate action2
                        else:
                            action action1

                    if tooltip == img:
                        text name yalign 0.5




init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_hbox:
    spacing 12

style quick_vbox:
    xoffset 12
    yalign 1.0
    yoffset -12
    spacing 30

style quick_vbox:
    variant "small"
    spacing 60
    yoffset -24
    xoffset 24

style quick_text is button_text:
    properties gui.button_text_properties("quick_button")
    color "#fff"
    outlines [ (1, "#0009", 0, 0) ]



screen quick_menu():
    variant "small"
    zorder 100
    style_prefix "quick"

    if quick_menu:
        if persistent.walkthrough_mode:
            vbox style "empty":
                xalign 1.0
                offset (-10, 6)
                for char_name, char_points in screen_debug_chars:
                    if eval(char_points):
                        hbox style "empty":
                            xalign 1.0
                            text char_name size gui.text_size * 0.6 color gui.text_color outlines [ (3, "#000", 1, 1) ]
                            text "[%s]" % char_points size gui.text_size * 0.6 color '#ee3' outlines [ (3, "#000", 1, 1) ]

        vbox:
            for img, name, action1, action2 in quickmenu_buttons['left']:
                imagebutton style "quick_icon_button":
                    if renpy.variant('touch'):
                        idle Frame(Transform("gui/quickmenu/%s_idle.webp" % img, alpha=persistent.quickmenu_alpha))
                        selected_idle Frame(Transform("gui/quickmenu/%s_hover.webp" % img, alpha=persistent.quickmenu_alpha))
                    else:
                        idle Frame(Transform("gui/quickmenu/%s_idle.webp" % img, alpha=persistent.quickmenu_alpha))
                        hover Frame("gui/quickmenu/%s_hover.webp" % img)
                        selected_idle Frame("gui/quickmenu/%s_hover.webp" % img)

                    if action2 is not None:
                        action action1 alternate action2
                    else:
                        action action1

        vbox:
            xoffset -24
            xalign 1.0

            for img, name, action1, action2 in quickmenu_buttons['right']:
                imagebutton style "quick_icon_button":
                    if renpy.variant('touch'):
                        idle Frame(Transform("gui/quickmenu/%s_idle.webp" % img, alpha=persistent.quickmenu_alpha))
                        selected_idle Frame(Transform("gui/quickmenu/%s_hover.webp" % img, alpha=persistent.quickmenu_alpha))
                    else:
                        idle Frame(Transform("gui/quickmenu/%s_idle.webp" % img, alpha=persistent.quickmenu_alpha))
                        hover Frame("gui/quickmenu/%s_hover.webp" % img)
                        selected_idle Frame("gui/quickmenu/%s_hover.webp" % img)

                    if action2 is not None:
                        action action1 alternate action2
                    else:
                        action action1


style quick_icon_button:
    xysize (60, 60)
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
