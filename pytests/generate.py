# SPDX-FileCopyrightText: 2026 SOGNO
#
# SPDX-License-Identifier: Apache-2.0

import base64
import hashlib
import os
from pathlib import Path

from cimgen.cimgen import cim_generate
from cimgen.languages.cpp import lang_pack as cpp_lang_pack
from cimgen.languages.go import lang_pack as go_lang_pack
from cimgen.languages.java import lang_pack as java_lang_pack
from cimgen.languages.javadb import lang_pack as javadb_lang_pack
from cimgen.languages.js import lang_pack as js_lang_pack
from cimgen.languages.proto import lang_pack as proto_lang_pack
from cimgen.languages.python import lang_pack as python_lang_pack
from cimgen.languages.python_simple import lang_pack as python_simple_lang_pack

TEST_DIR = Path(__file__).parent
CGMES2 = "cgmes_v2_4_15"
CGMES3 = "cgmes_v3_0_0"


def generate2(lang: str, schema: str, output: str) -> str:
    return generate(lang, CGMES2, schema, output)


def generate3(lang: str, schema: str, output: str) -> str:
    return generate(lang, CGMES3, schema, output)


def generate(lang: str, version: str, schema: str, output: str) -> str:
    """CIM code generation test"""
    print(f"Schema: {schema}")
    print(f"Generated source files in: {output}")

    if lang == "cpp":
        lang_pack = cpp_lang_pack
    elif lang == "go":
        lang_pack = go_lang_pack
    elif lang == "java":
        lang_pack = java_lang_pack
    elif lang == "javadb":
        lang_pack = javadb_lang_pack
    elif lang == "js":
        lang_pack = js_lang_pack
    elif lang == "proto":
        lang_pack = proto_lang_pack
    elif lang == "python":
        lang_pack = python_lang_pack
    elif lang == "python-simple":
        lang_pack = python_simple_lang_pack
    else:
        raise ValueError(f"Unknown language: {lang}")

    cim_generate(schema, output, version, lang_pack)
    return _compute_dirhash_h1(output)


def rel_path(path: str) -> str:
    """Get the relative path to the current directory for a path relative to this test file.

    :param path:  Path relative to this test file
    :return:      Path relative to the current directory
    """
    return os.path.relpath(TEST_DIR / path, ".")


def _compute_dirhash_h1(dir: str) -> str:
    """Python implementatation of Go's dirhash.Hash1 (golang.org/x/mod/sumdb/dirhash)"""
    files_dict: dict[str, Path] = {}
    for file in Path(dir).rglob("*"):
        if file.is_file():
            rel_path: str = str(file.relative_to(dir).as_posix())
            files_dict[rel_path] = file

    lines: list[str] = []
    for rel_path, file in sorted(files_dict.items()):
        content = file.read_bytes()
        hash = hashlib.sha256(content).hexdigest()
        lines.append(f"{hash}  {rel_path}\n")

    summary = "".join(lines).encode("utf-8")
    top_hash = base64.b64encode(hashlib.sha256(summary).digest()).decode("ascii")
    return f"h1:{top_hash}"
