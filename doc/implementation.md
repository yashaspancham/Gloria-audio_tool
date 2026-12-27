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

| Tool                        | What it is for                                     | Status        |
| --------------------------- | -------------------------------------------------- | ------------- |
| Python 3.13                 | The language                                       | Installed     |
| Git                         | Saves versions of the code                         | Installed     |
| Windows Hypervisor Platform | Windows feature that lets the emulator run fast    | Turned on     |
| BeeWare: Toga               | Builds the screens in Python                       | Installed     |
| BeeWare: Briefcase          | Turns the Python code into an Android app          | Installed     |
| Java 17 and Android SDK     | Needed to build any Android app                    | Installed     |
| Android emulator            | A pretend Android phone on the computer            | Installed     |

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

| Item                   | Value                                                 |
| ---------------------- | ----------------------------------------------------- |
| Python                 | 3.13.15                                               |
| Briefcase              | 0.4.8                                                 |
| Toga                   | 0.6.0                                                 |
| Emulator               | beePhone-31, Android 12 (API 31)                      |
| Java, SDK and emulator | `C:\Users\Yashas\AppData\Local\BeeWare\briefcase\Cache` |
| Python packages        | `.venv` in the Gloria folder                          |

## 2. Building the MVP

> **Out of date.** This part was written for Kotlin and still has to be updated for Python.

### Tech stack

| Part            | Choice                              |
| --------------- | ----------------------------------- |
| Language        | Kotlin                              |
| Screens         | Jetpack Compose with Material 3     |
| Playback        | Media3 (ExoPlayer and MediaSession) |
| Database        | Room                                |
| Tests           | JUnit and Compose UI tests          |

### Parts of the app

| Part     | What it does                                                     | Features             |
| -------- | ---------------------------------------------------------------- | -------------------- |
| Screens  | Home page, group screen, player bar, pop-ups and toasts          | F4, F8, F9, F10, F11 |
| Import   | Finds supported files, checks storage and copies the files       | F1, F2, F3, F5, F6   |
| Data     | Database and audio copies; the only part that changes either     | F7, F10, F11         |
| Playback | Background service that plays audio and handles outside controls | F12 to F17           |

F18 has no part of its own: the app never asks for the internet permission.

### Database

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
- Media3's built-in audio focus and headphone settings pause for calls, resume afterwards, and pause when headphones disconnect.

**Delete (F11)**

- Stop playback first if the file or group is playing, then delete the database rows and the copies.
- If a group has no files left, delete the group too.

### Build order

| Step | What                                               | Features               |
| ---- | -------------------------------------------------- | ---------------------- |
| 1    | Empty app that builds and runs on a phone, and CI  | None                   |
| 2    | Database, home page and group screen               | F7, F8, F9             |
| 3    | Import                                             | F1, F2, F3, F4, F5, F6 |
| 4    | Player bar and playback                            | F12, F13, F14          |
| 5    | Background playback and outside controls           | F15, F16, F17          |
| 6    | Rename and delete                                  | F10, F11               |
| 7    | Run every test in the features doc on a real phone | All, including F18     |
