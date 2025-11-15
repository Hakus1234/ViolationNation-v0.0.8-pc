init offset = -1








define credits_music = [
    MusicCredit("Balefire", "Scott Buckley", "https://soundcloud.com/scottbuckley", "cc4"),
    MusicCredit("The Long Dark", "Scott Buckley", "https://soundcloud.com/scottbuckley", "cc4"),
    MusicCredit("Herle Hæmle'heje Vi Haij (Lovely Secrets We Had)", "So I'm An Islander", "https://soimanislander.bandcamp.com", "cc3s"),
    MusicCredit("On The Way", "Enlia", "https://enliamusic.com", "cc3"),
    MusicCredit("Pseudo", "Alexander Nakarada", "https://www.serpentsoundstudios.com", "cc4"),
    MusicCredit("Close your eyes", "Rexlambo", "https://soundcloud.com/rexlambo", "cc3"),
]

init -1 python:
    class MusicCredit:
        def __init__(self, title, artist, artist_link, cc):
            self.title = title
            self.artist = artist
            self.artist_link = artist_link
            
            if cc == "cc3":
                self.cc = "{a=https://creativecommons.org/licenses/by/3.0/}CC BY 3.0{/a}"
            elif cc == "cc3s":
                self.cc = "{a=https://creativecommons.org/licenses/by-sa/3.0/}CC BY-SA 3.0{/a}"
            elif cc == "cc4":
                self.cc = "{a=https://creativecommons.org/licenses/by/4.0/}CC BY 4.0{/a}"
            elif cc == "cc3nd":
                self.cc = "{a=https://creativecommons.org/licenses/by-nd/3.0/}CC BY-ND 3.0{/a}"
            else:
                raise Exception("Unknown MusicCredit cc: " + str(cc))

screen about():
    tag menu
    use game_menu(_("Credits"), scroll="viewport"):
        style_prefix "about"

        vbox style "about_vbox_main":
            vbox style "empty":
                label "[config.name!tu]"
                text "[config.version!t]"

            vbox:
                spacing 213
                vbox:
                    spacing 106
                    hbox style "screen_preferences_header_hbox":
                        label _("DEVELOPERS")
                        frame style "screen_preferences_header_line"
                    hbox:
                        xalign 0.5
                        spacing 213
                        vbox style "about_vbox_devs":
                            text "Wet Avocado Games" xalign 0.5
                            text _("Team Lead/Writer") xalign 0.5
                        vbox style "about_vbox_devs":
                            text "Burst Out Games" xalign 0.5
                            text _("Producer/Co-Writer") xalign 0.5
                        vbox style "about_vbox_devs":
                            text "S. S. Barry" xalign 0.5
                            text _("Lead Artist") xalign 0.5
                        vbox style "about_vbox_devs":
                            text "S. S. Barry" xalign 0.5
                            text _("Programmer") xalign 0.5


                vbox:
                    hbox style "screen_preferences_header_hbox":
                        label _("CREDITS")
                        frame style "screen_preferences_header_line"
                    vbox:
                        spacing 10
                        for item in credits_music:
                            text "- [item.title] by {a=[item.artist_link]}[item.artist]{/a} - [item.cc]"
                        null height 0
                        text _("Additional music used with permission from") + " {a=http://www.youtube.com/@studyworkchillmusic}{font=[gui.interface_text_font]}Study Work Chill Music{/font}{/a}"
                        text _("Other tracks used with permission from") + " {a=http://www.youtube.com/@lofimusicchannel8}{font=[gui.interface_text_font]}LoFi Music Channel{/font}{/a}"

                vbox:
                    hbox style "screen_preferences_header_hbox":
                        label _("ENGINE")
                        frame style "screen_preferences_header_line"
                    vbox:
                        spacing 5
                        text _("Made with") + " Ren'Py [renpy.version_only]."
                        text "[renpy.license]"


define gui.about = ""

style about_vbox_main:
    xalign 0.5
    xmaximum 1866
    spacing 80

style about_vbox:
    spacing 26
    xfill True

style about_vbox_devs:
    spacing 13

style about_label is gui_label
style about_label_text is gui_label_text

style about_text is gui_text
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
