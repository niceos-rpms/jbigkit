Name:           jbigkit
Version:        2.1
Release:        1%{?dist}

Summary:        JBIG1 lossless image compression tools
Summary(ru):    Утилиты сжатия изображений JBIG1 без потерь

License:        GPL-2.0-or-later
URL:            http://www.cl.cam.ac.uk/~mgk25/jbigkit/
Source0:        http://www.cl.cam.ac.uk/~mgk25/download/jbigkit-%{version}.tar.gz

Patch0:         https://src.fedoraproject.org/rpms/jbigkit/raw/rawhide/f/jbigkit-2.1-shlib.patch
Patch1:         https://src.fedoraproject.org/rpms/jbigkit/raw/rawhide/f/jbigkit-2.0-warnings.patch
# RU: Частичная инъекция флагов сборки.
# EN: Partial injection of build flags.
Patch2:         https://src.fedoraproject.org/rpms/jbigkit/raw/rawhide/f/jbigkit-ldflags.patch
# RU: Патч для исправлений Coverity (бэкпорт из апстрима).
# EN: Patch for Coverity fixes (backported from upstream).
Patch3:         https://src.fedoraproject.org/rpms/jbigkit/raw/rawhide/f/jbigkit-covscan.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make

Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description
The %{name} package contains tools for converting between PBM and JBIG1 formats.

%description -l ru
Пакет %{name} содержит утилиты для преобразования между форматами PBM и JBIG1.

%package libs
Summary:        JBIG1 lossless image compression library
Summary(ru):    Библиотека сжатия изображений JBIG1 без потерь

%description -n %{name}-libs
JBIG-KIT provides a portable library of compression and decompression functions
with a documented interface that you can include very easily into your image or
document processing software. In addition, JBIG-KIT provides ready-to-use
compression and decompression programs with a simple command line interface
(similar to the converters found in netpbm).

JBIG-KIT implements ISO/IEC 11544:1993 and ITU-T Recommendation T.82(1993),
commonly referred to as the “JBIG1 standard”.

%description -l ru -n %{name}-libs
JBIG-KIT предоставляет переносимую библиотеку функций сжатия и распаковки
с документированным интерфейсом, которую легко включить в программное
обеспечение для обработки изображений или документов. Также JBIG-KIT включает
готовые утилиты сжатия и распаковки с простым интерфейсом командной строки
(похожим на конвертеры из netpbm).

JBIG-KIT реализует спецификацию ISO/IEC 11544:1993 и рекомендацию ITU-T
T.82(1993), широко известные как стандарт “JBIG1”.

%package devel
Summary:        Development files for JBIG1 library
Summary(ru):    Файлы для разработки с библиотекой JBIG1
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains files needed for development using the
JBIG-KIT image compression library.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит файлы, необходимые для разработки с использованием
библиотеки сжатия изображений JBIG-KIT.

%prep
%autosetup -n jbigkit-%{version} -p1

%build
export CFLAGS="%{build_cflags}"
export LDFLAGS="%{build_ldflags}"
%make_build

%install
rm -rf %{buildroot}

install -Dpm 0755 libjbig/libjbig.so.%{version}   %{buildroot}%{_libdir}/libjbig.so.%{version}
install -Dpm 0755 libjbig/libjbig85.so.%{version} %{buildroot}%{_libdir}/libjbig85.so.%{version}
ln -sf libjbig.so.%{version}   %{buildroot}%{_libdir}/libjbig.so
ln -sf libjbig85.so.%{version} %{buildroot}%{_libdir}/libjbig85.so

install -Dpm 0644 libjbig/jbig.h    %{buildroot}%{_includedir}/jbig.h
install -Dpm 0644 libjbig/jbig85.h  %{buildroot}%{_includedir}/jbig85.h
install -Dpm 0644 libjbig/jbig_ar.h %{buildroot}%{_includedir}/jbig_ar.h

install -Dpm 0755 pbmtools/jbgtopbm   %{buildroot}%{_bindir}/jbgtopbm
install -Dpm 0755 pbmtools/jbgtopbm85 %{buildroot}%{_bindir}/jbgtopbm85
install -Dpm 0755 pbmtools/pbmtojbg   %{buildroot}%{_bindir}/pbmtojbg
install -Dpm 0755 pbmtools/pbmtojbg85 %{buildroot}%{_bindir}/pbmtojbg85

# RU: Устанавливаем man-страницы (brp сам сожмёт).
# EN: Install man pages (brp will compress them).
install -Dpm 0644 pbmtools/jbgtopbm.1 %{buildroot}%{_mandir}/man1/jbgtopbm.1
install -Dpm 0644 pbmtools/pbmtojbg.1 %{buildroot}%{_mandir}/man1/pbmtojbg.1

%check
%{__make} test

%post -n %{name}-libs -p /sbin/ldconfig
%postun -n %{name}-libs -p /sbin/ldconfig

%files
%license COPYING
%{_bindir}/jbgtopbm
%{_bindir}/jbgtopbm85
%{_bindir}/pbmtojbg
%{_bindir}/pbmtojbg85
%{_mandir}/man1/*.1*

%files libs
%license COPYING
%doc ANNOUNCE TODO CHANGES
%attr(0755,root,root) %{_libdir}/libjbig.so.%{version}
%attr(0755,root,root) %{_libdir}/libjbig85.so.%{version}

%files devel
%{_includedir}/jbig*.h
%{_libdir}/libjbig.so
%{_libdir}/libjbig85.so

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 2.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
