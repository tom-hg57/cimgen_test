// SPDX-FileCopyrightText: 2026 SOGNO
//
// SPDX-License-Identifier: Apache-2.0

package gotests

import (
	"testing"
)

func TestGenerateCgmes3ncp220(t *testing.T) {
	t.Parallel()
	const (
		CGMES3_SCHEMA = "../cgmes3.0/*.rdf"
		NCP220_SCHEMA = "../ncp2.2.0/*.rdf"
	)
	tests := []struct {
		lang         string
		output       string
		expectedHash string
	}{
		{"cpp", "_output/cpp/ncp220", "h1:MY/e8ewiweWmXG1ENi68elRpvVKQlfBIZi8f/Yk8Gts="},
		{"go", "_output/go/ncp220", "h1:RZmZ+JjRHPL2MAOaBsuvlkI0bin84oV+2y8AvLaNrjw="},
		{"java", "_output/java/ncp220", "h1:e7WT3TEJsB3y87nbJpiJB992tZ/4mvKSb5hdxnt+vuo="},
		{"javadb", "_output/javadb/ncp220", "h1:2XuXuFSHz9hQAsfY0LnVptWOMyNRRghkoPPBbhgdgaM="},
		{"js", "_output/js/ncp220", "h1:TRR8RkINuMWhfnX+gKtvwbtXffpjvd3PgcKbrYDTsw0="},
		{"proto", "_output/proto/ncp220", "h1:Bmb7vnQRuHGq2Av0fMe+ZruRDp50PuiQo8xRIRyL9Rk="},
		{"python", "_output/python/ncp220", "h1:ac+GgesRlr39r2FShqZiQ0hAHY/rMDrNQReQCRUzcww="},
		{"python-simple", "_output/python-simple/ncp220", "h1:/nCAWGTS5QvBm4oy7m+nbvzQH2MuvpyM3wo0W+YkQVw="},
	}
	for _, tc := range tests {
		t.Run(tc.lang, func(t *testing.T) {
			t.Parallel()
			hash := generate3(t, tc.lang, CGMES3_SCHEMA+","+NCP220_SCHEMA, tc.output)
			if hash != tc.expectedHash {
				t.Errorf("hash mismatch:\nwant: %q\ngot:  %q", tc.expectedHash, hash)
			}
		})
	}
}
