#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include "../src/text_processor.cpp"

namespace py = pybind11;

PYBIND11_MODULE(text_processor, m) {
    m.doc() = "C++ text processing module for Course Chat";
    m.def("clean_text", &clean_text, "Normalize and clean text", py::arg("text"));
    m.def("chunk_text", &chunk_text, "Split text into overlapping chunks",
          py::arg("text"), py::arg("chunk_size") = 200, py::arg("overlap") = 20);
}
