Name:           libschemaregistry
Version:        0.1.4
Release:        1%{?dist}
Summary:        C++ Schema Registry client library for Confluent Schema Registry

License:        Apache-2.0
URL:            https://github.com/confluentinc/libschemaregistry
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz

Patch0:         0001-fix-jsontest.patch
Patch1:         0002-fix-avro-cpp-target.patch

BuildRequires:  cmake >= 3.22
BuildRequires:  gcc-c++
BuildRequires:  ninja-build
BuildRequires:  git-core

# Core dependencies available in EL9 / EPEL 9
BuildRequires:  abseil-cpp-devel
BuildRequires:  openssl-devel

# Packages available from this repository.
BuildRequires:  abseil-cpp-devel
BuildRequires:  json-devel
BuildRequires:  cpr-devel
BuildRequires:  avro-cpp-devel
BuildRequires:  jsoncons-devel

%description
C++ client library for interacting with Confluent Schema Registry, providing
serializers and deserializers for Avro and JSON Schema without requiring vcpkg.

%package devel
Summary:        Development headers and CMake files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       abseil-cpp-devel
Requires:       openssl-devel

%description devel
Header files and CMake configuration files for developing applications that use
%{name}.

%prep
%autosetup -n %{name}-%{version} -p1

%build
%cmake -G Ninja \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DBUILD_SHARED_LIBS=ON \
    -DSCHEMAREGISTRY_WITH_AVRO=ON \
    -DSCHEMAREGISTRY_WITH_JSON=ON \
    -DSCHEMAREGISTRY_WITH_PROTOBUF=OFF \
    -DSCHEMAREGISTRY_WITH_RULES=OFF \
    -DSCHEMAREGISTRY_BUILD_TESTS=OFF \
    -DSCHEMAREGISTRY_BUILD_EXAMPLES=OFF
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_libdir}/libschemaregistry.so.0*

%files devel
%{_includedir}/schemaregistry/
%{_libdir}/libschemaregistry.so
%{_libdir}/cmake/schemaregistry/

%changelog
* Mon Dec 21 2026 Petr Kubánek <petr.kubanek@noirlab.org> - 0.1.0-1
- Initial EL9+ RPM package without Protobuf and Rules. Contributed by Gemini AI.
