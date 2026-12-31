# SPDX-FileCopyrightText: 2026 SOGNO
#
# SPDX-License-Identifier: Apache-2.0

import pytest

from .generate import generate3, rel_path

CGMES3_SCHEMA = "../cgmes3.0/*.rdf"
NCP241_SCHEMA = "../ncp2.4.1/*.rdf"


@pytest.mark.parametrize(
    "lang, output, expected_hash",
    [
        ("cpp",           "_output/cpp/ncp241",           "h1:ej37CTm5rnxfFH7Fka3E/iqw36gQpWR0rabMDq9ryvE="),
        ("go",            "_output/go/ncp241",            "h1:68pIIF6aFBxyLJthT0SJO2U9TJ8xlkdxSzvJmIvJPVg="),
        ("java",          "_output/java/ncp241",          "h1:rjzaBZAOK+t12OVpLkTHb0i0QsP6EEKt9DvlkEzSWoc="),
        ("javadb",        "_output/javadb/ncp241",        "h1:+wDwXsB6reyQFbuS7XlFGqHhNY327Ri8aLOw7LazId0="),
        ("js",            "_output/js/ncp241",            "h1:Gs5igNxCO1W2aShNBx2dGT4rErH0OjvTT+Gt+iYdo3w="),
        ("proto",         "_output/proto/ncp241",         "h1:KckIA/C/40Et4mR4HL8vRvVjFuov7Ck490zKm+sa4Ns="),
        ("python",        "_output/python/ncp241",        "h1:tOaKZxc9SYJJ4com8c72TSqoLQgowPHh/v/SXOwiS+w="),
        ("python-simple", "_output/python-simple/ncp241", "h1:tfLIDdQailPLl4gcqoyDo1hvUWweL5Bo+3k3r8TczUM="),
    ],
)
def test_generate_cgmes3_ncp241(lang: str, output: str, expected_hash: str) -> None:
    actual_hash = generate3(lang, rel_path(CGMES3_SCHEMA) + "," + rel_path(NCP241_SCHEMA), rel_path(output))
    assert actual_hash == expected_hash
