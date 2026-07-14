cmake_minimum_required(VERSION 3.15)
project(text_processor)

set(CMAKE_CXX_STANDARD 17)

find_package(pybind11 REQUIRED)
find_package(Python3 REQUIRED COMPONENTS Interpreter Development)

pybind11_add_module(text_processor python_bindings/bindings.cpp)
target_include_directories(text_processor PRIVATE include)

install(TARGETS text_processor DESTINATION ${Python3_SITELIB})
