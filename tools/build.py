"""Builds the Android app file (APK). Run it with: python tools/build.py"""

import subprocess
import sys

from common import APP_FOLDER, briefcase_command, briefcase_environment


def main() -> int:
    command = briefcase_command("package", "android", "-u", "-p", "debug-apk")
    result = subprocess.run(command, cwd=APP_FOLDER, env=briefcase_environment())
    if result.returncode != 0:
        print("\nThe build failed. The reason is above.")
        return result.returncode
    newest = max((APP_FOLDER / "dist").glob("*.apk"), key=lambda apk: apk.stat().st_mtime)
    print(f"\nBuild ready: {newest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
