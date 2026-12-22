Name:           cpr
Version:        1.12.0
Release:        1%{?dist}
Summary:        C++ Requests: Curl for People, a spiritual port of Python Requests

License:        MIT
URL:            https://github.com/libcpr/cpr
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz

BuildRequires:  cmake >= 3.15
BuildRequires:  gcc-c++
BuildRequires:  ninja-build
BuildRequires:  libcurl-devel
BuildRequires:  openssl-devel

%description
C++ Requests is a simple wrapper around libcurl inspired by the Python
Requests project.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       libcurl-devel

%description devel
Header files and CMake configuration files for developing applications with %{name}.

%prep
%autosetup -n %{name}-%{version} -p1

%build
%cmake -G Ninja \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DBUILD_SHARED_LIBS=ON \
    -DCPR_USE_SYSTEM_CURL=ON \
    -DCPR_BUILD_TESTS=OFF
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_libdir}/libcpr.so.1*

%files devel
%{_includedir}/cpr/
%{_libdir}/libcpr.so
%{_libdir}/cmake/cpr/

%changelog
* Mon Dec 21 2026 Petr Kubánek <petr.kubanek@noirlab.edu> - 1.12.0-1
- Initial EL9+ package for cpr, provided by Gemini AI.
