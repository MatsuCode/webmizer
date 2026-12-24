# 🎞️ Webmizer

A lightweight, open-source, single-file Python script that converts videos and photos in a project folder into modern, web-friendly formats (**WebM** and **WebP**) using **FFmpeg** — saving each converted file right next to its original.

Zero third-party Python packages required. Just drop `webmizer.py` in a folder and run it.

---

## ✨ Features

- **Recursive scanning:** finds media files in the script's directory and all subdirectories.
- **Saves in place:** writes converted files next to the originals using the same filename.
- **Safe by default:** skips files if the converted output already exists (never overwrites).
- **Clean failure handling:** if FFmpeg fails on a file, any incomplete output is removed and processing continues.
- **Upfront FFmpeg check:** exits immediately with installation instructions if FFmpeg is missing from your `PATH`.
- **Optional cleanup:** asks at the end whether you want to delete original files (only deletes originals that were converted successfully).
- **Animated GIF support:** keeps looping when converting `.gif` to `.webp`.

---

## 📦 Requirements

- **Python 3.9+** (standard library only — no `pip install` needed)
- **FFmpeg** installed and available in your system `PATH`

### 🛠️ Installing FFmpeg

| OS | Command |
|---|---|
| **Windows** | `winget install Gyan.FFmpeg` |
| **macOS** | `brew install ffmpeg` |
| **Linux (Debian/Ubuntu)** | `sudo apt install ffmpeg` |

After installing, reopen your terminal and verify:

```bash
ffmpeg -version
```

---

## 🚀 Usage

1. Copy `webmizer.py` into the folder you want to process.
2. Open a terminal in that folder and run:

   ```bash
   python webmizer.py
   ```

   *(On macOS/Linux, you may need `python3 webmizer.py`.)*

3. The script will:
   - Check that `ffmpeg` is available.
   - Search the current folder and all subfolders for matching video and photo files.
   - Convert each file to `.webm` or `.webp` next to the original.
   - Print a summary of how many files were converted.
   - If at least one file was converted, ask:

     ```text
     Do you want to delete the old files? [s/N]:
     ```

     - Type **`s`** or **`S`** to delete **only** the original files that converted successfully.
     - Press **Enter** or type **anything else** to keep all original files (default).

---

## 🧩 Supported Formats

| Type | Input Extensions | Output | FFmpeg Settings | Status in `main()` |
|---|---|---|---|---|
| **Video** | `.mp4`, `.mkv`, `.avi`, `.mov`, `.flv`, `.wmv` | `.webm` | `libvpx-vp9`, `-crf 30`, `-b:v 0`, `libopus` | Active |
| **Photo / GIF** | `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.tiff`, `.tif`, `.avif`, `.heic`, `.heif`, `.jxl`, `.raw`, `.cr2`, `.cr3`, `.nef`, `.arw`, `.dng`, `.orf`, `.rw2` | `.webp` | `libwebp`, `-q:v 80`, `-loop 0` | Active |
| **Audio** | `.mp3`, `.wav`, `.flac`, `.aac`, `.m4a`, `.wma`, `.ogg`, `.aiff`, `.alac` | `.opus` | `libopus`, `-b:a 128k` | Conversion implemented, not yet included in `main()` |

Files already in `.webm`, `.webp`, or `.opus` are intentionally excluded so they are not re-encoded.

---

## ⚠️ Important Notes

- **Back up important folders first** — especially if you plan to answer `s` to delete the originals.
- **No folder exclusions yet:** `webmizer.py` scans every subfolder under its location, including directories like `.git` or `node_modules` if present. Run it inside your media/assets folder rather than a huge repo root when possible.
- **Filename collisions:** if two files share the same name with different extensions in the same folder (e.g. `banner.png` and `banner.jpg`), both map to `banner.webp`. The first one is converted and the second is skipped.
- **Camera RAW files:** depending on your FFmpeg build, some RAW formats (`.cr2`, `.cr3`, `.nef`, `.arw`, etc.) may fail to decode. The script logs the error, cleans up any partial output, and keeps going.
- **Encoding speed:** VP9 (`.webm`) produces great quality at small file sizes, but encoding large videos can take noticeable time.

---

## ⚙️ Customization

All settings live directly inside `webmizer.py`:

- **Extensions:** edit `video_extensions`, `photo_extensions`, or `audio_extensions` at the top of the file.
- **Video quality:** adjust `-crf` inside `convert_files_by_extension` (lower = better quality and larger file; `28–35` is a good balance).
- **Image quality:** adjust `-q:v` inside `convert_files_by_extension` (`0–100`, default `80`).
- **Audio bitrate:** adjust `-b:a` inside `convert_files_by_extension` (default `128k`).

---

## 📁 Project Structure

```text
webmizer/
├── webmizer.py   # Main script
└── README.md     # Documentation
```

## 🪪 License

This project is released into the public domain under the **[Unlicense](https://unlicense.org/)**.

You are completely free to copy, use, modify, distribute, and repurpose this code however you want — for personal or commercial projects — with no attribution or credit required. It is provided "as is", without warranty of any kind.
