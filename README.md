# File Renamer

A Python application that renames files in a directory based on mappings defined in a CSV file.

## Features

- ✅ Rename any file type (images, audio, video, documents, etc.)
- 🔍 Dry run mode to preview changes before applying them
- 📋 CSV-based mapping for easy management
- ⚠️ Validation and error checking
- 🎯 User confirmation before renaming
- 📊 Detailed summary of operations

## Requirements

- Python 3.13+
- pandas

## Installation

1. Clone or download this project
2. Install dependencies:
   ```bash
   pip install pandas
   ```

   OR

   ```bash
   uv sync
   ```

## Usage

### 1. Create your CSV file

Create a CSV file with two columns: `old_name` and `new_name`

**Note:** You only need to specify the base name WITHOUT the extension. The script automatically preserves the original file extension.

Example (`mappings.csv`):
```csv
old_name,new_name
1,John Doe
2,Jane Doe
3,Andrew Smith
```

### 2. Configure the script

Edit `main.py` and update these variables:

```python
DIRECTORY = r"C:\path\to\your\directory"  # Directory containing files to rename
CSV_FILE = r"C:\path\to\your\mappings.csv"  # Path to CSV file with mappings
```

### 3. Run the script

```bash
python main.py
```

OR

```bash
uv run python main.py
```

The script will:
1. First perform a **dry run** showing what would be renamed
2. Ask for your confirmation
3. If you confirm, proceed with the actual renaming

## CSV File Format

The CSV file must have these columns:
- `old_name`: The current base name of the file (WITHOUT extension)
- `new_name`: The new base name you want for the file (WITHOUT extension)

**Important Notes:**
- **Do NOT include file extensions** - the script automatically preserves the original extension
- File names should be just the base name (e.g., `1`, `2`, `John Doe`, not `1.JPG`)
- The CSV file can be in the same directory as the files or anywhere else
- Empty rows are automatically skipped

## Example

Given this directory structure:
```
C:\certificates\
├── 1.JPG
├── 2.JPG
├── 3.png
└── mappings.csv
```

And `mappings.csv` contains:
```csv
old_name,new_name
1,John Doe
2,Jane Doe
3,Andrew Smith
```

After running the script, the directory will look like:
```
C:\certificates\
├── John Doe.JPG
├── Jane Doe.JPG
├── Andrew Smith.png
└── mappings.csv
```

## Safety Features

- **Dry run first**: Always shows what will happen before making changes
- **User confirmation**: Asks for approval before renaming
- **Validation**: Checks if files exist before attempting to rename
- **Collision detection**: Won't overwrite existing files
- **Error handling**: Reports issues clearly without crashing

## Troubleshooting

### "File not found" error
- Make sure the file base names in the CSV match exactly (excluding the extension)
- Example: For file `1.JPG`, use `1` in the CSV, not `1.JPG`
- Check that files are in the specified directory

### "Target file already exists" error
- Another file with the new name already exists
- Choose a different new name or remove/rename the conflicting file

### CSV reading error
- Ensure your CSV file has the correct column names: `old_name` and `new_name`
- Check that the CSV file is properly formatted

## License

Free to use and modify as needed.
