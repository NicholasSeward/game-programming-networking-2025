cmake_minimum_required(VERSION 3.21)

project(game-programming-networking LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Enable folder grouping in IDEs
set_property(GLOBAL PROPERTY USE_FOLDERS ON)

# Rely on vcpkg toolchain file from presets; ensure manifest mode
if(NOT DEFINED ENV{VCPKG_FEATURE_FLAGS})
	set(ENV{VCPKG_FEATURE_FLAGS} "manifests")
endif()

find_package(Boost CONFIG REQUIRED COMPONENTS system)

add_executable(game_programming_networking
	src/main.cpp
)

target_link_libraries(game_programming_networking PRIVATE Boost::system)
if(WIN32)
	target_link_libraries(game_programming_networking PRIVATE ws2_32)
endif()

if(MSVC)
	target_compile_options(game_programming_networking PRIVATE /W4 /permissive-)
else()
	target_compile_options(game_programming_networking PRIVATE -Wall -Wextra -Wpedantic)
endif()

