#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
"""
class PluginBase:
    subclasses = []

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        cls.subclasses.append(cls)

So when Python sees this:
    class MyPlugin(PluginBase):
        pass
Python immediately calls PluginBase.__init_subclass__(cls=MyPlugin)
"""
# Metaclass version – works on any Python ≥ 3.0 (and even 2.7 with small changes)


class _PluginMeta(type):
    def __new__(mcls, name, bases, namespace, **kwargs):
        # Create the class normally
        new_cls = super().__new__(mcls, name, bases, namespace, **kwargs)

        # ------------------------------------------------------------------
        # This block reproduces exactly what __init_subclass__ does
        # ------------------------------------------------------------------
        # Skip the base class itself when it is created
        if not (len(bases) == 1 and bases[0] is PluginBase):
            # Initialise the list only on the base class the first time
            if not hasattr(PluginBase, "subclasses"):
                PluginBase.subclasses = []
            PluginBase.subclasses.append(new_cls)
            # Optional: print or log for debugging
            print(f"Registered via metaclass: {new_cls.__name__}")
        # ------------------------------------------------------------------

        return new_cls


class PluginBase(metaclass=_PluginMeta):
    pass
    # You can put shared methods here if you want


class PluginMeta(type):
    def __init__(cls, name, bases, namespace, **kwargs):
        super().__init__(name, bases, namespace, **kwargs)

        # Do not register PluginBase itself
        if cls.__name__ != "PluginBase" and PluginBase in bases:
            if not hasattr(PluginBase, "subclasses"):
                PluginBase.subclasses = []
            PluginBase.subclasses.append(cls)
            print(f"Registered: {cls.__name__}")


class PluginBase(metaclass=PluginMeta):
    pass


class DatabasePlugin(PluginBase):
    pass


class CachePlugin(PluginBase):
    pass


class LoggerPlugin(PluginBase):
    def log(self, msg):
        print("[LOG]", msg)


print("All plugins:", PluginBase.subclasses)
# → All plugins: [<class '__main__.DatabasePlugin'>, <class '__main__.CachePlugin'>, <class '__main__.LoggerPlugin'>]
