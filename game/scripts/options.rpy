












define config.name = _("Violation Nation")






define gui.show_name = False




define config.version = "v0.0.8"





define gui.about = _p("""
""")






define build.name = "ViolationNation"








define config.has_sound = True
define config.has_music = True
define config.has_voice = False

define config.default_music_volume = 0.666
define config.default_sfx_volume = 0.8
define config.default_voice_volume = 0.666













define config.main_menu_music = "audio/enlia-on-the-way.ogg"










define config.enter_transition = fast_dissolve
define config.exit_transition = fast_dissolve




define config.intra_transition = fast_dissolve




define config.after_load_transition = normal_fade




define config.end_game_transition = normal_fade
















define config.window = "auto"




define config.window_show_transition = None
define config.window_hide_transition = None







default preferences.text_cps = 50





default preferences.afm_time = 15
















define config.save_directory = "ViolationNation-1690638984"






define config.window_icon = "gui/window_icon.png"






init python:




















    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('**.bat', None) 
    build.classify('**.md', None) 
    build.classify('**.psd', None) 
    build.classify('game/cache/**', None) 
    build.classify('**/_ignore/**', None) 


    build.archive("gui", "all")
    build.classify('game/gui/**', 'gui')

    build.archive("fonts", "all")
    build.classify('game/fonts/**', 'fonts')

    build.archive("videos", "all")
    build.classify('game/**.webm', 'videos')
    build.classify('game/**.mkv', 'videos')
    build.classify('game/**.mp4', 'videos')

    build.archive("audio", "all")
    build.classify('game/**.ogg', 'audio')
    build.classify('game/**.mp3', 'audio')
    build.classify('game/**.wav', 'audio')

    build.archive("images", "all")
    build.classify('game/**.png', 'images')
    build.classify('game/**.jpg', 'images')
    build.classify('game/**.webp', 'images')

    build.archive("scripts", "all")
    build.classify('game/scripts/**', 'scripts')

    build.classify('game/true_story.rpy', None) 
    build.classify('game/true_story.rpyc', None) 




    build.documentation('*.html')
    build.documentation('*.txt')
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
