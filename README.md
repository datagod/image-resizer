# Image Resizer

A simple Windows-friendly tool that batch-resizes every image in a folder and saves the results to a `Processed` subfolder.

![Before and after demo](demo.png)

## Features

- Resizes all images in a target folder (JPG, PNG, WebP, BMP, TIFF, GIF)
- Default output width: **1600 px** (height scales proportionally)
- Default JPEG/WebP quality: **90%**
- Saves resized files to `Processed/` inside the source folder
- Does not upscale images that are already smaller than the target width
- Preserves original filenames

## Requirements

- Windows 10 or later
- [Python 3.10+](https://www.python.org/downloads/)

## Setup

1. Clone this repository:

   ```bat
   git clone https://github.com/datagod/image-resizer.git
   cd image-resizer
   ```

2. Install dependencies:

   ```bat
   pip install -r requirements.txt
   ```

## Usage

### Option 1: Drag and drop (easiest)

Drag a folder of images onto `resize_images.bat`.

### Option 2: Command line

```bat
python resize_images.py "C:\path\to\your\photos"
```

### Custom width and quality

```bat
python resize_images.py "C:\path\to\your\photos" -w 1920 -q 85
```

### Process the current directory

```bat
python resize_images.py
```

## Example

Given a folder like this:

```text
Photos/
  vacation_01.jpg   (3840 x 2160)
  vacation_02.png   (2400 x 1600)
```

Running the tool produces:

```text
Photos/
  vacation_01.jpg
  vacation_02.png
  Processed/
    vacation_01.jpg   (1600 x 900)
    vacation_02.png   (1600 x 1067)
```

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `folder` | `.` | Folder containing images to resize |
| `-w`, `--width` | `1600` | Target width in pixels |
| `-q`, `--quality` | `90` | Output quality for JPEG/WebP (1-100) |

## Notes

- Only files in the top level of the target folder are processed (not subfolders).
- PNG files with transparency are kept as PNG. If a transparent image were saved as JPEG, it would be flattened onto a white background.
- The `Processed` folder is created automatically if it does not exist.

## License

MIT