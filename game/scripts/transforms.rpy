transform rx(xpos=0, xoffset=20, t=0.5):
    alpha 0.0
    xpos xpos
    xoffset xoffset
    ease t xoffset 0 alpha 1.0

transform lx(xpos=0, xoffset=-20, t=0.5):
    alpha 0.0
    xpos xpos
    xoffset xoffset
    ease t xoffset 0 alpha 1.0

transform xoff(xpos=0, xoffset=0):
    xpos xpos
    xoffset xoffset
    alpha 1.0

transform rx_out(xoffset=20, t=0.5):
    alpha 1.0
    xoffset 0
    ease t xoffset xoffset alpha 0.0

transform lx_out(xoffset=-20, t=0.5):
    alpha 1.0
    xoffset 0
    ease t xoffset xoffset alpha 0.0

transform dy_out(yoffset=50, t=0.5):
    alpha 1.0
    yoffset 0
    ease t yoffset yoffset alpha 0.0
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
