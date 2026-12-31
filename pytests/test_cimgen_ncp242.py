# SPDX-FileCopyrightText: 2026 SOGNO
#
# SPDX-License-Identifier: Apache-2.0

import pytest

from .generate import generate3, rel_path

CGMES3_SCHEMA = "../cgmes3.0/*.rdf"
NCP242_SCHEMA = "../ncp2.4.2/*.rdf"


@pytest.mark.parametrize(
    "lang, output, expected_hash",
    [
        ("cpp",           "_output/cpp/ncp242",           "h1:7QNGrbK62DGpYv3u2N6wa2040wRPwS0LhJFWJdwXsfc="),
        ("go",            "_output/go/ncp242",            "h1:IgZqctOlHs/ObdGyEu6zP9ZJP1U7o92iQeMntmmJh98="),
        ("java",          "_output/java/ncp242",          "h1:Zx73y5cT2voeTh2D/Ec24eddCpfZfKytdI45mY1gM+8="),
        ("javadb",        "_output/javadb/ncp242",        "h1:g/YhVj12SIc+oiB5+8xdJaGfM58FLQkalKGrKUF/xUI="),
        ("js",            "_output/js/ncp242",            "h1:kMODlKFXaJ5qxYQ1LApvbU6b5cVZTAxiAfn5v1vnfL8="),
        ("proto",         "_output/proto/ncp242",         "h1:rGF+dVT/Zo2++7SKvnguMuaRDRM/FOI6t0X6AOrizwU="),
        ("python",        "_output/python/ncp242",        "h1:AvTNcN4JwBwd1RADeOvuXSJtZ35krEbkfXkTa2SUZUI="),
        ("python-simple", "_output/python-simple/ncp242", "h1:veCTKZwOYtgH2aIBwp0IiHboxLkoG9f8piKuXkSMYgY="),
    ],
)
def test_generate_cgmes3_ncp242(lang: str, output: str, expected_hash: str) -> None:
    actual_hash = generate3(lang, rel_path(CGMES3_SCHEMA) + "," + rel_path(NCP242_SCHEMA), rel_path(output))
    assert actual_hash == expected_hash
