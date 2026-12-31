# SPDX-FileCopyrightText: 2026 SOGNO
#
# SPDX-License-Identifier: Apache-2.0

import pytest

from .generate import generate3, rel_path

CGMES3_SCHEMA = "../cgmes3.0/*.rdf"
NCP230_SCHEMA = "../ncp2.3.0/*.rdf"


@pytest.mark.parametrize(
    "lang, output, expected_hash",
    [
        ("cpp",           "_output/cpp/ncp230",           "h1:1+Ikd00zlKmAzuTi2JWTM75cgsrac/zjdHnHudnTFHg="),
        ("go",            "_output/go/ncp230",            "h1:2paWWjclGD9TGfw3X1edrI2PYjYWykj4thypUGa2kWk="),
        ("java",          "_output/java/ncp230",          "h1:CBHhvMJ2IkfBI6BFaHJZKTP+jhN5bwUSwFez/PEkCq8="),
        ("javadb",        "_output/javadb/ncp230",        "h1:fu47Rh+cl4NsNjSVEI0kgimtnsRzMEXoW0qwKq/zII8="),
        ("js",            "_output/js/ncp230",            "h1:vkq0XI181oI9onRemR3dk+1DqKQfV7XH5mlPe8WmXPs="),
        ("proto",         "_output/proto/ncp230",         "h1:L1tGkIx3XlKcoag5qbdKw+CxRcl3S+aBSoVJMW7CYdk="),
        ("python",        "_output/python/ncp230",        "h1:FdCLpsmxNsE/e3HQPLq0Cx9n5Ggyj+x3nQUi1NONYPA="),
        ("python-simple", "_output/python-simple/ncp230", "h1:fppYzBBiSuKOipBot+Uh6t2kE47Xdi6SEcc0ZdYjaUQ="),
    ],
)
def test_generate_cgmes3_ncp230(lang: str, output: str, expected_hash: str) -> None:
    actual_hash = generate3(lang, rel_path(CGMES3_SCHEMA) + "," + rel_path(NCP230_SCHEMA), rel_path(output))
    assert actual_hash == expected_hash
