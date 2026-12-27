# Gloria: Style guide

| **Author**       | Yashas                       |
| ---------------- | ---------------------------- |
| **Co-author**    | Claude Code                  |
| **Created**      | 2026-12-27                   |
| **Last updated** | 2026-12-27                   |
| **Version**      | 0.1                          |
| **Status**       | Skeleton, waiting for review |

How the repo and the code are organised. Everyone who changes the code follows this, whether a person or an AI agent.

## 1. Repo structure

```
Gloria/
  README.md          Introduction and development setup
  doc/               All documents
  tools/             Commands for developers: dev.py and build.py
  gloria/            The app
    pyproject.toml   App settings and packages
    src/gloria/      App code
    tests/           Automated tests
```

## 2. Code structure

Each part of the app has its own folder.

```
src/gloria/
  app.py             Starts the app
  gui/               Everything the user sees
    screens/         Full pages: home page, group screen, loading screen
    widgets/         Reusable parts: header, list of rows, row menu, player bar
    dialogs/         Pop-ups: import choice, no space, rename, delete
    toasts/          Short messages: success and error
    navigation.py    Decides which screen is showing
    importing.py     The steps of an import
    changing.py      The steps to rename or delete something
    android.py       Small Android helpers that Toga lacks
    messages.py      All the text shown to the user
  database/          Saves and reads groups and files
  importer/          Finds, checks and copies audio files
  player/            Plays audio and handles the outside controls
```

### GUI files

Like a component in Angular, every screen, widget, dialog and toast has its own folder with four files. For example:

```
gui/widgets/row_list/
  row_list.py             The widget: what is on it
  row_list_methods.py     Methods: what happens when the user taps something
  row_list_functions.py   Functions: small helpers, such as turning seconds into h:m:s
  row_list_styles.py      Styles: colours, sizes and spacing
```

- **Methods** belong to the widget and can use or change it (`self`).
- **Functions** do not know about the widget. They take values and return a result, so they are easy to test.
- No colours, sizes or spacing outside the styles file.
- Leave out a file that would be empty. A simple pop-up, for example, is only one file.
- Helpers that several parts share go in one file directly in `gui/`, such as `time_text.py`.

### Size limits

- No code file has more than **200 lines**.
- No function or method has more than **50 lines**.
- If something gets too long, split it by job.
- These are soft limits for now: the author checks them, not a tool.

### Who does what

- `gui/` only shows things and reacts to taps. `database/`, `importer/` and `player/` do the work, and never use anything from `gui/`.
- Only `database/` talks to the database.
- Android-only code stays in as few files as possible.

## 3. Naming

| What                | Style         | Example         |
| ------------------- | ------------- | --------------- |
| Files and functions | `snake_case`  | `rename_group`  |
| Classes             | `PascalCase`  | `GroupScreen`   |
| Constants           | `UPPER_CASE`  | `AUDIO_FORMATS` |

- Use the words from the requirements: **group** and **file**, never "folder" for a group.

## 4. Writing code

- Format and check the code with Ruff.
- Add type hints to every function.
- Give each function one job.
- Comments explain why, not what.

## 5. Errors and messages

- Never hide an error silently.
- Keep all toast and dialog text in `gui/messages.py`.

## 6. Tests

_To be decided after the MVP is built._

## 7. Git

- Each item in the status table of [implementation.md](implementation.md) gets its own branch, such as `g1-screens`.
- Commit messages start with the item: `G1: Add the home and group screens`.
- Merge the branch into `main` when the item is done, then start the next one.

## 8. Packages

- Ask Yashas before adding a new package, and record why in [log.md](log.md).
- Add every new package or tool to the [knowledge base](knowledge-base.md).
