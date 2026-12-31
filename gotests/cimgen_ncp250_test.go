// SPDX-FileCopyrightText: 2026 SOGNO
//
// SPDX-License-Identifier: Apache-2.0

package gotests

import (
	"testing"
)

func TestGenerateCgmes3ncp250(t *testing.T) {
	t.Parallel()
	const (
		CGMES3_SCHEMA = "../cgmes3.0/*.rdf"
		NCP250_SCHEMA = "../ncp2.5.0/*.rdf"
	)
	tests := []struct {
		lang         string
		output       string
		expectedHash string
	}{
		{"cpp", "_output/cpp/ncp250", "h1:MUIRC5A2QS+Z6yvQHGs+1pMV4yOgDbKwRwxLOlXsGMs="},
		{"go", "_output/go/ncp250", "h1:jQ1qYvN4I7SVyn+R/S6YMtKZh/Fn2NgJSV/BrQXsir4="},
		{"java", "_output/java/ncp250", "h1:isa8Fpt1pZIePgztQpYLeNgGeflicccC3TMz1H7dP98="},
		{"javadb", "_output/javadb/ncp250", "h1:0TUURWnQf81/z2od1Coun33JzxJioGlTVmu8d7kUz94="},
		{"js", "_output/js/ncp250", "h1:YORRnp4WOkMAMfy59Edr+NBEtX39j1s9U2xVXBRuKLI="},
		{"proto", "_output/proto/ncp250", "h1:PRULImAYB/rVBoH+hr5dKlraf0ebE5QuKZIxlynHOp4="},
		{"python", "_output/python/ncp250", "h1:towahYZz+cjRmnCOz8kiCoOFsYSlzq91gn5JqrCTifg="},
		{"python-simple", "_output/python-simple/ncp250", "h1:mppZ1IrimuzPSCylYXCn3hQF+rpkU/gsM5E+pqaB7G8="},
	}
	for _, tc := range tests {
		t.Run(tc.lang, func(t *testing.T) {
			t.Parallel()
			hash := generate3(t, tc.lang, CGMES3_SCHEMA+","+NCP250_SCHEMA, tc.output)
			if hash != tc.expectedHash {
				t.Errorf("hash mismatch:\nwant: %q\ngot:  %q", tc.expectedHash, hash)
			}
		})
	}
}
