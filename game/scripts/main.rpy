image splash = "gui/loading-screen.webp"
image splash_bg = "#dfe797"
image mainmenu = "gui/main_menu.webp"
image white = "#fff"

label splashscreen:
    show text "All characters depicted in this game are above 18 years old, and all events are made-up. Any resemblance to actual persons, living or dead, and/or any actual incidents are purely coincidental." with dissolve
    $ renpy.pause(2)
    hide text with dissolve
    show splash_bg
    show splash at truecenter
    with dissolve
    $ renpy.pause(2)
    hide splash
    hide splash_bg
    show black
    with dissolve
    pause 0.5
    show mainmenu with fast_dissolve
    return

label start:
    scene mainmenu

    if debug_mode:
        python:
            temp = []
            for i in range(8):
                i += 1
                temp += [(_('Chapter') + ' ' + str(i), "%02d" % i)]

            temp = renpy.display_menu(temp, screen="choice2")

        show screen screen_debug

        if temp != 0:
            $ renpy.jump('chapter' + temp)

    jump chapter01

    return

label end(next_time_img=None):
    window hide
    $ Darkpy.disable_skip()
    scene black with slow_dissolve

    if next_time_img is not None:
        show screen screen_center_text(_("Next time on [config.name]...")) with fast_dissolve
        pause
        hide screen screen_center_text with dissolve
        $ renpy.scene()
        $ renpy.show(next_time_img, layer='master')
        $ renpy.with_statement(slow_dissolve)
        pause
        scene black with dissolve

    show screen screen_end(_("Thanks for playing the latest version of [config.name]. It's our passion to make great games and content."), save_msg=next_time_img is None) with dissolve
    pause
    pause
    pause
    $ Darkpy.enable_skip()

    return

label title(num):
    window hide
    $ quick_menu = False
    $ Darkpy.disable_skip()
    scene black with slow_dissolve

    show screen screen_chapter(num)
    $ renpy.pause(3, hard=True)
    pause
    hide screen screen_chapter
    $ renpy.pause(1.5, hard=True)

    $ Darkpy.enable_skip()
    $ quick_menu = True
    return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
