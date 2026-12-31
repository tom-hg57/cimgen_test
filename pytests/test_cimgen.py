# SPDX-FileCopyrightText: 2026 SOGNO
#
# SPDX-License-Identifier: Apache-2.0

import pytest

from .generate import generate2, generate3, rel_path

CGMES2_SCHEMA = "../cgmes2.4/*.rdf"
CGMES3_SCHEMA = "../cgmes3.0/*.rdf"


@pytest.mark.parametrize(
    "lang, output, expected_hash",
    [
		("cpp",           "_output/cpp/v2",           "h1:Rc8xacuSe0TO0MM3fUeT3cHwVubP+ztqJbc8Jfc4yxQ="),
		("go",            "_output/go/v2",            "h1:CxewZkO7yhbxlKrKZDS0Gobcfv0J2iw1LeSjF8wDDcY="),
		("java",          "_output/java/v2",          "h1:bJ+Rlz5PizXVgNrfPxpr9C+fM4Xs9mE9DWdG+bPPc4o="),
		("javadb",        "_output/javadb/v2",        "h1:AIDXr4bVrR+vK21tobiECQFNMWDEdPyMWDdZPRAD9mg="),
		("js",            "_output/js/v2",            "h1:v+3cZ1u52g+PpJSVogaJeGqJGFRlezewXq5GmveZqg4="),
		("proto",         "_output/proto/v2",         "h1:RuZMlCfpcFB8qWL6tF5D6GQjOuUIfjksTvJzi9tQWwU="),
		("python",        "_output/python/v2",        "h1:uYRI7roWMxi86r4OEl/j36VLZZrpB3iGI9mnBMlxgGg="),
		("python-simple", "_output/python-simple/v2", "h1:2AX++JT13M8Ekh1u9MkNVhPZZj0TAhgdpirhBMIpR18="),
    ],
)
def test_generate2(lang: str, output: str, expected_hash: str) -> None:
    actual_hash = generate2(lang, rel_path(CGMES2_SCHEMA), rel_path(output))
    assert actual_hash == expected_hash


@pytest.mark.parametrize(
    "lang, output, expected_hash",
    [
		("cpp",           "_output/cpp/v3",           "h1:U4UZd6fj1EcP71kizOAKxL73FhIG4M6k3wVoZpdKMj0="),
		("go",            "_output/go/v3",            "h1:VgSwzOxFbLAR7kXnWcMVI60tZq3tUhqujVMqIq5GClI="),
		("java",          "_output/java/v3",          "h1:4tk15exwLuE4hhGpIgW2E/oGjyqpUEb9HDKV0GgrBPQ="),
		("javadb",        "_output/javadb/v3",        "h1:vZwzkxigs8ekskPyjLBfla7OFaO1H2O5M0sQuxf4ZCI="),
		("js",            "_output/js/v3",            "h1:vpLQQ+OAx5abrFUNlfi+gtNp+wrR3Hr5morrbQ2R5mM="),
		("proto",         "_output/proto/v3",         "h1:N4zqmLcO6ltWBDf6KQW1N2L9XJxY8mGj84AxfUE+ff8="),
		("python",        "_output/python/v3",        "h1:kP3xlAn7WGZ4TpSX9GqMFSJAJQztndbvbh76qX18TAo="),
		("python-simple", "_output/python-simple/v3", "h1:DPLdtr9BciDEtN5IZU5xrkLmYPJ7GU1+4Vyyhopmmqg="),
    ],
)
def test_generate3(lang: str, output: str, expected_hash: str) -> None:
    actual_hash = generate3(lang, rel_path(CGMES3_SCHEMA), rel_path(output))
    assert actual_hash == expected_hash
