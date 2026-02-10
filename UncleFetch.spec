Name:           UncleFetch
Version:        1.0.0
Release:        1%{?dist}
Summary:        Display a cool Lambda logo in your terminal

License:        MIT
URL:            https://github.com/talellight/UncleFetch
Source0:        %{url}/archive/refs/heads/main.zip

BuildRequires:  python3
Requires:       python3

%description
UncleFetch is a fun terminal tool that displays a cool Lambda logo.
Perfect for showing off your terminal style!

%prep
%autosetup -n UncleFetch-main

%install
mkdir -p %{buildroot}%{_bindir}
install -m 755 main.py %{buildroot}%{_bindir}/unclefetch

%files
%{_bindir}/unclefetch
%doc README.md
%license LICENSE

%changelog
* Tue Feb 10 2026 Talellight - 1.0.0-1
- Initial package release
