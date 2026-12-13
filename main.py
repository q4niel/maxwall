#!/usr/bin/env python3

import os
import getpass
import tomllib as toml
from typing import Any

def main() -> None:
    print(getConfig())
    return#main

def getConfig() -> dict[str, Any]:
    if (
        not (os.path.exists(cfgDir:= f"/home/{getpass.getuser()}/.config/maxwall"))
        or not (os.path.isdir(cfgDir))
    ):
        os.mkdir(cfgDir)

    if not (os.path.exists(cfg:= f"/home/{getpass.getuser()}/.config/maxwall/config.toml")):
        with open(cfg, "w") as f:
            f.write(getTemplateConfig())

    with open(cfg, "rb") as f:
        return toml.load(f) #getConfig

def getTemplateConfig() -> str:
    return (
        f"wallpaper_directory = \"/home/{getpass.getuser()}/Walls\"\n"
        "monitor_order = []"
    ) #getTemplateConfig

if __name__ == "__main__": main()