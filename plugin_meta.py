#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK


class PluginMeta(type):
    def __init__(cls, name, bases, namespace, **kwargs):
        super().__init__(name, bases, namespace, **kwargs)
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
