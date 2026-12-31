// SPDX-FileCopyrightText: 2026 SOGNO
//
// SPDX-License-Identifier: Apache-2.0

package gotests

import (
	"log/slog"
	"os"
	"testing"

	cimgen "github.com/sogno-platform/cimgen"
	"golang.org/x/mod/sumdb/dirhash"
)

const (
	CGMES2 = "cgmes_v2_4_15"
	CGMES3 = "cgmes_v3_0_0"
)

func init() {
	logLevel := slog.LevelInfo
	envLevel := os.Getenv("CIMGEN_LOG_LEVEL")
	if envLevel == "" {
		envLevel = os.Getenv("LOG_LEVEL")
	}
	var envErr error
	if envLevel != "" {
		envErr = logLevel.UnmarshalText([]byte(envLevel))
	}
	slog.SetDefault(slog.New(slog.NewTextHandler(os.Stderr, &slog.HandlerOptions{Level: logLevel})))
	if envErr != nil {
		slog.Warn("invalid log level in environment variable, fallback to current level", "value", envLevel, "error", envErr)
	}
}

func generate2(t *testing.T, lang, schema, output string) string {
	return generate(t, lang, CGMES2, schema, output)
}

func generate3(t *testing.T, lang, schema, output string) string {
	return generate(t, lang, CGMES3, schema, output)
}

func generate(t *testing.T, lang, version, schema, output string) string {
	t.Helper()
	t.Logf("Start CIM code generation for %s and version %s", lang, version)

	t.Logf("Schema pattern: %s", schema)
	t.Logf("Generated source files in: %s", output)

	cimSpec := cimgen.NewCIMSpecification(version)
	if err := cimSpec.ImportCIMSchemaFiles(schema); err != nil {
		t.Fatalf("Failed to import CIM schema files: %v", err)
	}

	if err := cimSpec.CimGenerate(lang, output); err != nil {
		t.Fatalf("Failed to generate %s code: %v", lang, err)
	}

	hash, err := dirhash.HashDir(output, "", dirhash.Hash1)
	if err != nil {
		t.Fatalf("HashDir failed: %v", err)
	}
	return hash
}
