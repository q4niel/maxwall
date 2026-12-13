# Maintainer: Daniel Osberg <git.unrigged621@passmail.com>
pkgname="maxwall"
pkgver=dev
pkgrel=1
pkgdesc="Wallpaper changer, recommended by Max"
arch=("x86_64")
url="https://github.com/q4niel/maxwall.git"
license=("All Rights Reserved")
depends=("python>=3.0.0" "rofi>=2.0.0")
makedepends=("git")
optdepends=("hyprpaper: Simple Wallpaper Functionality")
source=(maxwall::git+https://github.com/q4niel/maxwall.git)
sha256sums=("SKIP")

package() {
	cd "$pkgname"
	install -Dm755 ./maxwall.py "$pkgdir/usr/bin/maxwall"
	install -Dm644 ./readme.md "$pkgdir/usr/share/doc/$pkgname"
}