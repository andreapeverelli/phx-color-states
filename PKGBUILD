pkgname=phx-color-states
pkgver=1.0.0
pkgrel=1
pkgdesc="sRGB/Display P3/Rec 2020 color states palette based on Material You specifications in HCT space."
arch=('any')
url="https://github.com/andreapeverelli/phx-color-states.git"
license=('GPL-3.0')

depends=(
	'python'
	'python-pip'
)

build() {
	python -m venv ../.venv/phx-color-states/
	source ../.venv/phx-color-states/bin/activate
	pip install coloraide nuitka
	python -m nuitka --onefile --standalone --output-filename=../bin/phx-color-states main.py
}

package() {
	install -dm755 "$pkgdir/usr/share/$pkgname"
	cp ../LICENSE $pkgdir/usr/share/$pkgname
	install -Dm755 ../bin/phx-color-states $pkgdir/usr/bin/phx-color-states
}
