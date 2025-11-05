import os
import pandas as pd
from pathlib import Path
import sys


def rename_files(directory: str, csv_file: str, dry_run: bool = True):
    """
    Rename files in a directory based on mappings in a CSV file.
    
    Args:
        directory: Path to the directory containing files to rename
        csv_file: Path to the CSV file with old_name and new_name columns
        dry_run: If True, only show what would be renamed without actually renaming
    """
    # Convert to Path objects for better path handling
    dir_path = Path(directory)
    csv_path = Path(csv_file)
    
    # Validate directory exists
    if not dir_path.exists():
        print(f"❌ Error: Directory '{directory}' does not exist!")
        return False
    
    if not dir_path.is_dir():
        print(f"❌ Error: '{directory}' is not a directory!")
        return False
    
    # Validate CSV file exists
    if not csv_path.exists():
        print(f"❌ Error: CSV file '{csv_file}' does not exist!")
        return False
    
    # Read the CSV file
    try:
        df = pd.read_csv(csv_path)
    except Exception as e:
        print(f"❌ Error reading CSV file: {e}")
        return False
    
    # Validate required columns
    required_columns = ['old_name', 'new_name']
    if not all(col in df.columns for col in required_columns):
        print(f"❌ Error: CSV file must contain columns: {required_columns}")
        print(f"   Found columns: {list(df.columns)}")
        return False
    
    # Remove any rows with missing values
    df = df.dropna(subset=required_columns)
    
    if len(df) == 0:
        print("❌ Error: No valid records found in CSV file!")
        return False
    
    print(f"\n📋 Found {len(df)} rename mappings in CSV file")
    print(f"📁 Target directory: {dir_path.absolute()}\n")
    
    # Build a dictionary of files in the directory (base name -> full path)
    files_in_dir = {}
    for file_path in dir_path.iterdir():
        if file_path.is_file():
            # Get the base name without extension
            base_name = file_path.stem
            files_in_dir[base_name] = file_path
    
    print(f"📂 Found {len(files_in_dir)} files in directory\n")
    
    # Process each renaming
    success_count = 0
    error_count = 0
    not_found_count = 0
    
    for index, row in df.iterrows():
        old_base_name = str(row['old_name']).strip()
        new_base_name = str(row['new_name']).strip()
        
        # Find the file with matching base name
        if old_base_name not in files_in_dir:
            print(f"⚠️  File not found with base name: '{old_base_name}'")
            not_found_count += 1
            continue
        
        old_path = files_in_dir[old_base_name]
        # Get the extension from the original file and preserve it
        extension = old_path.suffix
        new_path = dir_path / f"{new_base_name}{extension}"
        
        # Check if new name already exists (and it's not the same file)
        if new_path.exists() and old_path != new_path:
            print(f"⚠️  Cannot rename '{old_path.name}' -> '{new_path.name}': Target file already exists!")
            error_count += 1
            continue
        
        # Check if old and new names are the same
        if old_path.stem == new_base_name:
            print(f"ℹ️  Skipping '{old_path.name}': Same as new name")
            continue
        
        # Perform the rename
        if dry_run:
            print(f"🔍 Would rename: '{old_path.name}' -> '{new_path.name}'")
            success_count += 1
        else:
            try:
                old_path.rename(new_path)
                print(f"✅ Renamed: '{old_path.name}' -> '{new_path.name}'")
                success_count += 1
            except Exception as e:
                print(f"❌ Error renaming '{old_path.name}': {e}")
                error_count += 1
    
    # Summary
    print(f"\n{'='*60}")
    print(f"📊 SUMMARY")
    print(f"{'='*60}")
    if dry_run:
        print(f"   Mode: DRY RUN (no files were actually renamed)")
    else:
        print(f"   Mode: LIVE (files were renamed)")
    print(f"   ✅ Successful: {success_count}")
    print(f"   ❌ Errors: {error_count}")
    print(f"   ⚠️  Not found: {not_found_count}")
    print(f"{'='*60}\n")
    
    return error_count == 0 and not_found_count == 0


def main():
    """Main function to run the file renamer."""
    
    # Configuration - MODIFY THESE VALUES
    DIRECTORY = r"C:\path\to\your\directory"  # Directory containing files to rename
    CSV_FILE = r"C:\path\to\your\mappings.csv"  # Path to CSV file with mappings
    
    print("="*60)
    print("🔄 FILE RENAMER")
    print("="*60)
    
    # First, do a dry run to show what would happen
    print("\n🔍 DRY RUN - Checking what would be renamed...\n")
    rename_files(DIRECTORY, CSV_FILE, dry_run=True)
    
    # Ask for confirmation
    response = input("\n❓ Do you want to proceed with the actual renaming? (yes/no): ").strip().lower()
    
    if response in ['yes', 'y']:
        print("\n🚀 Proceeding with actual renaming...\n")
        success = rename_files(DIRECTORY, CSV_FILE, dry_run=False)
        
        if success:
            print("✨ All files renamed successfully!")
        else:
            print("⚠️  Renaming completed with some issues. Please check the output above.")
    else:
        print("\n❌ Renaming cancelled by user.")


if __name__ == "__main__":
    main()
