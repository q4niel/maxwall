# Maintainer: Daniel Osberg <git.unrigged621@passmail.com>
pkgname="maxwall"
pkgver=25.12.15.0
pkgrel=2
pkgdesc="Wallpaper switcher, recommended by Max"
arch=("x86_64")
url="https://github.com/q4niel/maxwall.git"
license=("All Rights Reserved")
depends=("python>=3.0.0" "rofi>=2.0.0")
makedepends=("git")
optdepends=(
    "hyprpaper: Simple Wallpaper Functionality"
    "awww: Wallpaper Transition Functionality"
)
source=(maxwall::git+https://github.com/q4niel/maxwall.git)
sha256sums=("SKIP")

package() {
	cd "$pkgname"
	install -Dm755 ./main.py "$pkgdir/usr/bin/maxwall"
	install -Dm644 ./readme.md "$pkgdir/usr/share/doc/$pkgname"
}