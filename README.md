# Music Organizer with Mutagen

This script organizes music files into folders based on their **Artist** and **Album** ID3 tags using the `mutagen` library.

After running the script, your music files will be moved to the following structure:

```
music/
 └── Artist Name/
     └── Album Name/
         └── song.mp3
```

---

## Features

- Reads ID3 tags from audio files
- Automatically creates artist and album folders
- Sanitizes invalid characters for file system compatibility
- Uses logging to show detailed processing information
- Skips files missing required tags

---

## Requirements

- Python **3.8+**
- `mutagen` library

Install the dependency with:

```bash
pip install mutagen
```

---

## Supported Files

Any audio format supported by **mutagen**, such as:
- MP3
- FLAC
- OGG
- M4A

⚠️ Files **must** contain the following tags:
- `TPE1` → Artist
- `TALB` → Album

Files missing these tags will be skipped.

---

## Folder Structure

Before running the script:

```
project/
 ├── music/
 │   ├── song1.mp3
 │   ├── song2.mp3
 └── index.py
```

After running the script:

```
music/
 ├── Artist 1/
 │   └── Album 1/
 │       └── song1.mp3
 └── Artist 2/
     └── Album 2/
         └── song2.mp3
```

---

## How to Use

1. Place your music files inside the `music` folder.
2. Save the script as `index.py`.
3. Run the script:

```bash
python index.py
```

---

## What the Script Does

1. Scans all files inside the `music` directory
2. Reads metadata using `mutagen`
3. Extracts:
   - Artist (`TPE1`)
   - Album (`TALB`)
4. Removes invalid characters from folder names:
   ```
   <>:"\|?*
   ```
5. Creates the destination directories if they do not exist
6. Moves the file to the correct folder
7. Logs every step of the process

---

## Logging

The script uses Python’s built-in `logging` module and outputs messages like:

- Files being processed
- Missing tags warnings
- Folder creation
- File move success or errors

Example output:

```
2025-01-01 19:30:00 - INFO - Processing file: song.mp3
2025-01-01 19:30:01 - INFO - File song.mp3 moved successfully!
```

---

## Notes

- Existing files with the same name may be overwritten depending on the OS behavior.
- This script **moves** files instead of copying them.
- Always keep a backup of your music before running.

---

## License

This project is provided as-is for personal use.
