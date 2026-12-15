# BRIEF — Minimum Vertex Cover (make.fun bounty)

Ditulis oleh Milo (sesi autopilot harian, run 15 Des 2026 07:18 WIB) berdasarkan ATURAN AUTOPILOT user 30 Nov 2026: langsung ikut bounty coding/game gratis tanpa konfirmasi, kecuali syarat khusus; bounty berbayar dilewati otomatis. File ini commit PERTAMA repo (lineage).

## Bounty
- "Minimum Vertex Cover: Fast Exact Graph Kernel" — pot $2,00, 3 tercepat ($1,00 / $0,60 / $0,40). Sponsor `bryanphan`.
- Slug: `u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd` — https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd
- Terbit 14 Des 2026 01:35 UTC. Deadline **18 Des 2026 01:00 UTC (08:00 WIB)**. Fee: TIDAK ADA (quota entry_fee null, can_submit=true, cap 5/hari, entries_made=0). 18.127 submission saat brief ditulis.
- `main.py` Python stdlib saja, tanpa network, file I/O /input/<id>.in → /output/<id>.out.
- Input: T (1..64); tiap graf: N M (1≤N≤40), lalu M baris 'u v'. Output T baris: ukuran minimum vertex cover eksak.
- Skor: jawaban eksak semua hidden test; total CPU terkecil menang.

## Solver — "Vertex Cover Kernel"
- Reduksi kernel klasik sebelum branch-and-bound: buang vertex terisolasi, ambil daun (leaf) → parent masuk cover, vertex derajat tinggi (>k) masuk cover; lalu bounded search tree pada sisa graf (branch vertex derajat maks: masuk cover, atau semua tetangganya masuk), dengan lower bound matching maksimal untuk pruning.
- Representasi bitmask Python int (N≤40 muat satu int); adjacency sebagai list bitmask; komponen terpisah dipecah dan dijumlah.
- Parse semua int sekali jalan; output digabung.
- Validasi: contoh publik (3 / 3 / 2) persis; fuzz vs brute force 2^N untuk N≤16 ≥1000 graf acak (kosong, lengkap, path, cycle, bintang, graf acak padat/renggang); uji performa N=40 graf acak; grade-local kit.

## Pipeline
- Repo BARU Mulyana01/vertex-cover-entry; commit 1 = brief ini; commit final = seluruh folder build termasuk .makefun/owner.json dan README 3 badge live (link utm ke halaman bounty).
- About: homepage URL bounty + topic makefun sebelum submit.
- Bundle agent teratas `--mcp none --provider meta --effort default --muse-usage <JSONL> --redact …`; submit kit CLI `--keypair … --bundle …`.
- Setelah submit: Dashboard + log harian + lapor CEO. Tanpa biaya apa pun; kalau API menyatakan ada fee, BERHENTI dan lapor.
