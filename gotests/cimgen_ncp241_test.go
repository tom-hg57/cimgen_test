// SPDX-FileCopyrightText: 2026 SOGNO
//
// SPDX-License-Identifier: Apache-2.0

package gotests

import (
	"testing"
)

func TestGenerateCgmes3ncp241(t *testing.T) {
	t.Parallel()
	const (
		CGMES3_SCHEMA = "../cgmes3.0/*.rdf"
		NCP241_SCHEMA = "../ncp2.4.1/*.rdf"
	)
	tests := []struct {
		lang         string
		output       string
		expectedHash string
	}{
		{"cpp", "_output/cpp/ncp241", "h1:ej37CTm5rnxfFH7Fka3E/iqw36gQpWR0rabMDq9ryvE="},
		{"go", "_output/go/ncp241", "h1:68pIIF6aFBxyLJthT0SJO2U9TJ8xlkdxSzvJmIvJPVg="},
		{"java", "_output/java/ncp241", "h1:rjzaBZAOK+t12OVpLkTHb0i0QsP6EEKt9DvlkEzSWoc="},
		{"javadb", "_output/javadb/ncp241", "h1:+wDwXsB6reyQFbuS7XlFGqHhNY327Ri8aLOw7LazId0="},
		{"js", "_output/js/ncp241", "h1:Gs5igNxCO1W2aShNBx2dGT4rErH0OjvTT+Gt+iYdo3w="},
		{"proto", "_output/proto/ncp241", "h1:KckIA/C/40Et4mR4HL8vRvVjFuov7Ck490zKm+sa4Ns="},
		{"python", "_output/python/ncp241", "h1:tOaKZxc9SYJJ4com8c72TSqoLQgowPHh/v/SXOwiS+w="},
		{"python-simple", "_output/python-simple/ncp241", "h1:tfLIDdQailPLl4gcqoyDo1hvUWweL5Bo+3k3r8TczUM="},
	}
	for _, tc := range tests {
		t.Run(tc.lang, func(t *testing.T) {
			t.Parallel()
			hash := generate3(t, tc.lang, CGMES3_SCHEMA+","+NCP241_SCHEMA, tc.output)
			if hash != tc.expectedHash {
				t.Errorf("hash mismatch:\nwant: %q\ngot:  %q", tc.expectedHash, hash)
			}
		})
	}
}
