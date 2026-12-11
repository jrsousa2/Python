# USED TO CHECK THE DISK SPACE TAKEN UP BY:
# WOLFRAM
# TOPAZ
# ETC

import os

ROOT = "C:\\"

results = []

def get_dir_size(path):
    total = 0

    for root, dirs, files in os.walk(path):
        for file in files:
            filepath = os.path.join(root, file)

            try:
                total += os.path.getsize(filepath)
            except (OSError, PermissionError):
                pass

    return total

keyword="Wolfram"

# COUNTING NUMBER OF DIRS
print("\nCounting number of subdirs...")
total_dirs = sum(len(dirs) for root, dirs, files in os.walk(ROOT))
print(f"Found {total_dirs} subdirs")

print("Creating list of directories...")
dir_cnt = 0
for root, dirs, files in os.walk(ROOT):

    # Find Topaz directories at this level
    dir_cnt = dir_cnt + 1
    if dir_cnt % 2000==0:
        print(f"Checking dir {dir_cnt } of {total_dirs}")
    # print(f"Getting subdirs with keyword {keyword}")
    topaz_dirs = [d for d in dirs if keyword.lower() in d.lower()]

    for dirname in topaz_dirs:
        full_path = os.path.join(root, dirname)

        size = get_dir_size(full_path)
        file_count = sum(len(files) for root, dirs, files in os.walk(full_path))

        results.append((full_path, size, file_count))

    # Do not recurse into directories already identified
    dirs[:] = [d for d in dirs
        if keyword.lower() not in d.lower()]


# Display results by descending size
results.sort(key=lambda x: x[1], reverse=True)

print(f"\n{keyword} directories - descending size\n")

# DISPLAYS THE RESULTS
for path, size, file_count in results:
    print(f"{path}: {file_count} files -- {size / (1024**2):.2f} MB")

print("\n" + "-" * 90)
print(f"Total directories found: {len(results)}")
print(f"Combined size: {sum(s for _, s, _ in results) / (1024**2):,.2f} MB")


