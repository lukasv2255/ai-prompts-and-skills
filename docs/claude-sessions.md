# Historické sessions Claude desktop

Postup převzatý z globálních instrukcí 27-10-2026. Popisuje lokální úložiště na Macu; při změně verze ověř skutečné cesty a dostupné nástroje.

- V desktop appce střídám dva účty. Nástroj `list_sessions` vidí jen sessions aktuálního účtu, ale **sessions všech účtů leží na disku** a dají se přečíst. Neodpovídej „nevidím“.
- Metadata: `~/Library/Application Support/Claude/claude-code-sessions/<účet>/<org>/local_<id>.json`
  (`title`, `cwd`, `lastActivityAt` v ms, `cliSessionId`). **Připnutí = `isStarred: true`.**
- Přepis: `~/.claude/projects/<zakódovaný-cwd>/<cliSessionId>.jsonl` (sdílený pro všechny účty).
- Z jiného účtu jde session jen číst, ne do ní psát ani na ni navázat.

