Name:           bottles
# Current version upstream. Update only this field on every release.
Version:        63.2
Release:        1%{?dist}
Summary:        Run Windows software and games on Linux

License:        GPL-3.0-only
URL:            https://github.com/bottlesdevs/Bottles
# GitHub automatically generates a tarball for every tag.
Source0:        https://github.com/bottlesdevs/Bottles/archive/refs/tags/%{version}.tar.gz

# Dependencies of build
BuildRequires:  meson >= 1.5.0
BuildRequires:  ninja-build
BuildRequires:  blueprint-compiler
BuildRequires:  python3-devel
BuildRequires:  gettext
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  glib2-devel
BuildRequires:  gtk4-devel
BuildRequires:  libadwaita-devel >= 1.1.99
BuildRequires:  gtksourceview5-devel

# Dependencies runtime — from the official Fedora package
Requires:       python3-gobject-base
Requires:       python3-pyyaml
Requires:       python3-requests
Requires:       python3-markdown
Requires:       python3-pefile
Requires:       python3-icoextract
Requires:       python3-pathvalidate
Requires:       python3-orjson
Requires:       python3-fvs
Requires:       python3-pycurl
Requires:       python3-vkbasalt-cli
Requires:       python3-certifi
Requires:       python3-chardet
Requires:       python3-charset-normalizer
Requires:       python3-idna
Requires:       python3-urllib3
Requires:       python3-cairo
Requires:       gtk4
Requires:       libadwaita >= 1.1.99
Requires:       gtksourceview5
Requires:       hicolor-icon-theme
Requires:       cabextract
Requires:       p7zip
Requires:       p7zip-plugins
Requires:       7zip
Requires:       7zip-standalone
Requires:       patool
Requires:       python3-patool
Requires:       ImageMagick
Requires:       xdpyinfo

# Bottles is a GTK app, run only on arch-x86
ExclusiveArch:  x86_64

%description
Bottles lets you run Windows software on Linux, such as applications and games.
It introduces a workflow that helps you organize by categorizing each software
to your liking in a "bottle" (a Wine prefix). Bottles provides several tools
and integrations to help you manage and optimize your applications.

%prep
# Extract the tarball. The name of the generate folder from GitHub is Bottles-VERSION.
%autosetup -n Bottles-%{version}
# Remove check Flatpak-only (che impedisce la build RPM)
sed -i "/error('file does not exist')/d" bottles/frontend/meson.build

%build
%meson
%meson_build

%install
%meson_install
%find_lang %{name}

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/com.usebottles.bottles.desktop

%files -f %{name}.lang
%license COPYING.md
%doc README.md
%{_bindir}/bottles
%{_bindir}/bottles-cli
%{_datadir}/bottles/
%{_datadir}/applications/com.usebottles.bottles.desktop
%{_datadir}/icons/hicolor/scalable/apps/com.usebottles.bottles.svg
%{_datadir}/icons/hicolor/symbolic/apps/com.usebottles.bottles-symbolic.svg
%{_datadir}/glib-2.0/schemas/com.usebottles.bottles.gschema.xml
%{_datadir}/metainfo/com.usebottles.bottles.metainfo.xml

%changelog
* Wed May 20 2026 - 63.2-1
- First version of the package for COPR
- Based on source code upstream 63.2
