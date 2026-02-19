#
# Conditional build:
%bcond_without	doc	# Sphinx documentation
%bcond_with	tests	# unit tests (require test memcached running)

%define 	module	pylibmc
Summary:	Quick and small memcached cliend for Python
Summary(pl.UTF-8):	Mały i szybki klient memcsche dla Pythona
Name:		python3-%{module}
Version:	1.6.3
Release:	1
License:	BSD
Group:		Development/Languages/Python
#Source0Download: https://pypi.org/simple/pylibmc/
Source0:	https://files.pythonhosted.org/packages/source/p/pylibmc/%{module}-%{version}.tar.gz
# Source0-md5:	61403937af9bf00cc575aad9ea1e0193
URL:		https://pypi.org/project/pylibmc/
BuildRequires:	gcc >= 5:3.2
BuildRequires:	libmemcached-devel
BuildRequires:	python3-devel >= 1:3.6
# distutils.core
BuildRequires:	python3-setuptools
BuildRequires:	rpm-build >= 4.6
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
%if %{with doc}
BuildRequires:	sphinx-pdg-3 >= 1.3
%endif
BuildRequires:	zlib-devel
Requires:	python3-modules >= 1:3.6
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
pylibmc is a Python client for memcached written in C.

%description -l pl.UTF-8
pylibmc jest małym klientem Pythona dla biblioteki memcached,
napisanym w C.

%package apidocs
Summary:	API documentation for Python pylibmc module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona pylibmc
Group:		Documentation
BuildArch:	noarch

%description apidocs
API documentation for Python pylibmc module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona pylibmc.

%prep
%setup -q -n %{module}-%{version}

%build
%py3_build \
	--with-zlib

%if %{with tests}
PYTHONPATH=$(readlink -f build-3/lib.*) \
%{__python} -m unittest discover -s tests
%endif

%if %{with doc}
%{__make} -C docs \
	PYLIBMC_DIR=$(readlink -f build-3/lib.*) \
	SPHINXBUILD=sphinx-build-3
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE README.rst
%{py3_sitedir}/_pylibmc.cpython-*.so
%dir %{py3_sitedir}/pylibmc
%{py3_sitedir}/pylibmc/*.py
%{py3_sitedir}/pylibmc/__pycache__
%{py3_sitedir}/pylibmc-%{version}-py*.egg-info

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc docs/_build/html/{_images,_static,*.html,*.js}
%endif
