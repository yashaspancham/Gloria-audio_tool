# Gloria: Implementation

| **Author**       | Yashas      |
| ---------------- | ----------- |
| **Co-author**    | Claude Code |
| **Created**      | 2026-12-27  |
| **Last updated** | 2026-12-27  |
| **Version**      | 0.1         |
| **Status**       | Draft       |

How the MVP is built. Feature numbers (F1, F2...) refer to [features-and-testing.md](features-and-testing.md). Decisions and their reasons are in [log.md](log.md).

## 1. Setup

This comes first: nothing else can be built until it works.

**Goal:** a blank Python app running in an Android emulator on Windows. No Gloria features yet.

### What we need

| Tool                        | What it is for                                  | Status    |
| --------------------------- | ----------------------------------------------- | --------- |
| Python 3.13                 | The language                                    | Installed |
| Git                         | Saves versions of the code                      | Installed |
| Windows Hypervisor Platform | Windows feature that lets the emulator run fast | Turned on |
| BeeWare: Toga               | Builds the screens in Python                    | Installed |
| BeeWare: Briefcase          | Turns the Python code into an Android app       | Installed |
| Java 17 and Android SDK     | Needed to build any Android app                 | Installed |
| Android emulator            | A pretend Android phone on the computer         | Installed |

Briefcase downloads Java, the Android SDK and the emulator itself, so Android Studio is not needed.

### Steps

#### 1. Turn on Windows Hypervisor Platform

1. Open the Start menu and search for **Turn Windows features on or off**.
2. Tick **Windows Hypervisor Platform** and click **OK**.
3. Restart the computer.

#### 2. Install BeeWare

In PowerShell, from the Gloria folder:

```powershell
py -3.13 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install briefcase
```

`.venv` is a private folder for Gloria's Python packages, so other projects are not affected.

#### 3. Create a blank app

```powershell
briefcase new
```

Choose **Toga** when asked for a GUI framework. The app is in the `gloria` folder, and its code is in `gloria/src/gloria/app.py`. Run the commands below from the `gloria` folder.

#### 4. Check it on Windows

```powershell
briefcase dev
```

A blank window opens. A message about a missing .NET 10 also appears. It can be ignored, because the app uses the .NET Framework built into Windows instead.

To run the tests: `briefcase dev --test`

#### 5. Build it for Android

```powershell
briefcase create android
briefcase build android
```

The first time, this downloads Java and the Android SDK and asks you to accept Google's licence. It took about 8 minutes.

#### 6. Run it in the emulator

```powershell
briefcase run android
```

The first time, this downloads Android 12 and creates an emulator called `beePhone-31`. It took about 4 minutes.

After changing the code, use `briefcase run android -u` to update the app in the emulator.

### Setup is done when

- [x] The blank app opens on Windows
- [x] The blank app opens in the Android emulator
- [x] Changing the text in the code and running `briefcase run android -u` shows the new text in the emulator

### What was set up on 2026-12-27

| Item                   | Value                                                   |
| ---------------------- | ------------------------------------------------------- |
| Python                 | 3.13.15                                                 |
| Briefcase              | 0.4.8                                                   |
| Toga                   | 0.6.0                                                   |
| Emulator               | beePhone-31, Android 12 (API 31)                        |
| Java, SDK and emulator | `C:\Users\Yashas\AppData\Local\BeeWare\briefcase\Cache` |
| Python packages        | `.venv` in the Gloria folder                            |

## 2. Building the MVP

### Progress

Built **one at a time, from top to bottom**. An item is done when it works in the emulator, passes its test in [features-and-testing.md](features-and-testing.md), and Yashas has tried it.

**G** items are groundwork: things the features need that have no feature of their own. **F** items are the features.

**Status:** Not started, In progress or Done.

| Index | What                                                                     | Status      |
| ----- | ------------------------------------------------------------------------ | ----------- |
| G1    | Switch between screens, replacing the audio test screen                  | Not started |
| G2    | Pop-ups: a shared base for all dialogs                                   | Not started |
| G3    | Toasts: green for success and red for errors. Toga does not have these   | Not started |
| G4    | Row menu with Edit and Delete                                            | Not started |
| G5    | Folder picker. Toga does not have one on Android                         | Not started |
| G6    | Turn off the internet permission that Briefcase adds                     | Not started |
| F7    | Store audio copies privately, with their details in a database           | Not started |
| F8    | Show all groups on the home page, or an import hint if there are none    | Not started |
| F9    | Open a group to see its files                                            | Not started |
| F2    | Import files from the home page as a new group                           | Not started |
| F5    | Ignore unsupported files, and show a toast if there is nothing to import | Not started |
| F6    | Check for free storage before importing                                  | Not started |
| F4    | Show a loading screen during an import                                   | Not started |
| F1    | Import a folder from the home page as a new group                        | Not started |
| F3    | Import files into an open group                                          | Not started |
| F12   | Play all supported audio formats                                         | Not started |
| F13   | Play, pause, seek, next and previous                                     | Not started |
| F14   | Play the next file in the group automatically                            | Not started |
| F15   | Keep playing in the background or with the screen off                    | Not started |
| F16   | Control playback from the notification, lock screen and headphones       | Not started |
| F17   | Pause for calls and when headphones disconnect, and resume after calls   | Not started |
| F10   | Rename a group or file                                                   | Not started |
| F11   | Delete a group or file                                                   | Not started |
| F18   | Work offline, with no ads, accounts or tracking                          | Not started |

The audio test already proved that F15, F16 and F17 are possible, but they still have to be built into the real app.

### Tech stack

| Part      | Choice                   |
| --------- | ------------------------ |
| Language  | Python                   |
| Screens   | Toga                     |
| Playback  | Media3, used from Python |
| Database  | SQLite                   |
| Packaging | Briefcase                |

New to any of these? See the [knowledge base](knowledge-base.md).

### Parts of the app

| Part        | What it does                                 | Items                        |
| ----------- | -------------------------------------------- | ---------------------------- |
| `gui/`      | Screens, widgets, pop-ups and toasts         | G1 to G4, F4, F8 to F11, F13 |
| `importer/` | Pickers, checking storage and copying files  | G5, F1, F2, F3, F5, F6       |
| `database/` | Saves and reads groups and files             | F7, F10, F11                 |
| `player/`   | Plays audio and handles the outside controls | F12 to F17                   |

### Database

SQLite, which comes with Python.

**audio_group**

| Column     | Type    | Notes       |
| ---------- | ------- | ----------- |
| id         | Integer | Primary key |
| name       | Text    |             |
| created_at | Integer | Time        |

**audio_file**

| Column      | Type    | Notes                                                    |
| ----------- | ------- | -------------------------------------------------------- |
| id          | Integer | Primary key                                              |
| group_id    | Integer | Links to audio_group; deleted together with its group    |
| name        | Text    | Name shown in Gloria; renaming changes only this         |
| stored_name | Text    | Unique name of the copy in Gloria's private storage      |
| duration_ms | Integer | Length of the audio                                      |
| position    | Integer | Place in the group, in the order the files were imported |

### How the main things work

**Import (F1 to F6)**

1. Open Android's file picker (audio only) or folder picker.
2. List the files, including subfolders, and keep only the supported formats. If none are left, show the red toast and stop.
3. Compare their total size with the free storage. If they do not fit, show the No space pop-up and stop.
4. Show the loading screen, keep the phone screen on, and copy the files into private storage.
5. Save the group and its files to the database in one step, so a group only appears once it is complete.

**Playback (F12 to F17)**

- Playing a file loads its whole group as the playlist, which gives next, previous and auto-play.
- A Media3 background service keeps the audio playing and provides the notification, lock screen and headphone controls.
- Media3 pauses for calls, resumes afterwards, and pauses when headphones disconnect.

**Delete (F11)**

- Stop playback first if the file or group is playing, then delete the database rows and the copies.
- If a group has no files left, delete the group too.
