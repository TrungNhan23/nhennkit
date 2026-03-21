#include "__PROJECT_NAME__/__PROJECT_NAME__.hpp"

#include <cstdlib>
#include <iostream>
#include <string>

int main() {
    const std::string actual = __PROJECT_NAME__::greet();
    const std::string expected = "hello from __PROJECT_NAME__";
    if (actual != expected) {
        std::cerr << "expected: " << expected << "\n";
        std::cerr << "actual:   " << actual << "\n";
        return EXIT_FAILURE;
    }
    std::cout << "test passed\n";
    return EXIT_SUCCESS;
}
