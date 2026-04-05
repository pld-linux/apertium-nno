Summary:	Norwegian Nynorsk language module for Apertium
Summary(pl.UTF-8):	Moduł języka norweskiego nynorsk dla Apertium
Name:		apertium-nno
Version:	1.4.1
Release:	1
License:	GPL v2+
Group:		Applications/Text
Source0:	https://github.com/apertium/%{name}/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	ba512087cbb08c3dd4b7b4b9c5e35738
URL:		https://www.apertium.org/
BuildRequires:	apertium-devel >= 3.6.0
BuildRequires:	autoconf >= 2.52
BuildRequires:	automake
BuildRequires:	lttoolbox-devel >= 3.5.0
BuildRequires:	pkgconfig
BuildRequires:	vislcg3-devel >= 1.3.0
Requires:	apertium >= 3.6.0
Requires:	lttoolbox >= 3.5.0
Requires:	vislcg3 >= 1.3.0
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%undefine	_debugsource_packages

%description
Apertium monolingual language module for Norwegian Nynorsk. Provides
morphological analysis and generation for use by Apertium language
pairs.

%description -l pl.UTF-8
Moduł jednojęzyczny Apertium dla języka norweskiego nynorsk. Zapewnia
analizę i generację morfologiczną do użytku przez pary językowe
Apertium.

%prep
%setup -q

%build
%{__aclocal}
%{__autoconf}
%{__automake}
%configure

%{__make}

%install
rm -rf $RPM_BUILD_ROOT
%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog NEWS README
%{_datadir}/apertium/%{name}
%{_datadir}/pkgconfig/%{name}.pc
