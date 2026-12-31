# SPDX-FileCopyrightText: 2026 SOGNO
#
# SPDX-License-Identifier: Apache-2.0

import pytest

from .generate import generate3, rel_path

CGMES3_SCHEMA = "../cgmes3.0/*.rdf"
NCP240_SCHEMA = "../ncp2.4.0/*.rdf"


@pytest.mark.parametrize(
    "lang, output, expected_hash",
    [
        ("cpp",           "_output/cpp/ncp240",           "h1:fh1DmvPR77c7kjmO1aOC9LaeKauJ2f3oCla7b1GizLk="),
        ("go",            "_output/go/ncp240",            "h1:xXFLVrMA5wfF0uqpAu8qp/Jp2Ty8xh1AfWEjNgOJBHY="),
        ("java",          "_output/java/ncp240",          "h1:Ke68qyBFi1iQbk7X07PjpGN9+8LRxtHr/F2wyoCYsDI="),
        ("javadb",        "_output/javadb/ncp240",        "h1:1CHB1dKTGs1mV939EYLgu45rVaRGwvro5yiLFNoR47c="),
        ("js",            "_output/js/ncp240",            "h1:Gs5igNxCO1W2aShNBx2dGT4rErH0OjvTT+Gt+iYdo3w="),
        ("proto",         "_output/proto/ncp240",         "h1:al6ZTRORSBf9XJZ82eyf3xjbXDtN+dXR0f/xS+OEq5Y="),
        ("python",        "_output/python/ncp240",        "h1:tiTUjQg+rLki5F5t2XneUzY5LktTxiC9OF1nn1R7H8s="),
        ("python-simple", "_output/python-simple/ncp240", "h1:6GCEg3USY3vNnmhl7KegJ3SkONeDAHnTPXPFjAPpkHg="),
    ],
)
def test_generate_cgmes3_ncp240(lang: str, output: str, expected_hash: str) -> None:
    actual_hash = generate3(lang, rel_path(CGMES3_SCHEMA) + "," + rel_path(NCP240_SCHEMA), rel_path(output))
    assert actual_hash == expected_hash
