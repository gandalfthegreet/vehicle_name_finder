#!/usr/bin/env python3
import os
import re
from pathlib import Path

def find_vehicle_names(search_paths=None, ignore_paths=None):
    """
    Search for all vehicles.meta files in specified directories
    and extract vehicle spawn names from <modelName> tags.

    Args:
        search_paths (list): List of paths to search for vehicles.meta files
        ignore_paths (list): List of paths to ignore during search
    """
    # Default search paths if not provided - search everything
    if search_paths is None:
        search_paths = [
            # r"C:\YOUR_SERVER\txData\Qbox_Q1875T.base\resources"
            r"C:\YOUR_SERVER\txData\Qbox_Q1875T.base\resources\[vehicle]\gta5-mods",
        ]

    # Default paths to ignore if not provided - empty by default
    if ignore_paths is None:
        ignore_paths = [
            # Add your ignore paths here or leave empty to search everything
            # Example: r"C:\YOUR_SERVER\txData\Qbox_Q1875T.base\resources\[streaming]\[Vehicles]\[Wheels]"
            # r"C:\YOUR_SERVER\txData\Qbox_Q1875T.base\resources"

        ]

    # List to store all vehicle names
    vehicle_names = []

    # Pattern to match <modelName>vehicle_name_here</modelName>
    model_name_pattern = re.compile(r'<modelName>(.*?)</modelName>')

    print(f"Searching for vehicles.meta files in {len(search_paths)} directories:")
    for path in search_paths:
        print(f"  - {path}")
    if ignore_paths:
        print(f"Ignoring paths: {', '.join(ignore_paths)}")
    else:
        print("No paths ignored - searching everything")
    print("This may take a few minutes depending on the directory size...\n")

    # Search through all specified directories
    for base_dir in search_paths:
        if not os.path.exists(base_dir):
            print(f"Warning: Directory does not exist: {base_dir}")
            continue

        # Walk through all directories and files
        for root, dirs, files in os.walk(base_dir):
            # Skip ignored paths
            if any(root.startswith(ignore_path) for ignore_path in ignore_paths):
                continue

            for file in files:
                if file.lower() == 'vehicles.meta':
                    file_path = os.path.join(root, file)
                    print(f"Found vehicles.meta file: {file_path}")

                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            content = f.read()

                            # Find all modelName entries
                            matches = model_name_pattern.findall(content)
                            for match in matches:
                                if match.strip():  # Only add non-empty names
                                    vehicle_names.append(match.strip())
                                    print(f"  Found vehicle: {match}")

                    except Exception as e:
                        print(f"  Error reading {file_path}: {e}")

    # Remove duplicates while preserving order
    unique_vehicle_names = []
    seen = set()
    for name in vehicle_names:
        if name not in seen:
            seen.add(name)
            unique_vehicle_names.append(name)

    # Save results to a file
    output_file = os.path.join(os.path.dirname(__file__), 'vehicle_spawn_names.txt')
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("Vehicle Spawn Names Found:\n")
        f.write("=" * 50 + "\n\n")
        for i, name in enumerate(unique_vehicle_names, 1):
            f.write(f"{i}. {name}\n")

    print(f"\nSearch complete!")
    print(f"Found {len(unique_vehicle_names)} unique vehicle spawn names.")
    print(f"Results saved to: {output_file}")

    return unique_vehicle_names

def main():
    """Main function - search everything by default"""
    # Search everything with no ignores
    find_vehicle_names()

if __name__ == "__main__":
    main()
