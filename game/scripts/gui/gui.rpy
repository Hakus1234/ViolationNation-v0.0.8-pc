init offset = -3









init python:
    gui.init(1920, 1080)







define gui.roundedbox = Frame(im.MatrixColor("gui/round8.png", im.matrix.colorize("#000", "#000") * im.matrix.opacity(0.7)),24,24,24,24)
define gui.roundedbox_hover = Frame(im.MatrixColor("gui/round8.png", im.matrix.colorize("#333", "#333") * im.matrix.opacity(0.7)),24,24,24,24)
define gui.textbox = Frame(im.MatrixColor("gui/round8.png", im.matrix.colorize("#ccc", "#ccc")),8,8)

define gui.input_yalign = 1.0





define gui.my_accent_color = '#127ab9'


define gui.accent_color = '#fff'


define gui.idle_color = '#041e2d'



define gui.idle_small_color = gui.idle_color


define gui.hover_color = '#a2d6f6'



define gui.selected_color = '#fff'


define gui.insensitive_color = gui.idle_color



define gui.muted_color = '#041e2d'
define gui.hover_muted_color = '#0d5b8b'


define gui.text_color = '#fff'
define gui.interface_text_color = '#fff'




define gui.default_font = "DejaVuSans.ttf"


define gui.text_font = "fonts/Roboto-Regular.ttf"


define gui.name_text_font = "fonts/Righteous-Regular.ttf"


define gui.interface_text_font = "fonts/Righteous-Regular.ttf"


define gui.text_size = 28


define gui.name_text_size = 34


define gui.interface_text_size = 28


define gui.label_text_size = 36


define gui.notify_text_size = 24


define gui.title_text_size = 100




define gui.main_menu_background = "gui/main_menu.webp"








define gui.textbox_height = 160



define gui.name_xpos = 0
define gui.name_ypos = -58



define gui.name_xalign = 0.0



define gui.namebox_width = None
define gui.namebox_height = None



define gui.namebox_borders = Borders(0,0,0,0)



define gui.namebox_tile = False


define gui.dialogue_width = 1200



define gui.dialogue_text_xalign = 0.0








define gui.button_width = None
define gui.button_height = None


define gui.button_borders = Borders(6, 6, 6, 6)



define gui.button_tile = False


define gui.button_text_font = gui.interface_text_font


define gui.button_text_size = gui.interface_text_size


define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color



define gui.button_text_xalign = 0.0








define gui.radio_button_borders = Borders(27, 6, 6, 6)

define gui.check_button_borders = Borders(27, 6, 6, 6)

define gui.confirm_button_text_xalign = 0.5

define gui.page_button_borders = Borders(15, 6, 15, 6)

define gui.quick_button_borders = Borders(15, 6, 15, 0)
define gui.quick_button_text_size = 23
define gui.quick_button_text_idle_color = "#fff5"
define gui.quick_button_text_selected_color = gui.accent_color












define gui.choice_button_width = 1100
define gui.choice_button_height = None
define gui.choice_button_tile = False
define gui.choice_button_borders = Borders(40, 10, 40, 10)
define gui.choice_button_text_font = gui.text_font
define gui.choice_button_text_size = gui.text_size
define gui.choice_button_text_xalign = 0.5
define gui.choice_button_text_idle_color = "#ccc"
define gui.choice_button_text_hover_color = "#fff"
define gui.choice_button_text_insensitive_color = "#444"









define gui.slot_button_width = 414
define gui.slot_button_height = 309
define gui.slot_button_borders = Borders(15, 15, 15, 15)
define gui.slot_button_text_size = 21
define gui.slot_button_text_xalign = 0.5
define gui.slot_button_text_idle_color = gui.hover_color
define gui.slot_button_text_hover_color = gui.selected_color
define gui.slot_button_text_selected_idle_color = gui.hover_color
define gui.slot_button_text_selected_hover_color = gui.selected_color


define config.thumbnail_width = 384
define config.thumbnail_height = 216


define gui.file_slot_cols = 3
define gui.file_slot_rows = 2









define gui.navigation_xpos = 60


define gui.skip_ypos = 0


define gui.notify_ypos = 68


define gui.choice_spacing = 33


define gui.pref_spacing = 15


define gui.pref_button_spacing = 0


define gui.page_spacing = 10


define gui.slot_spacing = 15


define gui.main_menu_text_xalign = 1.0








define gui.frame_borders = Borders(6, 6, 6, 6)


define gui.confirm_frame_borders = Borders(60, 60, 60, 60)


define gui.skip_frame_borders = Borders(24, 8, 75, 8)


define gui.notify_frame_borders = Borders(24, 8, 60, 8)


define gui.frame_tile = False











define gui.bar_size = 52
define gui.scrollbar_size = 18
define gui.slider_size = 38


define gui.bar_tile = False
define gui.scrollbar_tile = False
define gui.slider_tile = False


define gui.bar_borders = Borders(6, 6, 6, 6)
define gui.scrollbar_borders = Borders(6, 6, 6, 6)
define gui.slider_borders = Borders(6, 6, 6, 6)


define gui.vbar_borders = Borders(6, 6, 6, 6)
define gui.vscrollbar_borders = Borders(6, 6, 6, 6)
define gui.vslider_borders = Borders(6, 6, 6, 6)



define gui.unscrollable = "hide"







define config.history_length = 150



define gui.history_height = 120



define gui.history_name_xpos = 233
define gui.history_name_ypos = 0
define gui.history_name_width = 233
define gui.history_name_xalign = 1.0


define gui.history_text_xpos = 255
define gui.history_text_ypos = 8
define gui.history_text_width = 1400
define gui.history_text_xalign = 0.0







define gui.nvl_borders = Borders(0, 15, 0, 30)



define gui.nvl_list_length = 6



define gui.nvl_height = 173



define gui.nvl_spacing = 15



define gui.nvl_name_xpos = 645
define gui.nvl_name_ypos = 0
define gui.nvl_name_width = 225
define gui.nvl_name_xalign = 1.0


define gui.nvl_text_xpos = 675
define gui.nvl_text_ypos = 12
define gui.nvl_text_width = 885
define gui.nvl_text_xalign = 0.0



define gui.nvl_thought_xpos = 360
define gui.nvl_thought_ypos = 0
define gui.nvl_thought_width = 1170
define gui.nvl_thought_xalign = 0.0


define gui.nvl_button_xpos = 675
define gui.nvl_button_xalign = 0.0







define gui.language = "unicode"






init python:



    if renpy.variant("touch"):
        gui.input_yalign = 0.1
        gui.quick_button_borders = Borders(60, 21, 60, 0)



    if renpy.variant("small"):
        gui.input_yalign = 0.1
        
        
        gui.text_size = 38
        gui.name_text_size = 44
        gui.notify_text_size = 38
        gui.interface_text_size = 40
        gui.button_text_size = 40
        gui.label_text_size = 40
        gui.choice_button_text_size = 34
        
        
        gui.textbox_height = 250
        gui.name_ypos = -70
        gui.dialogue_width = 1440
        
        gui.page_spacing = 60
        gui.bar_size = 60
        
        
        gui.choice_button_width = 1100
        gui.pref_button_spacing = 0
        
        gui.history_height = 200
        gui.history_text_width = 1400
        
        gui.quick_button_text_size = 30
        
        
        gui.nvl_height = 255
        
        gui.nvl_name_width = 458
        gui.nvl_name_xpos = 488
        
        gui.nvl_text_width = 1373
        gui.nvl_text_xpos = 518
        gui.nvl_text_ypos = 8
        
        gui.nvl_thought_width = 1860
        gui.nvl_thought_xpos = 30
        
        gui.nvl_button_width = 1860
        gui.nvl_button_xpos = 30
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
