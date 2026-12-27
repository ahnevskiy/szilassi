// Package locale selects the language of human-readable command messages.
// Trial records, identifiers, files and numeric formats are language-independent.
package locale

import (
	"os"
	"strings"
)

var russian = strings.EqualFold(os.Getenv("SZILASSI_LANG"), "ru")

// Text returns an English message by default, or its Russian equivalent.
func Text(english, ru string) string {
	if russian {
		return ru
	}
	return english
}
