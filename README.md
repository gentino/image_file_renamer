# Image Renamer

## Description
This is a simple Python program that automatically renames image files in an `images` folder. It searches for `.jpg`, `.jpeg`, and `.png` files, then renames them in order using the format `etc01.jpg`, `etc02.jpg`, `etc03.jpg`, and so on.

## Features
- Finds the `images` folder automatically.
- Checks if the folder exists.
- Reads all image files in the folder.
- Sorts the image files alphabetically.
- Renames up to the first 50 images.
- Displays the old and new file names.
- Prints a completion message when finished.

## Requirements
- Python 3.x

## Module Used
- `os`

## Folder Structure

```
project/
│
├── rename_images.py
└── images/
    ├── image1.jpg
    ├── photo.png
    ├── picture.jpeg
    └── ...
```

## How to Run
1. Place your image files inside the `images` folder.
2. Save the program as a `.py` file.
3. Open a terminal or command prompt.
4. Run the program:
   ```bash
   python file_namer.py
   ```
5. The image files will be renamed automatically.

## Sample Output

```
image1.jpg → etc01.jpg
photo.png → etc02.jpg
picture.jpeg → etc03.jpg

Done! All images renamed
```

## Author
Onukwube Miracle Obike (A 15)
