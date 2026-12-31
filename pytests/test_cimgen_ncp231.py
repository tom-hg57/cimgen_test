# SPDX-FileCopyrightText: 2026 SOGNO
#
# SPDX-License-Identifier: Apache-2.0

import pytest

from .generate import generate3, rel_path

CGMES3_SCHEMA = "../cgmes3.0/*.rdf"
NCP231_SCHEMA = "../ncp2.3.1/*.rdf"


@pytest.mark.parametrize(
    "lang, output, expected_hash",
    [
        ("cpp",           "_output/cpp/ncp231",           "h1:u03TMUyvm6tfSMqRBju9KfNUOiv44PAfh4i6PUGMbUg="),
        ("go",            "_output/go/ncp231",            "h1:V0nN3OHdHW3t97iwspc2KaYDfHA+4txFUW8Zp/HoE80="),
        ("java",          "_output/java/ncp231",          "h1:w3HFni5z5DKLwdZeP3siFzKeJcVAYUG39Dr7lC8+3ZE="),
        ("javadb",        "_output/javadb/ncp231",        "h1:pK6JZEdVmc5H156OEvZE/hQYyhLHaCKEHbdP8JFRYXI="),
        ("js",            "_output/js/ncp231",            "h1:Ssjd9ermdWZzCzDkjn0BR01UElx5HssTYQd42Sw6f9Y="),
        ("proto",         "_output/proto/ncp231",         "h1:S/RRe4rcrVDbALzWTR4Ruart3GdIlMQXMsW6PNbyiQ4="),
        ("python",        "_output/python/ncp231",        "h1:l5aIfHo08/xvAlJAIvCwBQzTEJxHs2sRCyb+ZzTmVNc="),
        ("python-simple", "_output/python-simple/ncp231", "h1:tjnIkwhRwGARzEDcuDnVWE8MbRHXJEYQKG7CgxxiUY8="),
    ],
)
def test_generate_cgmes3_ncp231(lang: str, output: str, expected_hash: str) -> None:
    actual_hash = generate3(lang, rel_path(CGMES3_SCHEMA) + "," + rel_path(NCP231_SCHEMA), rel_path(output))
    assert actual_hash == expected_hash
