from pathlib import Path


# Defining what extensions we are looking for
video_extensions = {'.mp4', '.mkv', '.avi', '.mov', '.flv', '.wmv'}
photo_extensions = {
    ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".tif",
    ".avif", ".heic", ".heif", ".jxl", ".raw", ".cr2",
    ".cr3", ".nef", ".arw", ".dng", ".orf", ".rw2",
}

# Getting all media files
def get_files_by_extensions(extensions: set[str]) -> list[Path]:
    # Get current file name
    base_dir = Path(__file__).resolve().parent

    # Create a list to store the found files
    files: list[Path] = []

    # Search for files in the base directory and its subdirectories
    for item in base_dir.rglob("*"):
        # Ignore directories: only continue if the item is an actual file
        if not item.is_file():
            continue

        # Get the file extension (e.g., ".MP4") and convert it to lowercase (e.g., ".mp4")
        extension = item.suffix.lower()

        # If the extension is in the set we received, add the file to the list
        if extension in extensions:
            files.append(item)

    # Return the final list of found files (which may be empty if nothing is found)
    return files

def main():
    print("Starting media file search...")
    # Get all video files and inform progress in real time
    video_files = get_files_by_extensions(video_extensions)
    print(f"Found {len(video_files)} video files.")

    for video_file in video_files:
        print(f"Video file: {video_file}")

    # Get all photo files and inform progress in real time
    photo_files = get_files_by_extensions(photo_extensions)
    print(f"Found {len(photo_files)} photo files.")

    for photo_file in photo_files:
        print(f"Photo file: {photo_file}")

if __name__ == "__main__":
    main()