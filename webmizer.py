from pathlib import Path
import shutil
import subprocess


# Defining what extensions we are looking for
video_extensions = {'.mp4', '.mkv', '.avi', '.mov', '.flv', '.wmv'}
photo_extensions = {
    ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".tif",
    ".avif", ".heic", ".heif", ".jxl", ".raw", ".cr2",
    ".cr3", ".nef", ".arw", ".dng", ".orf", ".rw2",
}
audio_extensions = {
    ".mp3", ".wav", ".flac", ".aac", ".m4a", ".wma", ".ogg", ".aiff", ".alac",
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


def convert_files_by_extension(files: list[Path]) -> tuple[list[Path], list[Path]]:
    # Armazena os arquivos gerados e os originais correspondentes que tiveram sucesso
    converted_files: list[Path] = []
    converted_originals: list[Path] = []

    for input_file in files:
        extension = input_file.suffix.lower()

        # Escolhe o formato de saída e os parâmetros do ffmpeg conforme o tipo de mídia
        if extension in video_extensions:
            output_file = input_file.with_suffix(".webm")
            command = [
                "ffmpeg",
                "-i", str(input_file),   # Arquivo de entrada
                "-c:v", "libvpx-vp9",    # Codec de vídeo VP9 (padrão do WebM)
                "-crf", "30",            # Qualidade constante (menor = melhor e maior)
                "-b:v", "0",             # Permite que o -crf controle a qualidade no VP9
                "-c:a", "libopus",       # Codec de áudio Opus (padrão do WebM)
                "-n",                    # Nunca sobrescreve arquivo existente
                str(output_file),        # Arquivo de saída
            ]
        elif extension in photo_extensions:
            output_file = input_file.with_suffix(".webp")
            command = [
                "ffmpeg",
                "-i", str(input_file),   # Arquivo de entrada
                "-c:v", "libwebp",       # Codec de imagem WebP
                "-q:v", "80",            # Qualidade de 0 a 100
                "-loop", "0",            # Mantém o loop se a entrada for GIF animado
                "-n",                    # Nunca sobrescreve arquivo existente
                str(output_file),        # Arquivo de saída
            ]
        elif extension in audio_extensions:
            output_file = input_file.with_suffix(".opus")
            command = [
                "ffmpeg",
                "-i", str(input_file),   # Arquivo de entrada
                "-c:a", "libopus",       # Codec de áudio Opus (padrão moderno para web)
                "-b:a", "128k",          # Bitrate de áudio (128 kbps é ótimo equilíbrio)
                "-n",                    # Nunca sobrescreve arquivo existente
                str(output_file),        # Arquivo de saída
            ]
        else:
            print(f"[IGNORADO] Extensão não suportada: {input_file}")
            continue

        # Pula se o arquivo convertido já existir na mesma pasta
        if output_file.exists():
            print(f"[PULADO] Já existe: {output_file}")
            continue

        try:
            print(f"[CONVERTENDO] {input_file.name} -> {output_file.name}")
            subprocess.run(command, check=True)
            print(f"[OK] Salvo em: {output_file}")
            converted_files.append(output_file)
            converted_originals.append(input_file)
        except subprocess.CalledProcessError:
            # Remove arquivo incompleto caso o ffmpeg falhe durante a conversão
            if output_file.exists():
                output_file.unlink()
            print(f"[ERRO] Falha ao converter: {input_file}")

    return converted_files, converted_originals


def main():
    # Para o script imediatamente se o FFmpeg não estiver instalado ou não estiver no PATH
    if shutil.which("ffmpeg") is None:
        print("Error: FFmpeg is required to run this script, but it was not found on your system.")
        print("Please install FFmpeg and make sure it is available in your PATH:")
        print("  Windows: winget install Gyan.FFmpeg")
        print("  macOS:   brew install ffmpeg")
        print("  Linux:   sudo apt install ffmpeg")
        raise SystemExit(1)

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

    converted_files, converted_originals = convert_files_by_extension(video_files + photo_files)
    print(f"Total converted files: {len(converted_files)}")

    # Só pergunta se houver originais que foram convertidos com sucesso
    if converted_originals:
        answer = input("Do you want to delete the old files? [s/N]: ").strip().lower()

        # Apenas "s" ou "S" apaga os originais; qualquer outra resposta mantém os arquivos
        if answer == "s":
            deleted_count = 0
            for original_file in converted_originals:
                try:
                    if original_file.exists():
                        original_file.unlink()
                        deleted_count += 1
                except OSError as error:
                    print(f"[ERRO] Could not delete {original_file}: {error}")
            print(f"Deleted {deleted_count} old files.")
        else:
            print("Old files were kept.")

if __name__ == "__main__":
    main()