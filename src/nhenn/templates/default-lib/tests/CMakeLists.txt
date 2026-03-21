add_executable(test___PROJECT_NAME__
    test___PROJECT_NAME__.cpp
)

target_link_libraries(test___PROJECT_NAME__
    PRIVATE __PROJECT_NAME__
)

add_test(NAME test___PROJECT_NAME__ COMMAND test___PROJECT_NAME__)
