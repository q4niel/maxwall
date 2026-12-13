#!/usr/bin/env python3

import os
import getpass
import subprocess
import tomllib as toml
from typing import Any
from dataclasses import dataclass

@dataclass
class ConfigVars:
    wallDir: str = "wallpaper_directory"
    dpOrder: str = "display_order"
#class ConfigVars

configVars: ConfigVars = ConfigVars()

def main() -> None:
    item: str = rofiSelect()
    if item == "":
        print("exit")
    elif os.path.isdir(f"{getConfig()[configVars.wallDir]}/{item}"):
        print(f"Pack (TO BE IMPLEMENTED): {item}")
    else:
        print(f"Single: {item}")

    return#main

def rofiSelect() -> str:
    selected: str = subprocess.run (
        [
            "rofi",
            "-dmenu"
        ],
        input = "\n".join(os.listdir(getConfig()[configVars.wallDir])),
        capture_output=True,
        text=True
    ).stdout.strip()

    return selected #rofiSelect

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
        f"{configVars.wallDir} = \"/home/{getpass.getuser()}/Walls\"\n"
        f"{configVars.dpOrder} = []"
    ) #getTemplateConfig

if __name__ == "__main__": main()