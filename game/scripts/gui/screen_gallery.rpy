init offset = -2








define gallery_spacing = 21
define gallery_cols = 3
define gallery_img_width = 568
define gallery_img_height = 320

image gallery_locked = LiveComposite(
    (568, 320),
    (0, 0), "#111c",
    (198, 66), "gui/lock.webp"
)

define default_scope = {
    "dompoints": 0,
    "subpoints": 0,

    "aface": "n",
    "aright": "n",
    "aleft": "n",
    "aglasses": "n",
    "anipples": False,
    "ahair": "n",
    "astrap": False,
    "abackpack": False,
    "ablush": False,
    "apants": "jean",
    "astain": False,
    "atop": True,
    "apantie": 'pink',
    "ashirt": True,

    "dface": "n",
    "dleft": "n",
    "dright": "n",
    "dbackpack": False,
    "dblush": False,

    "lface": "n",
    "lleft": "n",
    "lright": "waist",
    "lbag": False,

    "mface": "n",
    "mleft": "n",
    "mright": "n",
    "mbottom": "pants",
    "mtop": "n",
    "mkey": False,
    "mdick": 'n',
    "mwater": None,

    "pface": "n",
    "pleft": "n",
    "pright": "n",

    "slegs": None,
    "spantie": None,
    "sbottom": None,
    "sface": None,
    "sblush": None,
    "sleft": None,
    "sright": None,
}

init python:
    class GalleryItem:
        TYPE_IMAGE = "image"
        TYPE_SCENE = "scene"
        
        def __init__(self, name, type, goto, img, unlocked_if=None, scope=None):
            self.name = name
            self.type = type
            self.goto = goto
            self.img = im.Scale(img, gallery_img_width, gallery_img_height)
            self.unlocked_if = unlocked_if
            
            global default_scope
            self.scope = scope
            if self.scope is None:
                self.scope = default_scope
        
        def is_unlocked(self):
            if self.unlocked_if is None:
                return True
            return eval(self.unlocked_if)
        
        def is_image(self):
            return self.type == GalleryItem.TYPE_IMAGE


define gallery_scenes = [
    
    
    
    
    
    
    
]






screen gallery():
    tag menu
    use game_menu(_("Gallery"), scroll="vpgrid", cols=gallery_cols, spacing=gallery_spacing):
        style_prefix "gallery"
        for item in gallery_scenes:
            vbox:
                imagebutton style "gallery_imagebuttonframe":
                    if item.is_unlocked():
                        idle item.img
                        hover im.MatrixColor(item.img, im.matrix.brightness(0.2))
                        action If(item.is_image(), 
                            true=Show("screen_image", img=item.goto, transition=dissolve), 
                            false=Replay(item.goto, scope=item.scope, locked=False)
                        )
                    else:
                        idle "gallery_locked"

                if item.is_unlocked():
                    text item.name
                else:
                    text "?"

style gallery_text:
    xalign 0.5
    size gui.notify_text_size
    font gui.interface_text_font

style gallery_vbox:
    spacing 5


style gallery_imagebuttonframe is empty:
    xysize (gallery_img_width, gallery_img_height)


screen screen_image(img, i=0, transition=dissolve, font=gui.interface_text_font):
    zorder 999
    modal True

    add "#000e"
    if isinstance(img, list):
        add img[i] align (0.5, 0.5)
        text "%d/%d" % (i+1, len(img)):
            align (0.99, 0.99)
            font font
            outlines [(2, "#111", 0, 0)]
    else:
        add img align (0.5, 0.5)

    if isinstance(img, list) and i < len(img) - 1:
        key "mouseup_1" action Show("screen_image", img=img, i=i+1, transition=transition, font=font)
        key "mouseup_3" action Show("screen_image", img=img, i=i+1, transition=transition, font=font)
    else:
        key "mouseup_1" action Hide("screen_image", transition=transition)
        key "mouseup_3" action Hide("screen_image", transition=transition)

    key "K_ESCAPE" action Hide("screen_image", transition=transition)
    key "mouseup_2" action NullAction()
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
