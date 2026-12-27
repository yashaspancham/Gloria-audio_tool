# Gloria: Knowledge base

| **Author**       | Yashas      |
| ---------------- | ----------- |
| **Co-author**    | Claude Code |
| **Created**      | 2026-12-27  |
| **Last updated** | 2026-12-27  |

Every tool used in Gloria: what it is, what we use it for, and where to learn it. When a new tool is added to the project, add it here too.

## How the tools fit together

1. We write the app in **Python**, and use **Toga** for the screens.
2. **Briefcase** turns the Python code into an Android app, using **Java**, the **Android SDK** and **Gradle**.
3. Inside the app, **Chaquopy** runs the Python code and lets it use Android's own features.
4. One of those is **Media3**, which plays the audio.
5. The **Android emulator** runs the finished app on the computer.

**BeeWare** is the project that makes both Toga and Briefcase. New to it? Start with the [BeeWare tutorial](https://tutorial.beeware.org).

## Building the app

| Tool      | What it is                                                | What we use it for                                             | Learn more                                                                                                             |
| --------- | --------------------------------------------------------- | -------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| Python    | Programming language                                      | All of Gloria's code                                           | [Tutorial](https://docs.python.org/3/tutorial/)                                                                        |
| venv      | Private folder for a project's Python packages            | Keeps Gloria's packages apart from other projects              | [Docs](https://docs.python.org/3/library/venv.html)                                                                    |
| BeeWare   | Free tools for making phone and computer apps in Python   | The base of the whole app                                      | [Website](https://beeware.org)                                                                                         |
| Toga      | BeeWare's library of buttons, labels and screens          | Everything the user sees                                       | [Docs](https://toga.beeware.org)                                                                                       |
| Briefcase | BeeWare's packaging tool                                  | Creates, builds and runs the Android app                       | [Docs](https://briefcase.beeware.org)                                                                                  |
| Chaquopy  | Runs Python inside Android apps. Briefcase adds it for us | Lets our Python code use Android and Media3                    | [Website](https://chaquo.com/chaquopy/), [using Java from Python](https://chaquo.com/chaquopy/doc/current/python.html) |
| Media3    | Google's audio and video library                          | Playing audio, also in the background and from the lock screen | [Docs](https://developer.android.com/media/media3)                                                                     |

## Android tools

Briefcase installs all of these.

| Tool             | What it is                                                     | What we use it for                           | Learn more                                                |
| ---------------- | -------------------------------------------------------------- | -------------------------------------------- | --------------------------------------------------------- |
| Android SDK      | Google's tools for making Android apps                         | Needed to build the app                      | [Docs](https://developer.android.com/tools)               |
| Android emulator | A pretend Android phone on the computer                        | Trying the app without a phone               | [Docs](https://developer.android.com/studio/run/emulator) |
| adb              | Sends commands to a phone or emulator                          | Installing the app and checking what it does | [Docs](https://developer.android.com/tools/adb)           |
| Java 17          | Android's build tools need it. We use the free Temurin version | Runs Gradle                                  | [Website](https://adoptium.net)                           |
| Gradle           | Android's build tool                                           | Briefcase runs it for us                     | [Docs](https://docs.gradle.org)                           |

## Planning and sharing

| Tool        | What it is                       | What we use it for                     | Learn more                                                          |
| ----------- | -------------------------------- | -------------------------------------- | ------------------------------------------------------------------- |
| Figma       | Design tool                      | The wireframe                          | [Help](https://help.figma.com)                                      |
| Git         | Saves versions of the code       | Tracking and undoing changes           | [Docs](https://git-scm.com/doc)                                     |
| GitHub      | Website that stores Git projects | Sharing the code                       | [Gloria's repo](https://github.com/yashaspancham/Gloria-audio_tool) |
| Claude Code | AI coding assistant              | Helping to plan, write and test Gloria | [Website](https://claude.com/claude-code)                           |
| Ruff        | Formats and checks Python code   | In the style guide, but not set up yet | [Docs](https://docs.astral.sh/ruff/)                                |

## Gloria's own links

| What      | Where                                                               |
| --------- | ------------------------------------------------------------------- |
| Code      | [GitHub](https://github.com/yashaspancham/Gloria-audio_tool)        |
| Wireframe | [Figma](https://www.figma.com/design/QfAE80bBKT9PIhWy3OzaXM/Gloria) |
| Licence   | [MIT](https://opensource.org/license/mit)                           |
