# SPDX-FileCopyrightText: 2026 SOGNO
#
# SPDX-License-Identifier: Apache-2.0

import pytest

from .generate import generate2, generate3, rel_path

CGMES2a_SCHEMA = "../OLD_CGMES_SCHEMAS/CGMES_2.4.13_18DEC2013/*.rdf"
CGMES2b_SCHEMA = "../OLD_CGMES_SCHEMAS/CGMES_2.4.15_16FEB2016/*.rdf"
CGMES2_SCHEMA  = "../OLD_CGMES_SCHEMAS/CGMES_2.4.15_27JAN2020/*.rdf"
CGMES3_SCHEMA  = "../OLD_CGMES_SCHEMAS/CGMES_3.0.0/*.rdf"


@pytest.mark.parametrize(
    "lang, schema, output, expected_hash",
    [
        ("cpp",           CGMES2a_SCHEMA, "_output/cpp/old2a",           "h1:r4c9ud8NR36nEQz5lUHB6b7Edr59JK6em605Jb2wZhE="),
        ("go",            CGMES2a_SCHEMA, "_output/go/old2a",            "h1:frvgUVBCzC8YBduelWHw5Xp73MvDpeyhRH65zuO8+6E="),
        ("java",          CGMES2a_SCHEMA, "_output/java/old2a",          "h1:tzYJkrL/vjMvl1DwufNQ7lurX1gY/UF/W1iK4gBvcpc="),
        ("javadb",        CGMES2a_SCHEMA, "_output/javadb/old2a",        "h1:Ah/ODqYSjkPxRTzsBhnUIAqflHkbcIK5wDYSQ0VtcdQ="),
        ("js",            CGMES2a_SCHEMA, "_output/js/old2a",            "h1:OyjUk3p5D20rQegdyNzOLj0DQZDrUFU/LVaAD+UAQLM="),
        ("proto",         CGMES2a_SCHEMA, "_output/proto/old2a",         "h1:kZoFN6T7ACjKlceIxpgkE/c0WSb/7JJD19yCA5tlI/c="),
        ("python",        CGMES2a_SCHEMA, "_output/python/old2a",        "h1:h90cNhyQVjnu8MDTsdVYBrY2JtPYTsQzYSCAjCZippU="),
        ("python-simple", CGMES2a_SCHEMA, "_output/python-simple/old2a", "h1:Jxg5d8qrmCRSc2sQc9YkHpZPrf2yUIiRcfjs4hy9dkg="),
        ("cpp",           CGMES2b_SCHEMA, "_output/cpp/old2b",           "h1:jf8Wo3IY8zCIn7AFYWqXdfdnFEvLvPAFo0kRSIVxIKo="),
        ("go",            CGMES2b_SCHEMA, "_output/go/old2b",            "h1:EZpxKYkaqD8kwjU169jKWcDesFJXbSQNM9bGMu9H7xM="),
        ("java",          CGMES2b_SCHEMA, "_output/java/old2b",          "h1:LVMt0lGaH2TuycT1eegnM0U8BvflGSW7psizJdulGcc="),
        ("javadb",        CGMES2b_SCHEMA, "_output/javadb/old2b",        "h1:05Zf1uuQyBi7rcYYaSf3KqIxZw3sp0R85hMl5J9WYVQ="),
        ("js",            CGMES2b_SCHEMA, "_output/js/old2b",            "h1:v+3cZ1u52g+PpJSVogaJeGqJGFRlezewXq5GmveZqg4="),
        ("proto",         CGMES2b_SCHEMA, "_output/proto/old2b",         "h1:RuZMlCfpcFB8qWL6tF5D6GQjOuUIfjksTvJzi9tQWwU="),
        ("python",        CGMES2b_SCHEMA, "_output/python/old2b",        "h1:Nh5Sy92vcW8QnlF6d3/tg4x7tbxoGpPFfaLRJ1qhy9U="),
        ("python-simple", CGMES2b_SCHEMA, "_output/python-simple/old2b", "h1:2AX++JT13M8Ekh1u9MkNVhPZZj0TAhgdpirhBMIpR18="),
        ("cpp",           CGMES2_SCHEMA,  "_output/cpp/old2",            "h1:Rc8xacuSe0TO0MM3fUeT3cHwVubP+ztqJbc8Jfc4yxQ="),
        ("go",            CGMES2_SCHEMA,  "_output/go/old2",             "h1:CxewZkO7yhbxlKrKZDS0Gobcfv0J2iw1LeSjF8wDDcY="),
        ("java",          CGMES2_SCHEMA,  "_output/java/old2",           "h1:bJ+Rlz5PizXVgNrfPxpr9C+fM4Xs9mE9DWdG+bPPc4o="),
        ("javadb",        CGMES2_SCHEMA,  "_output/javadb/old2",         "h1:AIDXr4bVrR+vK21tobiECQFNMWDEdPyMWDdZPRAD9mg="),
        ("js",            CGMES2_SCHEMA,  "_output/js/old2",             "h1:v+3cZ1u52g+PpJSVogaJeGqJGFRlezewXq5GmveZqg4="),
        ("proto",         CGMES2_SCHEMA,  "_output/proto/old2",          "h1:RuZMlCfpcFB8qWL6tF5D6GQjOuUIfjksTvJzi9tQWwU="),
        ("python",        CGMES2_SCHEMA,  "_output/python/old2",         "h1:uYRI7roWMxi86r4OEl/j36VLZZrpB3iGI9mnBMlxgGg="),
        ("python-simple", CGMES2_SCHEMA,  "_output/python-simple/old2",  "h1:2AX++JT13M8Ekh1u9MkNVhPZZj0TAhgdpirhBMIpR18="),
    ],
)
def test_generate_cgmes2old(lang: str, schema: str, output: str, expected_hash: str) -> None:
    actual_hash = generate2(lang, rel_path(schema), rel_path(output))
    assert actual_hash == expected_hash


@pytest.mark.parametrize(
    "lang, schema, output, expected_hash",
    [
        ("cpp",           CGMES3_SCHEMA,  "_output/cpp/old3",           "h1:U4UZd6fj1EcP71kizOAKxL73FhIG4M6k3wVoZpdKMj0="),
        ("go",            CGMES3_SCHEMA,  "_output/go/old3",            "h1:VgSwzOxFbLAR7kXnWcMVI60tZq3tUhqujVMqIq5GClI="),
        ("java",          CGMES3_SCHEMA,  "_output/java/old3",          "h1:4tk15exwLuE4hhGpIgW2E/oGjyqpUEb9HDKV0GgrBPQ="),
        ("javadb",        CGMES3_SCHEMA,  "_output/javadb/old3",        "h1:vZwzkxigs8ekskPyjLBfla7OFaO1H2O5M0sQuxf4ZCI="),
        ("js",            CGMES3_SCHEMA,  "_output/js/old3",            "h1:vpLQQ+OAx5abrFUNlfi+gtNp+wrR3Hr5morrbQ2R5mM="),
        ("proto",         CGMES3_SCHEMA,  "_output/proto/old3",         "h1:N4zqmLcO6ltWBDf6KQW1N2L9XJxY8mGj84AxfUE+ff8="),
        ("python",        CGMES3_SCHEMA,  "_output/python/old3",        "h1:kP3xlAn7WGZ4TpSX9GqMFSJAJQztndbvbh76qX18TAo="),
        ("python-simple", CGMES3_SCHEMA,  "_output/python-simple/old3", "h1:DPLdtr9BciDEtN5IZU5xrkLmYPJ7GU1+4Vyyhopmmqg="),
    ],
)
def test_generate_cgmes3old(lang: str, schema: str, output: str, expected_hash: str) -> None:
    actual_hash = generate3(lang, rel_path(schema), rel_path(output))
    assert actual_hash == expected_hash
