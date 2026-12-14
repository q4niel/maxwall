<div align="center">

# Maxwall
**Wallpaper switcher, recommended by Max**

</div>

# Features
 - Select wallpapers via rofi
 - Apply single wallpaper to multiple displays
 - Apply separate wallpapers to specific displays

 # Dependencies
  - [Python](https://www.python.org)
  - [rofi](https://github.com/davatorium/rofi.git)
  - [Hyprland](https://hypr.land)
  - [hyprpaper](https://github.com/hyprwm/hyprpaper.git) ***or*** [awww](https://codeberg.org/LGFae/awww.git)

# Installation
```sh
git clone https://github.com/q4niel/maxwall.git
cd maxwall
makepkg -si
cd ..
sudo rm -r maxwall
```
***one-liner***
```sh
git clone https://github.com/q4niel/maxwall.git && cd maxwall && makepkg -si && cd .. && sudo rm -r maxwall
```

# Configuring
Config file located at ***~/.config/maxwall/config.toml***
<br>
**Will be auto generated if none exists**
```toml
# Which Wallpaper Daemon to use
wallpaper_daemon = "hyprpaper"
# or
wallpaper_daemon = "awww"

# If Maxwall shall start your wallpaper daemon on --init
# Default is 'false'
start_daemon_on_init = true

# Where Maxwall looks for wallpapers
wallpaper_directory = "/home/user/Wallpapers"

# Displays Maxwall should manage wallpapers for,
# ordering matters for wallpaper 'Packs'
active_displays = ["DP-1", "DP-2", "DP-3"]
```

Expected structure for ***wallpaper_directory*** is the following
```sh
/home/user/Wallpapers/
  funny_wallpaper.png
  glowmouse.webp
  wallpaper_pack/
    some_name.png
    john_pork.jpg
  waifu.PNG
```
- Single image files will be applied to all ***active_displays***
- A directory containing multiple images is considered a ***Pack***, and will be applied in order to your ***active_displays*** order

# Usage
### In Terminal
```sh
# Initialize Maxwall, setting wallpapers after reboot
maxwall --init

# Open wallpaper selector
maxwall
```
### Auto Initialize Maxwall
[Hyprland](https://wiki.hypr.land/configuring/core/autostart) Example
```lua
-- Initialize Maxwall, setting wallpapers after reboot
hl.exec_cmd("maxwall --init")
```

### Bind Keyboard Shortcut
[Hyprland](https://wiki.hypr.land/configuring/core/binds/globals) Example
```lua
-- Open wallpaper selector
hl.bind(mainMod .. " + W", hl.dsp.exec_cmd("maxwall"))
```

# Remotes
 - Main: [GitHub](https://github.com/q4niel/maxwall.git)
 - Mirror: [GitLab](https://gitlab.com/q4niel/maxwall.git)