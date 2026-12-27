# Gloria: Features and testing

| **Author**       | Yashas      |
| ---------------- | ----------- |
| **Co-author**    | Claude Code |
| **Created**      | 2026-12-27  |
| **Last updated** | 2026-12-27  |
| **Version**      | 0.1         |
| **Status**       | Draft       |

## MVP

| Index | Feature                                                                  | Requirements       | How to test                                                                                                                                                                     |
| ----- | ------------------------------------------------------------------------ | ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| F1    | Import a folder from the home page as a new group                        | R-1, R-2, R-3, R-4 | Import a folder that has subfolders. One new group appears with the folder's name and all the audio files in one list.                                                          |
| F2    | Import files from the home page as a new group                           | R-1, R-3, R-4      | Import three files at once. One new group appears with the first file's name and all three files.                                                                               |
| F3    | Import files into an open group                                          | R-1, R-3           | Tap + inside a group. The file picker opens without a pop-up, and the chosen files are added to that group.                                                                     |
| F4    | Show a loading screen during an import                                   | R-1                | Import a large folder. The loading screen stays until the import ends, and nothing behind it can be tapped.                                                                     |
| F5    | Ignore unsupported files, and show a toast if there is nothing to import | R-5                | Import a folder with audio and photos: only the audio is added. Import a folder with only photos: the red toast appears and nothing changes.                                    |
| F6    | Check for free storage before importing                                  | R-16               | Import more than the free storage can hold. The No space pop-up appears and nothing is imported.                                                                                |
| F7    | Store audio copies privately, with their details in a database           | R-6                | Import a file, then delete the original from the phone. The file still plays in Gloria, also after restarting the app.                                                          |
| F8    | Show all groups on the home page, or an import hint if there are none    | R-12, R-14         | Open Gloria with no groups: "Tap + to import." appears. Import something: its group appears instead.                                                                            |
| F9    | Open a group to see its files                                            | R-12               | Tap a group. Its name and all its files appear, and the back arrow returns to the home page.                                                                                    |
| F10   | Rename a group or file                                                   | R-4                | Rename a group and a file. The new names stay after restarting the app, and the original file's name has not changed.                                                           |
| F11   | Delete a group or file                                                   | R-13               | Delete a file, then a group. Both disappear, and the originals are still on the phone. Delete the last file in a group: a warning appears first, then the group is deleted too. |
| F12   | Play all supported audio formats                                         | R-7                | Play one file each of MP3, M4A, M4B, AAC, FLAC, OGG, Opus and WAV. All of them play.                                                                                            |
| F13   | Play, pause, seek, next and previous                                     | R-8                | Use each control while a file plays. Each one works, and the time and progress bar stay correct.                                                                                |
| F14   | Play the next file in the group automatically                            | R-18               | Let a file finish. The next one starts by itself. After the last file, playback stops.                                                                                          |
| F15   | Keep playing in the background or with the screen off                    | R-9                | Play a file, then lock the phone for 10 minutes. Do the same while using another app. The audio does not stop.                                                                  |
| F16   | Control playback from the notification, lock screen and headphones       | R-10               | Play, pause and skip from the notification, the lock screen and headphones. Gloria responds to all of them.                                                                     |
| F17   | Pause for calls and when headphones disconnect, and resume after calls   | R-11               | Get a call while a file plays. The audio pauses, then resumes when the call ends. Disconnect the headphones while a file plays. The audio pauses and stays paused.              |
| F18   | Work offline, with no ads, accounts or tracking                          | R-15               | Turn on airplane mode, then import and play a file. Everything works, and there are no ads or sign-in screens. Check that the app does not ask for internet permission.         |

## Traceability

| Requirement | Features       |
| ----------- | -------------- |
| R-1         | F1, F2, F3, F4 |
| R-2         | F1             |
| R-3         | F1, F2, F3     |
| R-4         | F1, F2, F10    |
| R-5         | F5             |
| R-6         | F7             |
| R-7         | F12            |
| R-8         | F13            |
| R-9         | F15            |
| R-10        | F16            |
| R-11        | F17            |
| R-12        | F8, F9         |
| R-13        | F11            |
| R-14        | F8             |
| R-15        | F18            |
| R-16        | F6             |
| R-18        | F14            |
