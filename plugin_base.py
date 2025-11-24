#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK


class PluginBase:
    subclasses = []

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        cls.subclasses.append(cls)


class DatabasePlugin(PluginBase):
    pass


class CachePlugin(PluginBase):
    pass


class LoggerPlugin(PluginBase):
    def log(self, msg):
        print("[LOG]", msg)


print("All plugins:", PluginBase.subclasses)
