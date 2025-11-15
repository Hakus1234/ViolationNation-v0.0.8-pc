define grad_angle = 0

define grad_left = color_hex_to_float('#0b4c73fc')
define grad_right = color_hex_to_float('#127ab9')
image gradient_main:
    Model().texture(Frame("gui/round8.png",8,8))
    shader "darkpy.gradient"
    blend "normal"
    u_color_left grad_left
    u_color_right grad_right
    u_angle grad_angle
    u_mul 1.0

define grad_textbox_left = color_hex_to_float('#111')
define grad_textbox_right = color_hex_to_float('#222')
image gradient_textbox:
    Model().texture(Frame("gui/round8.png",8,8))
    shader "darkpy.gradient"
    blend "normal"
    u_color_left grad_textbox_left
    u_color_right grad_textbox_right
    u_angle 80
    u_mul 1.0
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
