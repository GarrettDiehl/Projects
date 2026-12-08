################################################################################
# Computer Project 06
#
# Description:
# This program analyzes image data from a JSON dataset based on the MSCOCO format.
# It reads image annotations and category mappings from external files and allows
# the user to explore the data through a menu-driven interface.
#
# The program performs the following tasks:
# 1. Prompts the user to enter file names for an image file and a category file.
# 2. Reads and stores the data using a dictionary of dictionaries structure.
# 3. Displays all categories present in the dataset in sorted order.
# 4. Allows the user to search for images containing a specific category.
# 5. Finds the category with the maximum total number of instances across all images.
# 6. Finds the category that appears in the largest number of images.
# 7. Processes image captions to determine the most frequent meaningful words.
# 8. Filters out stop words, punctuation, numbers, and short words from captions.
# 9. Sorts results based on multiple criteria including frequency and word length.
# 10. Repeats menu operations until the user chooses to quit the program.
#
# This program demonstrates file processing, dictionaries, sets, sorting,
# string manipulation, and modular program design using multiple functions.
################################################################################




import json, string
from operator import itemgetter

STOP_WORDS = ['a', 'an', 'the', 'in', 'on', 'of', 'is', 'was', 'am', 'i', 'me', 'you', 'and', 'or', 'not', 'this',
              'that', 'to', 'with', 'his', 'hers', 'out', 'it', 'as', 'by', 'are', 'he', 'her', 'at', 'its']

BANNER = (
    "============================================================\n"
    "                MSCOCO Image Data Explorer                  \n"
    "============================================================\n"
    "              .---------------------------.                 \n"
    "              |   [ ]      CAMERA     [ ] |                \n"
    "              |                           |                \n"
    "              |       +-----------+       |                \n"
    "              |       |  IMAGE    |       |                \n"
    "              |       | ANALYSIS  |       |                \n"
    "              |       +-----------+       |                \n"
    "              '---------------------------'                \n"
    "      Analyze objects and captions using JSON data         \n"
    "============================================================\n"
)

MENU = (
    "\n Select from the menu:\n"
    "    c. display categories\n"
    "    f. find images by category\n"
    "    i. find max instances of categories\n"
    "    m. find max number of images of categories\n"
    "    w. display the top words in captions\n"
    "    h. Show menu\n"
    "    q. Quit\n"
)


def open_file(s):
    """Prompt user for a file name until it can be opened."""
    while True:
        filename = input(f"\n:~Enter a {s} file name ~:")
        try:
            return open(filename, 'r')
        except FileNotFoundError:
            print("File not found.  Try again.")


def read_files(fp1, fp2):
    """Read JSON image data and category mapping file, return two dictionaries."""
    data_dict = json.load(fp1)
    category_dict = {}
    for line in fp2:
        parts = line.strip().split()
        category_dict[int(parts[0])] = parts[1]
    fp1.close()
    fp2.close()

    return data_dict, category_dict


def getallcategories(data_dict, category_dict):
    """Return sorted list of category names used in the dataset."""

    category_set = set()
    for image in data_dict:
        for num in data_dict[image]['bbox_category_label']:
            category_set.add(category_dict[num])
    return sorted(category_set)


def getvalidcategory(categories):
    """Prompt user until a valid category from the list is entered."""
    while True:
        user_input = input("\n:~Choose a category from the list above ~:").lower()
        if user_input in categories:
            return user_input
        print("Incorrect category choice.")


def findimagesbycategory(data_dict, category_dict, category_name):
    """Return sorted list of image IDs containing the given category."""
    result = []
    for imageid in data_dict:
        for num in data_dict[imageid]['bbox_category_label']:
            if category_dict[num] == category_name:
                result.append(imageid)
                break
    return sorted(result, key=int)


def countcategories(data_dict, category_dict):
    """Count total occurrences of each category across all images."""
    counts = {}
    for imageid in data_dict:
        for num in data_dict[imageid]['bbox_category_label']:
            name = category_dict[num]
            counts[name] = counts.get(name, 0) + 1

    return counts


def findmax(counts):
    """Find category with maximum count, using alphabetical tie-breaking."""
    max_count = max(counts.values())
    max_categories = [cat for cat in counts if counts[cat] == max_count]
    return sorted(max_categories)[0], max_count


def countcategoryimages(data_dict, category_dict):
    """Return dictionary of category -> number of images it appears in."""

    counts = {}
    for image_id in data_dict:
        labels = data_dict[image_id]['bbox_category_label']
        unique_labels = set(labels)
        for num in unique_labels:
            name = category_dict[num]
            if name in counts:
                counts[name] += 1
            else:
                counts[name] = 1
    return counts


def cleanword(word):
    """Clean word by removing punctuation and filtering invalid words."""
    word = word.lower()
    word = word.strip(string.punctuation)
    if word == "":
        return None
    if word in STOP_WORDS:
        return None
    if word.isdigit():
        return None
    if len(word) < 3:
        return None

    return word

def countwords(data_dict):
    """Return dictionary of word -> frequency from captions."""
    wordcounts = {}
    for imageid in data_dict:
        captions = data_dict[imageid]['cap_list']
        for caption in captions:
            words = caption.split()

            for word in words:
                cleaned = cleanword(word)

                if cleaned is not None:
                    if cleaned in wordcounts:
                        wordcounts[cleaned] += 1
                    else:
                        wordcounts[cleaned] = 1

    return wordcounts


def sortwords(word_counts):
    """Return sorted list of (word, count) tuples based on rules."""
    items = list(word_counts.items())
    items.sort(key=lambda x: (-x[1], -len(x[0]), x[0][::-1]))
    return items


def getvalidnumber():
    """Prompt user until a valid positive integer is entered."""
    while True:
        user_input = input("\n:~Enter number of desired words ~:")
        if not user_input.isdigit() :
            print("Error: input must be a positive integer")
            continue
        num = int(user_input)
        if num <= 0:
            print("Error: input must be a positive integer")
        else:
            return num


def main():
    print(BANNER)

    fp_json = open_file("JSON image")
    fp_cat = open_file("category")

    data_dict, category_dict = read_files(fp_json, fp_cat)

    while True:
        choice = input("\n:~ Enter Menu Choice ~:").strip().lower()
        if choice == 'q':
            print("\nThank you for exploring the MSCOCO dataset. Have a great day!")
            break
        elif choice == 'h':
            print(MENU)
        elif choice == 'c':
            categories = getallcategories(data_dict, category_dict)
            print("\nCategories:")
            print(", ".join(categories))

        elif choice == 'f':
            categories = getallcategories(data_dict, category_dict)
            print("\nCategories available:")
            print(", ".join(categories))

            user_category = getvalidcategory(categories)
            images = findimagesbycategory(data_dict, category_dict, user_category)

            print(f"\nThe category '{user_category}' appears in the following images:")
            print(", ".join(images))

        elif choice == 'i':
            counts = countcategories(data_dict, category_dict)
            cat, count = findmax(counts)
            print(f"\nMax instances: the category '{cat}' appears {count} times in images.")

        elif choice == 'm':
            counts = countcategoryimages(data_dict, category_dict)
            cat, count = findmax(counts)
            print(f"\nMax images: the category '{cat}' appears in {count} images.")

        elif choice == 'w':
            num = getvalidnumber()
            word_counts = countwords(data_dict)
            sorted_words = sortwords(word_counts)

            print(f"\nTop {num} words in captions:")
            print(f"\n{'word':<14s}{'count':>6s}")
            for word, count in sorted_words[:num]:
                print(f"{word:<14s}{count:>6d}")

        else:
            print("Incorrect choice.  Please try again.")


if __name__ == "__main__":
    main()