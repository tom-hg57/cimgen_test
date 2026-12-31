# SPDX-FileCopyrightText: 2026 SOGNO
#
# SPDX-License-Identifier: Apache-2.0

import pytest

from .generate import generate3, rel_path

CGMES3_SCHEMA = "../cgmes3.0/*.rdf"
NCP232_SCHEMA = "../ncp2.3.2/*.rdf"


@pytest.mark.parametrize(
    "lang, output, expected_hash",
    [
        ("cpp",           "_output/cpp/ncp232",           "h1:JkRBwYYWciE+tv12dVrwK5kosbYX21xnz7NZeDb9dY0="),
        ("go",            "_output/go/ncp232",            "h1:W9KHdEbw+eakHfKiMWQeINz2/0PEz++He9MhD1zOqBU="),
        ("java",          "_output/java/ncp232",          "h1:9AMYV238SpCkmS04QfQiohPr5JLMVbob647kmxKhZqM="),
        ("javadb",        "_output/javadb/ncp232",        "h1:r4248ClYfTE6D3wHEJVLWnakmtfwamOn37cwBSf1YZM="),
        ("js",            "_output/js/ncp232",            "h1:q4enaxnTbPbAA0KJii6moyBVr0/pN4UxhUAheGZo2rk="),
        ("proto",         "_output/proto/ncp232",         "h1:ps9iSb27m0QZYmi9f7CV1hBOCBnoRbQuX9aqHNyTBYY="),
        ("python",        "_output/python/ncp232",        "h1:eVBsiilIACYH5x8U05C13E/ZdbkBjZ+uZ8vMQSXTO7I="),
        ("python-simple", "_output/python-simple/ncp232", "h1:qaeFv243C4/iSQ6XRuCq/GDRunjjvAnzk4k57VKJ5SQ="),
    ],
)
def test_generate_cgmes3_ncp232(lang: str, output: str, expected_hash: str) -> None:
    actual_hash = generate3(lang, rel_path(CGMES3_SCHEMA) + "," + rel_path(NCP232_SCHEMA), rel_path(output))
    assert actual_hash == expected_hash
