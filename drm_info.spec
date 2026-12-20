Summary:	Small utility to dump info about DRM devices
Name:		drm_info
Version:	2.10.0
Release:	2
License:	MIT
Group:		Graphics
URL:		https://gitlab.freedesktop.org/emersion/drm_info
Source0:	%{url}/-/releases/v%{version}/downloads/%{name}-%{version}.tar.gz
BuildRequires:	meson >= 0.49.0
BuildRequires:	pkgconfig(json-c)
BuildRequires:  pkgconfig(libdisplay-info)
BuildRequires:	pkgconfig(libdrm) >= 2.4.113
BuildRequires:	pkgconfig(libpci)
BuildRequires:	pkgconfig(scdoc)

%description
%{summary}.

%prep
%autosetup -n %{name}-%{version} -p1

%build
%meson
%meson_build

%install
%meson_install

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%doc %{_mandir}/man1/%{name}.1*
