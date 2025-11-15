init -99 python:
    game_languages = []

init 99 python:
    game_languages = list(dict.fromkeys(game_languages))
    game_languages.sort()


default persistent.say_window_alpha = 0.666
default persistent.choice_window_alpha = 0.666
default persistent.quickmenu_alpha = 0.666
default persistent.say_dialogue_kerning = 0
default persistent.walkthrough_mode = False

default mc_name = 'Noah'
default mc_age = 42
default sophie_name = 'Sophie'
default sophie_age = 18
default piper_name = 'Piper'

default noah_violent = 0
default noah_corrupt = 0
default noah_good = 0
default noah_sophie_sex = 0
default noah_kills = 0
default noah_women = 0
default sophie_violent = 0
default sophie_corrupt = 0
default sophie_good = 0

define inc_story = False
define stepfather_var = _("stepfather")
define stepdaughter_var = _("stepdaughter")
define stepdad_var = _("stepdad")



default day01corrupt = None
default day0102good = None
default day0103good = None
default day0201good = None
default day0202good = None
default day0301good = None
default day0302sophie = None
default day0302zarja = None
default day0303good = None

default ep04underwear = None
default ep04kill = None
default ep04NoahEkaterina = None
default ep04kiss = None
default ep04ZarjaRomance = None
default ep04NoahSophieprotect = None
default ep04NoahZarjasex = None

default ep05kissquestion = None

default ep06_sophie_kill = None
default ep06_sex = None
default ep07_truth = None
default ep07_peek = None

default ep08_maria = None
default ep08_blowjob = None

default ep09_sex = False
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
