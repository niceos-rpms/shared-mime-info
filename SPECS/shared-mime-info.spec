Name:           shared-mime-info
Version:        2.4
Release:        1%{?dist}
Summary:        Provides a database of MIME types for file type recognition
Summary(ru):    Обеспечивает базу данных MIME-типов для распознавания типов файлов
License:        GPL-2.0-or-later
URL:            http://freedesktop.org
Source0:        https://gitlab.freedesktop.org/xdg/%{name}/-/archive/%{version}/%{name}-%{version}.tar.gz
# Source1:        mimeapps.list

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  git
BuildRequires:  glib2-devel
BuildRequires:  itstool
BuildRequires:  libxml2-devel
BuildRequires:  make
BuildRequires:  meson
BuildRequires:  xmlto

%description
The shared-mime-info package provides the MIME type database used by many
applications to recognize file types. It includes standard freedesktop.org
MIME type definitions and the update-mime-database tool.

%description -l ru
Пакет shared-mime-info содержит базу данных MIME-типов, используемую для
распознавания типов файлов в различных приложениях. Он предоставляет
стандартные определения MIME-типов freedesktop.org и утилиту
update-mime-database.

%package_32bit

%prep
%autosetup -p1

%build
%meson -Dupdate-mimedb=true
%meson_build

%install
%meson_install

mkdir -pv %{buildroot}/usr/lib32/pkgconfig
cp -vR %{buildroot}%{_datadir}/pkgconfig %{buildroot}/usr/lib32

# RU: Удаляем лишние файлы переводов: переводы уже встроены в устанавливаемый XML.
# EN: Remove redundant translation files: translations are already embedded in the installed XML.
rm -rf %{buildroot}%{_datadir}/locale/*

%post
/bin/touch --no-create %{_datadir}/mime/packages &>/dev/null ||:

%transfiletriggerin -- %{_datadir}/mime
update-mime-database -n %{_datadir}/mime &> /dev/null ||:

%transfiletriggerpostun -- %{_datadir}/mime
update-mime-database -n %{_datadir}/mime &> /dev/null ||:

%check
%meson_test

%files
%license COPYING
%doc README.md NEWS HACKING.md data/shared-mime-info-spec.xml
%{_bindir}/update-mime-database
%{_datadir}/mime/packages/*
# %{_datadir}/applications/mimeapps.list
# RU: Лучше совместно владеть этим каталогом, чем тянуть дополнительные зависимости.
# EN: Better to co-own this directory than to pull in extra dependencies.
%dir %{_datadir}/pkgconfig
%{_datadir}/pkgconfig/shared-mime-info.pc
%{_mandir}/man*/update-mime-database.*
# RU: Также совместно владеем каталогами gettext: пакет не требует gettext как runtime-зависимость.
# EN: Also co-own gettext directories: the package does not require gettext at runtime.
%dir %{_datadir}/gettext
%dir %{_datadir}/gettext/its
%{_datadir}/gettext/its/shared-mime-info.its
%{_datadir}/gettext/its/shared-mime-info.loc
# RU: База MIME и связанные данные.
# EN: MIME database and related data.
%{_datadir}/mime/*

%files_32bit

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 2.4-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
