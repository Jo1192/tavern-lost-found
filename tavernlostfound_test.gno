package tavernlostfound

import (
	"strings"
	"testing"
)

func TestPostAndClaim(cur realm, t *testing.T) {
	id := Post(cross(cur), "Brass key", "Found near the tavern door", "alice")
	if id != 1 {
		t.Fatalf("expected first id 1, got %d", id)
	}
	if Count() != 1 || OpenCount() != 1 {
		t.Fatalf("expected 1 total / 1 open, got %d / %d", Count(), OpenCount())
	}
	Claim(cross(cur), id, "bob")
	if OpenCount() != 0 {
		t.Fatalf("expected 0 open after claim, got %d", OpenCount())
	}
}

func TestRenderListsAndShowsItem(cur realm, t *testing.T) {
	board := Render("")
	if !strings.Contains(board, "Tavern Lost & Found") {
		t.Fatalf("board missing heading: %s", board)
	}
	if !strings.Contains(board, "Brass key") {
		t.Fatalf("board missing posted item: %s", board)
	}
	one := Render("1")
	if !strings.Contains(one, "claimed by bob") {
		t.Fatalf("detail view missing claimant: %s", one)
	}
	missing := Render("999")
	if !strings.Contains(missing, "Not found") {
		t.Fatalf("expected not-found view, got: %s", missing)
	}
}
