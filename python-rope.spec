%define module rope

Name:           python-%{module}
Version:	1.14.0
Release:	1
Summary:        Python refactoring library
Source0:	https://github.com/python-rope/rope/archive/%{version}.tar.gz
License:        GPLv2
Group:          Development/Python
Url:            https://rope.sourceforge.net/
BuildArch:      noarch

BuildRequires:	pkgconfig(python)
BuildRequires:	python-setuptools

%description
Rope is a Python refactoring library. You can use rope as a library in other
IDEs.

%prep
%autosetup -p1 -n rope-1.14.0

%build
python setup.py build

%install
python setup.py install --root=%{buildroot}

%files
%doc COPYING README.rst docs/*
%{python3_sitelib}/rope*
