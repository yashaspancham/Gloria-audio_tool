# Gloria: Project log

| **Author**       | Claude Code |
| ---------------- | ----------- |
| **Reviewer**     | Yashas      |
| **Created**      | 2026-12-27  |
| **Last updated** | 2026-12-27  |

Read this first if you are picking up the project, whether you are a person or an AI agent. It says where things stand, what was decided and why, and what happened.

**Keeping it up to date:** whenever something is decided or finished, update **Where things stand**, and add a row to **Decisions** or **History**. Never delete a decision. If it changes, mark the old one as replaced and add a new one.

## Where things stand

- **Done:** requirements, wireframe, features and testing doc, setup, and all MVP features.
- **MVP progress:** see the status table in [implementation.md](implementation.md).
- **Next:** Yashas tries the MVP. Then decide how to test it, and confirm the "To confirm" decisions below.
- **Only tested in the emulator (Android 12):** a real phone and newer Android versions are still untested.

## Where to find things

| What                                 | Where                                                               |
| ------------------------------------ | ------------------------------------------------------------------- |
| What the app must do                 | [requirements.md](requirements.md)                                  |
| Features and how to test them        | [features-and-testing.md](features-and-testing.md)                  |
| Setup steps and the build plan       | [implementation.md](implementation.md)                              |
| How the repo and code are organised  | [style.md](style.md)                                                |
| Tools used, with links to learn them | [knowledge-base.md](knowledge-base.md)                              |
| Tokens used in each phase            | [token-usage.md](token-usage.md)                                    |
| Wireframe                            | [Figma](https://www.figma.com/design/QfAE80bBKT9PIhWy3OzaXM/Gloria) |
| App code                             | `gloria/src/gloria/app.py`                                          |

## Decisions

**Status:** *Agreed* means Yashas decided or approved it. *To confirm* means Claude chose it and Yashas has not confirmed it yet.

| Index | Date       | Decision                                                                                                                               | Why                                                                                                            | Status           |
| ----- | ---------- | -------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- | ---------------- |
| D-1   | 2026-12-26 | Ignore unsupported files without a pop-up; show a red toast if there is nothing to import                                              | Simpler than listing the files                                                                                 | Agreed           |
| D-2   | 2026-12-26 | An import cannot be cancelled once it starts                                                                                           | Yashas's choice                                                                                                | Agreed           |
| D-3   | 2026-12-26 | Inside a group, + imports files only and adds them to that group                                                                       | Yashas's choice                                                                                                | Agreed           |
| D-4   | 2026-12-26 | Groups and files can both be renamed and deleted; deleting the last file deletes the group                                             | Avoids empty groups                                                                                            | Agreed           |
| D-5   | 2026-12-26 | Renaming changes only the name in Gloria, not the original file                                                                        | Originals must never change                                                                                    | To confirm       |
| D-6   | 2026-12-26 | Move auto-play next (R-18) from V1 to the MVP and keep its number                                                                      | Otherwise playback stops after every file                                                                      | Agreed           |
| D-7   | 2026-12-26 | Leave interrupted imports, such as the phone dying, out of the MVP                                                                     | Keeps the MVP small                                                                                            | Agreed           |
| D-8   | 2026-12-27 | Postpone GUI design until after the MVP                                                                                                | Ship sooner                                                                                                    | Agreed           |
| D-9   | 2026-12-27 | Do not define a file order; use whatever the code gives                                                                                | Keeps the MVP small                                                                                            | Agreed           |
| D-10  | 2026-12-27 | Resume after a call, but stay paused after headphones disconnect                                                                       | Audio should not suddenly play out loud                                                                        | Agreed           |
| D-11  | 2026-12-27 | Use Kotlin                                                                                                                             | Best support for background audio                                                                              | Replaced by D-12 |
| D-12  | 2026-12-27 | Try Python first. Claude recommended Kotlin                                                                                            | Yashas knows Python                                                                                            | Agreed           |
| D-13  | 2026-12-27 | Use BeeWare (Briefcase and Toga) to make the Python app                                                                                | It builds Android apps on Windows and can call Android's Java libraries                                        | Agreed           |
| D-14  | 2026-12-27 | Use an emulator for now, and a real phone for the final checks                                                                         | No phone needed to start                                                                                       | Agreed           |
| D-15  | 2026-12-27 | Use Briefcase's default emulator, Android 12                                                                                           | It was the default and needs no extra setup                                                                    | To confirm       |
| D-16  | 2026-12-27 | Support Android 10 and newer                                                                                                           | Fewer old versions to test. Not set in the app yet                                                             | To confirm       |
| D-17  | 2026-12-27 | If copying fails partway, delete the copied files and show a red "Unable to import" toast                                              | Otherwise the app could get stuck on the loading screen. Not in the requirements or wireframe yet              | To confirm       |
| D-18  | 2026-12-27 | Placeholders in `gloria/pyproject.toml`: app ID `com.example.gloria`, email `author@example.com`, website `https://example.com/gloria` | Briefcase asks for them. Change them before publishing                                                         | To confirm       |
| D-19  | 2026-12-27 | Use the MIT licence                                                                                                                    | Gloria is open source, and MIT lets anyone use the code freely                                                 | Agreed           |
| D-20  | 2026-12-27 | Every widget and screen has its own folder with four files: widget, methods, functions and styles                                      | Yashas's choice, based on how Angular splits components                                                        | Agreed           |
| D-21  | 2026-12-27 | At most 200 lines per code file and 50 lines per function or method                                                                    | Yashas's choice                                                                                                | Agreed           |
| D-22  | 2026-12-27 | Separate folders for the GUI, database, importer and player. Inside the GUI, separate folders for screens, widgets, dialogs and toasts | Yashas's choice: one folder for each part                                                                      | Agreed           |
| D-23  | 2026-12-27 | Keep all toast and dialog text in `gui/messages.py`                                                                                    | Wording is easy to find and change                                                                             | Agreed           |
| D-24  | 2026-12-27 | Decide how to test the code after the MVP is built. The tests in the features doc stay as they are                                     | Yashas's choice                                                                                                | Agreed           |
| D-25  | 2026-12-27 | The size limits in D-21 are soft: the author checks them, not a tool                                                                   | Yashas's choice, for now                                                                                       | Agreed           |
| D-26  | 2026-12-27 | Every commit uses Yashas's own Git name and email, unless Yashas says otherwise                                                        | Yashas's choice                                                                                                | Agreed           |
| D-27  | 2026-12-27 | Keep the GitHub repo public. Look at the Figma file's sharing settings later                                                           | Gloria is open source                                                                                          | Agreed           |
| D-28  | 2026-12-27 | Play audio with Media3 1.11.2, called from Python                                                                                      | Google's own audio library. It handles background playback, the lock screen and calls, and needed no Java code | To confirm       |
| D-29  | 2026-12-27 | Open Android's own file picker directly                                                                                                | Toga has no file or folder picker on Android yet                                                               | To confirm       |
| D-30  | 2026-12-27 | One command to develop (`tools/dev.py`) and one to build (`tools/build.py`). They work in any editor                                   | Yashas's choice                                                                                                | Agreed           |
| D-31  | 2026-12-27 | After a save, restart the whole app instead of a true hot reload                                                                       | BeeWare has no hot reload for Android. An update takes about 10 seconds                                        | Agreed           |
| D-32  | 2026-12-27 | Build one item at a time, tracked in the status table in the implementation doc                                                        | Yashas's choice                                                                                                | Agreed           |
| D-33  | 2026-12-27 | Add six groundwork items (G1 to G6) and build from top to bottom                                                                       | The features need them, and none of the docs listed them                                                       | To confirm       |
| D-34  | 2026-12-27 | Use SQLite for the database                                                                                                            | It comes with Python, so nothing extra is needed                                                               | To confirm       |
| D-35  | 2026-12-27 | Each item in the status table gets its own branch, merged into `main` when it is done, one after another                               | Yashas's choice                                                                                                | Agreed           |
| D-36  | 2026-12-27 | Back on the home page sends the app to the background instead of closing it                                                            | On Android 10 and 11, Back would close the screen. Android 12 and newer already work this way                  | To confirm       |
| D-37  | 2026-12-27 | Use a coloured snackbar for toasts                                                                                                     | Android's own toasts cannot be coloured                                                                        | To confirm       |
| D-38  | 2026-12-27 | Use Android's own list for groups and files                                                                                            | It stays fast with hundreds of files, and shortens long names                                                  | To confirm       |
| D-39  | 2026-12-27 | Leave out GUI files that would be empty, instead of always making four                                                                 | Simple pop-ups only need one file                                                                              | To confirm       |
| D-40  | 2026-12-27 | Name a new group after the first file's full name, including the extension                                                             | R-4 says to use the first file                                                                                 | To confirm       |
| D-41  | 2026-12-27 | Sort the files of a folder by name, with "Part 2" before "Part 10", then each subfolder in the same way                                | R-2 does not give an order                                                                                     | To confirm       |
| D-42  | 2026-12-27 | Previous goes back to the start of the file first, and to the file before it if tapped in the first 3 seconds                          | Media3's default, and how most players work                                                                    | To confirm       |
| D-43  | 2026-12-27 | Deleting the file in the player bar stops playback and hides the bar                                                                   | There is nothing left to show                                                                                  | To confirm       |
| D-44  | 2026-12-27 | Keep the audio and database in Android's no-backup folder                                                                              | Otherwise Android can copy them to Google Drive (R-15)                                                         | To confirm       |
| D-45  | 2026-12-27 | Keep 50 MB free when checking the storage                                                                                              | So that the phone keeps working after an import                                                                | To confirm       |
| D-46  | 2026-12-27 | If a file cannot be played, show a red "Unable to play" toast and go on to the next one                                                | One bad file should not stop the group. Not in the requirements or wireframe yet                               | To confirm       |

## History

| Date       | What happened                                                                                                                                                                                 |
| ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2026-12-23 | Requirements written                                                                                                                                                                          |
| 2026-12-26 | Yashas drew the wireframe in Figma. It was checked against the requirements, and both were updated                                                                                            |
| 2026-12-27 | Features and testing doc written: 18 features, each with a test and linked to its requirements                                                                                                |
| 2026-12-27 | Implementation doc written for Kotlin, then the plan changed to Python                                                                                                                        |
| 2026-12-27 | Yashas turned on Windows Hypervisor Platform. Claude installed BeeWare, Java 17, the Android SDK and the emulator, and accepted Google's Android SDK licence with Yashas's go-ahead           |
| 2026-12-27 | Blank app created and checked on Windows and in the emulator. The template's one test passed                                                                                                  |
| 2026-12-27 | Style guide skeleton written, waiting for Yashas to review it                                                                                                                                 |
| 2026-12-27 | Project put in Git on the `main` branch, with docs and code in one repo. First commit made                                                                                                    |
| 2026-12-27 | Connected to GitHub: https://github.com/yashaspancham/Gloria-audio_tool                                                                                                                       |
| 2026-12-27 | Audio test built and run in the emulator. All passed: playing a file, 60 seconds with the screen off, lock screen pause and play, pausing for a call and resuming after it, and media buttons |
| 2026-12-27 | Builds failed with "Access is denied" while MarkText had the Gloria folder open, because it keeps every subfolder open. Worked around by building from a temporary copy                       |
| 2026-12-27 | Found that Briefcase adds the internet permission by default. It must be turned off for F18 (R-15)                                                                                            |
| 2026-12-27 | Knowledge base written, and the BeeWare text moved there from the README                                                                                                                      |
| 2026-12-27 | README moved to the top of the repo, with the development setup steps. A code change takes about 9 seconds to appear in the emulator                                                          |
| 2026-12-27 | Added and tested `tools/dev.py` and `tools/build.py`: updating on save, saving during an update, showing a code mistake, stopping with Ctrl+C, and building from a clean copy                 |
| 2026-12-27 | Part 2 of the implementation doc rewritten for Python, with a status table                                                                                                                    |
| 2026-12-27 | All MVP items (G1 to G6, F1 to F18) built and tested in the emulator, each on its own branch. Also tested: an import that is cut off, 300 files in one group, dark mode switching while playing, and swiping the app away while playing |
