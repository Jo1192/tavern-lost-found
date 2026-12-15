"""Python mirror of tavernlostfound.gno logic.

The Gno toolchain is not installed on this VM, so this mirror exists to
exercise the exact same rules (validation caps, claim-once, counts,
Render output shape) with the standard library. It is a test aid, not
part of the on-chain submission.
"""

MAX_TITLE, MAX_DESC, MAX_NAME = 80, 280, 40


class Board:
    def __init__(self):
        self.items = []
        self.next_id = 1

    def post(self, title, desc, poster):
        title, desc, poster = title.strip(), desc.strip(), poster.strip()
        if not title or len(title) > MAX_TITLE:
            raise ValueError("title must be 1-80 characters")
        if not desc or len(desc) > MAX_DESC:
            raise ValueError("description must be 1-280 characters")
        if not poster or len(poster) > MAX_NAME:
            raise ValueError("poster must be 1-40 characters")
        item = {"id": self.next_id, "title": title, "desc": desc,
                "poster": poster, "claimed": False, "claimant": ""}
        self.next_id += 1
        self.items.append(item)
        return item["id"]

    def claim(self, item_id, claimant):
        claimant = claimant.strip()
        if not claimant or len(claimant) > MAX_NAME:
            raise ValueError("claimant must be 1-40 characters")
        for it in self.items:
            if it["id"] == item_id:
                if it["claimed"]:
                    raise ValueError("item already claimed")
                it["claimed"], it["claimant"] = True, claimant
                return
        raise ValueError("item not found")

    def count(self):
        return len(self.items)

    def open_count(self):
        return sum(1 for it in self.items if not it["claimed"])

    @staticmethod
    def _sanitize(s):
        return s.replace("|", "/").replace("\n", " ").replace("\r", " ")

    def render(self, path=""):
        if path:
            try:
                wanted = int(path)
            except ValueError:
                wanted = None
            for it in self.items:
                if it["id"] == wanted:
                    status = (f"claimed by {self._sanitize(it['claimant'])}"
                              if it["claimed"] else "open")
                    return (f"# Item {it['id']}: {self._sanitize(it['title'])}\n\n"
                            f"{self._sanitize(it['desc'])}\n\n"
                            f"- Posted by: {self._sanitize(it['poster'])}\n"
                            f"- Status: {status}\n")
            return "# Not found\n\nNo item with that id.\n"
        out = ("# Tavern Lost & Found\n\n"
               f"Total notices: {self.count()} | Open: {self.open_count()}\n\n")
        if not self.items:
            return out + "_No notices yet. Be the first to post one._\n"
        out += "| ID | Title | Posted by | Status |\n|---|---|---|---|\n"
        for it in self.items:
            status = (f"claimed by {self._sanitize(it['claimant'])}"
                      if it["claimed"] else "open")
            out += (f"| {it['id']} | {self._sanitize(it['title'])} "
                    f"| {self._sanitize(it['poster'])} | {status} |\n")
        return out
