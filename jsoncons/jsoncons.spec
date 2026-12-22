Name:           jsoncons
Version:        1.3.2
Release:        1%{?dist}
Summary:        C++ header-only library for JSON and JSON-like data formats

License:        BSL-1.0
URL:            https://github.com/danielaparker/jsoncons
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  cmake >= 3.15
BuildRequires:  gcc-c++
BuildRequires:  ninja-build

%description
jsoncons is a C++, header-only library for constructing JSON and JSON-like
data formats such as CBOR, MessagePack, BSON, and JSON Schema.

%package devel
Summary:        Development headers and CMake files for %{name}
Provides:       %{name}-static = %{version}-%{release}

%description devel
Header files and CMake configuration files for %{name}.

%prep
%autosetup -n %{name}-%{version} -p1

%build
%cmake -G Ninja \
    -DJSONCONS_BUILD_TESTS=OFF
%cmake_build

%install
%cmake_install

%files devel
%license LICENSE
%doc README.md
%{_includedir}/jsoncons/
%{_includedir}/jsoncons_ext/
%{_datadir}/cmake/jsoncons/

%changelog
* Mon Dec 21 2026 Petr Kubánek <petr.kubanek@noirlab.edu> - 1.3.2-1
- Initial EL9+ package for jsoncons. Provided by Gemini AI.
