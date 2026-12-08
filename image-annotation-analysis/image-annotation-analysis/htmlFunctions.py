def make_HTML_box(body):
    """
    Create a styled HTML box containing the provided body string.
    Parameters
        body : A string containing HTML elements (typically many <span> words)
            that will be placed inside the box.
    Returns:
        A formatted HTML <div> element containing the body content.
        The box includes styling such as width, padding, background
        gradient, rounded corners, and shadow for a more polished look.
    """

    # HTML container for the words
    box_str = """<div style="
        width:700px;
        margin:40px auto;
        padding:25px;
        background:linear-gradient(135deg,#ffffff,#f3f6fa);
        border-radius:12px;
        box-shadow:0 6px 18px rgba(0,0,0,0.15);
        border:1px solid #d6dde6;
        text-align:center;
        line-height:1.6;
        font-family:'Segoe UI', Helvetica, Arial, sans-serif;">
        {:s}
    </div>
    """
    # Insert the body string into the HTML template
    return box_str.format(body)


def make_HTML_word(word, cnt, high, low):
    """
    Generate an HTML span element for a single word.
    The size and color of the word depend on its frequency count.
    Words with higher counts appear larger and with warmer colors.
    Parameters:
        word (str): The word to display.
        cnt (int): The frequency count of the word.
        high (int): The highest count among all words.
        low (int): The lowest count among all words.
    Returns:
        An HTML <span> element with font size and color styling.
    """

    # Maximum and minimum font sizes used for scaling
    htmlBig = 96
    htmlLittle = 16

    # Normalize the count so it falls between 0 and 1
    ratio = (cnt - low) / float(high - low)

    # Scale the font size between htmlLittle and htmlBig
    fontsize = htmlBig * ratio + (1 - ratio) * htmlLittle
    fontsize = int(fontsize)

    # Generate a color gradient based on the ratio
    # sophisticated color gradient (deep blue -> teal -> gold)
    # Lower counts -> cooler colors
    # Higher counts -> warmer colors
    red = int(40 + ratio * 180)
    green = int(90 + ratio * 120)
    blue = int(150 - ratio * 120)

    # HTML template for a word
    word_str = '<span style="font-size:{}px; color:rgb({},{},{}); margin:8px; display:inline-block; font-weight:500;">{}</span>'

    # Insert values into the HTML template
    return word_str.format(fontsize, red, green, blue, word)


def print_HTML_file(body, title):
    """
    Create a full HTML page and write it to a file.
    The function inserts the provided HTML body into a simple
    webpage structure with a title and header.
    Parameters:
        body (str): The HTML content to place inside the page (typically the word box).
        title (str): The page title and also the output filename (title.html).

    Returns: None
    """

    # Open an HTML file for writing
    fd = open(title + '.html', 'w')

    # Basic HTML page structure
    theStr = """
<html>

<head>
<title>""" + title + """</title>
</head>

<body style="
    background:#eef2f7;
    margin:0;
    padding:0;
    font-family:'Segoe UI', Helvetica, Arial, sans-serif;">

<h1 style="
    text-align:center;
    font-weight:300;
    letter-spacing:2px;
    color:#2c3e50;
    margin-top:40px;">
""" + title + """</h1>

""" + body + """

<hr style="width:60%; margin:40px auto; border:0; border-top:1px solid #ccd3db;">

</body>

</html>
"""
    # Write the HTML content to the file
    fd.write(theStr)
    fd.close()


# example usage
def main():

    # you can replace this by the list you generated in option w for example, if your list is of this form
    # otherwise, just modify the code based on your data structure
    pairs = [
        ('hi',25), ('there',6), ('mom',50), ('fred',19), ('bill',30),
        ('hello',42), ('python',38), ('code',45), ('student',22),
        ('class',28), ('computer',34), ('science',41), ('data',36),
        ('algorithm',27), ('function',24), ('variable',18), ('loop',20),
        ('condition',17), ('debug',15), ('compile',12), ('program',33),
        ('keyboard',9), ('screen',11), ('internet',26), ('software',29)
    ]

    # Extract the counts from the list of pairs
    counts = [cnt for word, cnt in pairs]

    # Automatically compute high and low counts
    high_count = max(counts)
    low_count = min(counts)

    # String that will hold all formatted words
    body = ''

    # Wrap the words inside a styled HTML box
    for word, cnt in pairs:
        body = body + " " + make_HTML_word(word, cnt, high_count, low_count)

    # Generate the final HTML file
    # The file will be saved as "testFile.html" in the same folder
    # browse to that folder and double-click on it, it will automatically open in your default browser.
    box = make_HTML_box(body)
    print_HTML_file(box, 'testFile')

main()