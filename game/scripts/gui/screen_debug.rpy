define screen_debug_chars = [
    ('Violent', 'noah_violent'),
    ('Corrupt', 'noah_corrupt'),
    ('Good', 'noah_good'),
    ('Kills', 'noah_kills'),
    ('Women', 'noah_women'),
    ('[sophie_name] sex', 'noah_sophie_sex'),
    ('[sophie_name] Violent', 'sophie_violent'),
    ('[sophie_name] Corrupt', 'sophie_corrupt'),
    ('[sophie_name] Good', 'sophie_good')
]

define screen_debug_vars = [
    ('day01corrupt', _('Day 1 - Zarja gave you a blowjob:')),
    ('day0102good', _('Day 1 - You did not kill the intruder:')),
    ('day0103good', _('Day 1 - You let Zarja eat without anything in return:')),
    ('day0201good', _('Day 2 - You did not kill the attacker:')),
    ('day0202good', _('Day 2 - Accepted sex from Zarja:')),
    ('day0301good', _('Day 3 - Defended Zarja:')),
    ('day0302sophie', _('Day 3 - Chose [sophie_name] to live:')),
    ('day0302zarja', _('Day 3 - Chose Zarja to live:')),
    ('day0303good', _('Day 3 - You let Zarja eat without anything in return:')),
    ('ep04underwear', _('Day 4 - You did not ask [sophie_name] to cover up:')),
    ('ep04kill', _('Day 4 - You killed the guard:')),
    ('ep04NoahEkaterina', _('Day 4 - You agreed to have sex with Ekaterina:')),
    ('ep04kiss', _('Day 4 - [sophie_name] and Zarja kissed:')),
    ('ep04ZarjaRomance', _('Day 4 - You declared Zarja a part of the group:')),
    ('ep04NoahSophieprotect', _('Day 4 - You said fighting is only for self defense:')),
    ('ep04NoahZarjasex', _('Day 4 - You had sex with Zarja:')),
    ('ep05kissquestion', _('Day 5 - You asked [sophie_name] about the kiss:')),
    ('ep06_sophie_kill', _('Day 6 - [sophie_name] killed the woman:')),
    ('ep06_sex', _('Day 6 - You had sex with the woman:')),
    ('ep07_truth', _('Day 7 - [sophie_name] told the truth:')),
    ('ep07_peek', _('Day 7 - You peeked at [sophie_name]:')),
    ('ep08_maria', _('Day 8 - You agreed with Maria:')),
    ('ep08_blowjob', _('Day 8 - You let Maria give you a blowjob:')),

]


screen screen_debug():
    zorder 999
    style_prefix "screen_debug"

    default screen_open = False

    vbox style "empty":
        frame:
            ysize 48
            xfill True
            background "#000d"
            padding (26,7)

            hbox style "empty":
                xalign 0.5
                spacing 40
                for char_name, char_points in screen_debug_chars:
                    hbox style "empty":
                        text char_name size 26 color gui.text_color outlines [ (2, "#0009", 1, 1) ]
                        text "[%s]" % char_points size 26 color gui.my_accent_color outlines [ (2, "#0009", 1, 1) ]

            textbutton "Debug" style "empty":
                text_style "screen_debug_button_text2"
                text_size 26
                action ToggleScreenVariable('screen_open')

        if screen_open:
            frame:
                xfill True
                yfill True

                imagebutton idle "#000d" xfill True yfill True action ToggleScreenVariable('screen_open')

                hbox:
                    align (0.5, 0.25)
                    vbox:
                        xsize 533
                        label _("Points")
                        vbox:
                            spacing 24
                            for char_name, char_points in screen_debug_chars:
                                hbox:
                                    spacing 24
                                    text char_name
                                    hbox:
                                        spacing 8
                                        textbutton "<" action SetVariable(char_points, eval(char_points) - 1)
                                        text "[%s]" % char_points color gui.hover_color
                                        textbutton ">" action SetVariable(char_points, eval(char_points) + 1)

                    vbox:
                        xsize 1000
                        label _("Variables")
                        viewport:
                            draggable True
                            mousewheel True
                            scrollbars "vertical"
                            ymaximum 1252
                            has vbox
                            spacing 18
                            for var_name, var_desc in screen_debug_vars:
                                hbox:
                                    spacing 18
                                    text var_desc













                                    textbutton "%s" % eval(var_name) text_style "screen_debug_button_text2" action ToggleVariable(var_name)

style screen_debug_frame is empty

style screen_debug_hbox:
    spacing 100

style screen_debug_vbox:
    spacing 18

style screen_debug_button is empty

style screen_debug_button_text is button_text:
    size gui.text_size
    idle_color gui.hover_color
    hover_color gui.selected_color
    selected_hover_color gui.selected_color
    padding (0, 0)
    margin (0, 0)

style screen_debug_button_text2 is button_text:
    size gui.text_size
    idle_color gui.my_accent_color
    hover_color gui.selected_color
    selected_hover_color gui.selected_color
    padding (0, 0)
    margin (0, 0)
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
