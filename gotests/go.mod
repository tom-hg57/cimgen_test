// SPDX-FileCopyrightText: 2026 SOGNO
//
// SPDX-License-Identifier: Apache-2.0

module gotests

go 1.26.0

require (
	github.com/sogno-platform/cimgen v0.0.0-00010101000000-000000000000
	golang.org/x/mod v0.43.0
)

require golang.org/x/net v0.63.0 // indirect

replace github.com/sogno-platform/cimgen => ../../cimgen-go
