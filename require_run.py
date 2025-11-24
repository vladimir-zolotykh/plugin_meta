#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
class RequireRun:
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if "run" not in cls.__dict__:
            raise TypeError(f"{cls.__name__} must define a run() method")


class Good(RequireRun):
    def run(self):
        return "OK"


class Bad(RequireRun):
    pass  # This will raise a TypeError at class definition time
