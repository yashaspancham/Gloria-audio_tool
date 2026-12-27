# Gloria: Token usage

Claude Code tokens used in each phase, taken from its local session logs.

| Phase                                          | Status      | New input | Cache read | Output | Total     |
| ---------------------------------------------- | ----------- | --------- | ---------- | ------ | --------- |
| 1. Requirements                                | Done        | 60,520    | 3,645,605  | 26,631 | 3,732,756 |
| 2. Wireframe                                   | Done        | 180,798   | 7,297,161  | 29,677 | 7,507,636 |
| 3. GUI design                                  | Postponed   |           |            |        |           |
| 4. Features and testing doc                    | Done        | 146,325   | 2,133,377  | 11,477 | 2,291,179 |
| 5. Implementation doc                          | In progress |           |            |        |           |
| 6. Dev setup, build and CI pipeline            | Not started |           |            |        |           |
| 7. Feature implementation with automated tests | Not started |           |            |        |           |

- **New input:** text Claude read for the first time, including text saved to the cache.
- **Cache read:** earlier conversation that Claude read again with each reply.
- **Output:** what Claude wrote.

Phase 1 was counted up to 2026-12-23 22:51 (17:21 UTC).

Phase 2 was counted up to 2026-12-26 11:23:47 UTC. Later usage counts towards phase 4, because GUI design is postponed until after the MVP.

Phase 2 is probably higher than it would normally be, because Yashas was new to Figma and the wireframe was reviewed several times.

Phase 4 was counted up to 2026-12-27 05:43:52 UTC. Later usage counts towards phase 5.
