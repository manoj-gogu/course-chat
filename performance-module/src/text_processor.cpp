#include "text_processor.h"
#include <algorithm>
#include <cctype>
#include <regex>
#include <sstream>

std::string clean_text(const std::string& text) {
    std::string out = std::regex_replace(text, std::regex(R"(\s+)"), " ");
    out = std::regex_replace(out, std::regex(R"([^\x20-\x7E])"), "");
    std::transform(out.begin(), out.end(), out.begin(),
                   [](unsigned char c) { return std::tolower(c); });
    return out;
}

std::vector<std::string> chunk_text(const std::string& text, int chunk_size, int overlap) {
    std::istringstream ss(text);
    std::vector<std::string> words;
    std::string word;
    while (ss >> word)
        words.push_back(word);

    std::vector<std::string> chunks;
    int step = chunk_size - overlap;
    for (int i = 0; i < (int)words.size(); i += step) {
        int end = std::min(i + chunk_size, (int)words.size());
        std::ostringstream chunk;
        for (int j = i; j < end; ++j) {
            if (j > i) chunk << ' ';
            chunk << words[j];
        }
        chunks.push_back(chunk.str());
        if (end == (int)words.size()) break;
    }
    return chunks;
}
