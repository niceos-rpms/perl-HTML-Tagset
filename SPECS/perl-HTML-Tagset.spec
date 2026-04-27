Name:           perl-HTML-Tagset
Version:        3.24
Release:        1%{?dist}
Summary:        HTML tagset for use in Perl
Summary(ru):    Набор HTML-тегов для использования в Perl
License:        Artistic-1.0-Perl
URL:            https://metacpan.org/pod/HTML::Tagset
Source0:        https://cpan.metacpan.org/authors/id/P/PE/PETDANCE/HTML-Tagset-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

Requires:       perl

%description
HTML::Tagset provides data and helper routines for working with sets of HTML
tags. It is commonly used by HTML parsers and generators to validate and
classify tags.

%description -l ru
HTML::Tagset — модуль Perl для работы с наборами HTML-тегов. Он предоставляет
данные и вспомогательные функции для проверки и обработки тегов, что полезно для
парсинга и генерации HTML-документов.

%prep
%setup -q -n HTML-Tagset-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%check
%{__make} test

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

%files -f %{name}.files
%doc Changes

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 3.24-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
