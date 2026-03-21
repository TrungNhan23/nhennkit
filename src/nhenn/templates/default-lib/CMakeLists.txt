cmake_minimum_required(VERSION 3.16)
project(__PROJECT_NAME__ LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

enable_testing()

add_library(__PROJECT_NAME__
    src/__PROJECT_NAME__.cpp
)

target_include_directories(__PROJECT_NAME__
    PUBLIC include
)

add_subdirectory(tests)
