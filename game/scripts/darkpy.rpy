init offset = -99

default darkpy_vars = {}

define fast_dissolve = Dissolve(0.2)
define slow_dissolve = Dissolve(1.0)
define normal_fade = Fade(0.5, 0.5, 1)

init python:
    class Darkpy:        
        @staticmethod
        def set(var_name, value):
            global darkpy_vars
            darkpy_vars[var_name] = value
        
        @staticmethod
        def get(var_name):
            global darkpy_vars
            if not var_name in darkpy_vars:
                return None
            return darkpy_vars[var_name]
        
        @staticmethod
        def is_skip_disabled():
            return _skipping
        
        @staticmethod
        def disable_skip():
            global config, _skipping
            Darkpy.was_skip = config.skipping
            config.skipping = False
            _skipping = False
        
        @staticmethod
        def enable_skip(set_skipping=False):
            global _skipping
            if set_skipping:
                config.skipping = Darkpy.was_skip
            Darkpy.was_skip = False
            _skipping = True
        
        @staticmethod
        def list_without_item(collection, thing):
            return [item for item in collection if item != thing] 
        
        @staticmethod
        def list_without_index(collection, ind):
            return [item for i, item in enumerate(collection) if i != ind]
        
        @staticmethod
        def clamp(num, min_val, max_val):
            return max(min(num, max_val), min_val)

    class DarkpyToggleVariable(Action, DictEquality):
        def __init__(self, var_name):
            self.var_name = var_name
        
        def __call__(self):
            if not Darkpy.get(self.var_name):
                Darkpy.set(self.var_name, True)
            else:
                Darkpy.set(self.var_name, False)
            renpy.restart_interaction()
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
