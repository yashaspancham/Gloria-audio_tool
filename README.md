# Gloria

An open source Android app that plays audio files imported from the phone.

It is written in Python with [BeeWare](https://beeware.org). The project is at an early stage, and most features are not built yet.

## Development setup

These steps are for Windows. You need [Python 3.13](https://www.python.org/downloads/) and [Git](https://git-scm.com/downloads).

**1. Turn on the Windows feature the emulator needs**

Open **Turn Windows features on or off** from the Start menu, tick **Windows Hypervisor Platform**, and restart the computer.

**2. Get the code**

```powershell
git clone https://github.com/yashaspancham/Gloria-audio_tool.git
cd Gloria-audio_tool
```

**3. Install Briefcase**

```powershell
py -3.13 -m venv .venv
.venv\Scripts\python.exe -m pip install briefcase==0.4.8
```

**4. Run the app**

```powershell
python tools/dev.py
```

The first run downloads Java, the Android SDK and an emulator (a few GB), and asks you to accept Google's licence. This can take 15 minutes or more. Later runs are much faster.

## Everyday commands

Run these from the top folder of the project, in any terminal or editor.

| To do this | Run this |
| --- | --- |
| Develop | `python tools/dev.py` |
| Build the app file (APK) | `python tools/build.py` |

**Develop** opens Gloria in the emulator. Each time you save a code file, the app updates and restarts by itself, which takes about 10 seconds. If there is a mistake in the code, the error appears in the terminal. Press **Ctrl+C** to stop.

**Build** puts the APK in `gloria/dist`. It is a test version: fine for your own phone, but not for an app store.

If you change `gloria/pyproject.toml`, run `..\.venv\Scripts\briefcase.exe create android` in the `gloria` folder once, so the new settings are used.

**If the build fails with "Access is denied":** another program has the build folder open. Close editors such as MarkText that have the whole project folder open, and try again.

## Documents

| Document | What is in it |
| --- | --- |
| [Project log](doc/log.md) | Where things stand, decisions and history. Start here |
| [Requirements](doc/requirements.md) | What the app must do |
| [Features and testing](doc/features-and-testing.md) | Each feature and how to test it |
| [Implementation](doc/implementation.md) | Setup details and the build plan |
| [Style guide](doc/style.md) | How the repo and code are organised |
| [Knowledge base](doc/knowledge-base.md) | The tools we use and where to learn them |

## Licence

[MIT](gloria/LICENSE)
