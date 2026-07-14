#pragma once
#include <string>
#include <vector>

std::vector<std::string> chunk_text(const std::string& text, int chunk_size, int overlap);
std::string clean_text(const std::string& text);
