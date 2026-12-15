# Tavern Lost & Found — Gno.land realm

A small on-chain lost-and-found notice board for the **Gnome Tavern
Hackathon** (Gno.land via DoraHacks).

Anyone can post a lost or found item; anyone can claim an open item when
it is reunited with its owner. No coins are held or moved — state lives
entirely in the realm and `Render` draws a public Markdown board that
gnoweb serves in a browser with no wallet and no frontend.

## Status

- Local build complete; Python mirror tests green (see below).
- **Deployed on Onyx testnet (`onyx-1`)** and seeded with demo notices:
  https://onyx.testnets.gno.land/r/g1ejluq66tgx50wn4z8c24940z2zhvu647np8nny/tavernlostfound

## Layout

| File | What it is |
|---|---|
| `tavernlostfound.gno` | The realm: state, `Post`, `Claim`, `Count`, `OpenCount`, `Render` |
| `tavernlostfound_test.gno` | Gno unit tests (`gno test ./...`) |
| `gnomod.toml` | Module `gno.land/r/g1ejluq66tgx50wn4z8c24940z2zhvu647np8nny/tavernlostfound` (namespace = deployer address) |
| `mirror.py` + `test_mirror.py` | Python mirror of the same rules for local testing without the Gno toolchain (test aid only, not submitted on-chain) |

## Realm functions

- `Post(cur realm, title, desc, poster string) int` — add a notice, returns id. Caps: title ≤80, desc ≤280, poster ≤40 chars.
- `Claim(cur realm, id int, claimant string)` — mark claimed; panics if missing or already claimed.
- `Count() int` / `OpenCount() int` — totals.
- `Render(path string) string` — `""` lists the board, `"<id>"` shows one item.

## Test locally

```bash
python3 -m unittest test_mirror -v   # mirror rules, stdlib only
gno test ./...                       # real realm tests (needs Gno toolchain)
```

## Deploy to Onyx testnet (`onyx-1`)

1. Install the Gno toolchain (`gno`, `gnokey`).
2. `gnokey add <name>`; keep the mnemonic private. Fund the address from
   the testnet faucet (testnet coins only, never fund with real GNOT).
3. Set the namespace in `gnomod.toml` to the deployer address/username.
4. Publish (simulate first to size gas; fees are denominated in `ugnot`):

```bash
gnokey maketx addpkg \
  -pkgpath gno.land/r/<namespace>/tavernlostfound \
  -pkgdir . \
  -chainid onyx-1 \
  -remote https://rpc.onyx.testnets.gno.land:443 \
  -gas-wanted 5000000 -gas-fee 2000000ugnot \
  -broadcast <key-name>
```

   Verify chain id / RPC / gas on the live testnet page before sending.
5. Seed 2–3 demo notices with `gnokey maketx call ... -func Post`, then
   open the realm page on gnoweb to verify the board.

## License

MIT — see [LICENSE](LICENSE).
