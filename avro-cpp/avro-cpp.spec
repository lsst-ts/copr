Name:           avro-cpp
Version:        1.12.2
Release:        1%{?dist}
Summary:        Apache Avro C++ serialization library

License:        Apache-2.0
URL:            https://avro.apache.org
Source0:        https://github.com%{version}.tar.gz

BuildRequires:  cmake >= 3.20
BuildRequires:  gcc-c++
BuildRequires:  ninja-build
BuildRequires:  boost-devel
BuildRequires:  zlib-devel
BuildRequires:  snappy-devel
BuildRequires:  libzstd-devel

%description
Apache Avro is a data serialization system. This package contains the C++
runtime library and avrogencpp code generator.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       boost-devel

%description devel
Header files, pkg-config, and CMake configuration files for developing
applications with %{name}.

%prep
%autosetup -n avro-release-%{version} -p1

%build
pushd lang/c++
%cmake -G Ninja \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DBUILD_SHARED_LIBS=ON \
    -DAVRO_BUILD_TESTS=OFF \
    -DAVRO_BUILD_EXECUTABLES=ON
%cmake_build
popd

%install
pushd lang/c++
%cmake_install
popd

%files
%license LICENSE.txt
%doc README.md
%{_bindir}/avrogencpp
%{_libdir}/libavrocpp.so.*

%files devel
%{_includedir}/avro/
%{_libdir}/libavrocpp.so
%{_libdir}/cmake/avro-cpp/
%{_libdir}/pkgconfig/avro-cpp.pc

%changelog
* Mon Dec 21 2026 Petr Kubánek <petr.kubanek@noirlab.edu> - 1.12.2-1
- Initial EL9+ package for avro-cpp. Provided by Gemini AI.
