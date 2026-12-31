// SPDX-FileCopyrightText: 2026 SOGNO
//
// SPDX-License-Identifier: Apache-2.0

package gotests

import (
	"testing"
)

func TestGenerateCgmes3ncp232(t *testing.T) {
	t.Parallel()
	const (
		CGMES3_SCHEMA = "../cgmes3.0/*.rdf"
		NCP232_SCHEMA = "../ncp2.3.2/*.rdf"
	)
	tests := []struct {
		lang         string
		output       string
		expectedHash string
	}{
		{"cpp", "_output/cpp/ncp232", "h1:JkRBwYYWciE+tv12dVrwK5kosbYX21xnz7NZeDb9dY0="},
		{"go", "_output/go/ncp232", "h1:W9KHdEbw+eakHfKiMWQeINz2/0PEz++He9MhD1zOqBU="},
		{"java", "_output/java/ncp232", "h1:9AMYV238SpCkmS04QfQiohPr5JLMVbob647kmxKhZqM="},
		{"javadb", "_output/javadb/ncp232", "h1:r4248ClYfTE6D3wHEJVLWnakmtfwamOn37cwBSf1YZM="},
		{"js", "_output/js/ncp232", "h1:q4enaxnTbPbAA0KJii6moyBVr0/pN4UxhUAheGZo2rk="},
		{"proto", "_output/proto/ncp232", "h1:ps9iSb27m0QZYmi9f7CV1hBOCBnoRbQuX9aqHNyTBYY="},
		{"python", "_output/python/ncp232", "h1:eVBsiilIACYH5x8U05C13E/ZdbkBjZ+uZ8vMQSXTO7I="},
		{"python-simple", "_output/python-simple/ncp232", "h1:qaeFv243C4/iSQ6XRuCq/GDRunjjvAnzk4k57VKJ5SQ="},
	}
	for _, tc := range tests {
		t.Run(tc.lang, func(t *testing.T) {
			t.Parallel()
			hash := generate3(t, tc.lang, CGMES3_SCHEMA+","+NCP232_SCHEMA, tc.output)
			if hash != tc.expectedHash {
				t.Errorf("hash mismatch:\nwant: %q\ngot:  %q", tc.expectedHash, hash)
			}
		})
	}
}
