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
    activeDPs: str = "active_displays"
#class ConfigVars

configVars: ConfigVars = ConfigVars()

def initConfig() -> dict[str, Any]:
    if (
        not (os.path.exists(cfgDir:= f"/home/{getpass.getuser()}/.config/maxwall"))
        or not (os.path.isdir(cfgDir))
    ):
        os.mkdir(cfgDir)

    if not (os.path.exists(cfg:= f"/home/{getpass.getuser()}/.config/maxwall/config.toml")):
        with open(cfg, "w") as f:
            f.write (
                f"{configVars.wallDir} = \"/home/{getpass.getuser()}/Walls\"\n"
                f"{configVars.activeDPs} = []"
            )

    with open(cfg, "rb") as f:
        return toml.load(f) #getConfig

config: dict[str, Any] = initConfig()

def main() -> None:
    item: str = rofiSelect()

    if item == "":
        print("exit")
    elif os.path.isdir(f"{config[configVars.wallDir]}/{item}"):
        setPack(item)
    else:
        setSingle(item)

    return#main

def setPack(pack: str) -> None:
    packPath: str = f"{config[configVars.wallDir]}/{pack}"

    for i, wp in enumerate(os.listdir(packPath)):
        setWP (
            f"{packPath}/{wp}",
            config[configVars.activeDPs][i]
        )

    return#setPack

def setSingle(wp: str) -> None:
    wpPath: str = f"{config[configVars.wallDir]}/{wp}"

    for dp in config[configVars.activeDPs]:
        setWP(wpPath, dp)

    return#setSingle

def setWP(wpPath: str, dp: str) -> None:
    setHyprpaper(wpPath, dp)
    return#setWP

def setHyprpaper(wpPath: str, dp: str) -> None:
    subprocess.run ([
        "hyprctl",
        "hyprpaper",
        "wallpaper",
        f"{dp}, {wpPath}"
    ])
    return#setHyprpaper

def rofiSelect() -> str:
    selected: str = subprocess.run (
        [
            "rofi",
            "-dmenu"
        ],
        input = "\n".join(os.listdir(config[configVars.wallDir])),
        capture_output=True,
        text=True
    ).stdout.strip()

    return selected #rofiSelect

if __name__ == "__main__": main()