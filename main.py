#!/usr/bin/env python3
#ruff: noqa: EXE001, I001, SIM103, PLR1711, PLW1510

import os
import getpass
import subprocess
import tomllib as toml
from typing import Any
from dataclasses import dataclass

@dataclass
class ConfigVars:
    daemon: str = "wallpaper_daemon"
    wallDir: str = "wallpaper_directory"
    activeDPs: str = "active_displays"
#class ConfigVars

def initConfig() -> dict[str, Any]:
    if (
        not (os.path.exists(cfgDir:= f"/home/{getpass.getuser()}/.config/maxwall"))
        or not (os.path.isdir(cfgDir))
    ):
        os.mkdir(cfgDir)

    if not (os.path.exists(cfg:= f"/home/{getpass.getuser()}/.config/maxwall/config.toml")):
        with open(cfg, "w") as f:
            f.write (
                f"{configVars.daemon} = \"\"\n"
                f"{configVars.wallDir} = \"/home/{getpass.getuser()}/Wallpapers\"\n"
                f"{configVars.activeDPs} = []"
            )

    with open(cfg, "rb") as f:
        return toml.load(f) #initConfig

configVars: ConfigVars = ConfigVars()
config: dict[str, Any] = initConfig()

def main() -> None:
    if (d:= config[configVars.daemon]) != "hyprpaper" and d != "awww":
        return

    item: str = rofiSelect()
    if item != "":
        set(item)
    return#main

def set(item: str) -> None:
    if os.path.isdir(abs:= f"{config[configVars.wallDir]}/{item}"):
        setPack(abs)
    else:
        setSingleWPOnAll(abs)

    return#set

def setPack(pack: str) -> None:
    for i, wp in enumerate(os.listdir(pack)):
        setWP (
            f"{pack}/{wp}",
            config[configVars.activeDPs][i]
        )

    return#setPack

def setSingleWPOnAll(wp: str) -> None:
    for dp in config[configVars.activeDPs]:
        setWP(wp, dp)

    return#setSingle

def setWP(wp: str, dp: str) -> None:
    if (config[configVars.daemon] == "hyprpaper"):
        setHyprpaper(wp, dp)
    else:
        setAWWW(wp, dp)

    return#setWP

def setHyprpaper(wp: str, dp: str) -> None:
    subprocess.run ([
        "hyprctl",
        "hyprpaper",
        "wallpaper",
        f"{dp}, {wp}"
    ])
    return#setHyprpaper

def setAWWW(wp: str, dp: str) -> None:
    subprocess.run ([
        "awww",
        "img",
        wp,
        "-o",
        dp
    ])
    return#setAWWW

def rofiSelect() -> str:
    validItems: str = ""

    for item in os.listdir(config[configVars.wallDir]):
        if isPack(item) or isWP(item):
            validItems += f"{item}\n"

    selected: str = subprocess.run (
        [
            "rofi",
            "-dmenu"
        ],
        input = validItems,
        capture_output=True,
        text=True
    ).stdout.strip()

    return selected #rofiSelect

def isPack(pack: str) -> bool:
    if not os.path.isdir(abs:= f"{config[configVars.wallDir]}/{pack}"):
        return False

    for item in os.listdir(abs):
        if not isWP(f"{pack}/{item}"):
            return False

    return True #isPack

def isWP(wp: str) -> bool:
    if not os.path.isfile(abs:= f"{config[configVars.wallDir]}/{wp}"):
        return False

    if (
        not abs.endswith(".jpg") and
        not abs.endswith(".jpeg") and
        not abs.endswith(".png") and
        not abs.endswith(".webp") and
        not abs.endswith(".JPG") and
        not abs.endswith(".PNG")
    ): return False

    return True #isWP

if __name__ == "__main__": main()