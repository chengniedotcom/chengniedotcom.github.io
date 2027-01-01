#!/usr/bin/env python3
"""
Combined script to:
1. Parse Goodreads widget HTML and add new books to notes.md
2. Skip books that already exist in notes.md
3. Create a stub _notes/ file for any linked book without one (no exported highlights)
4. Update all book divs with data-year and data-rating attributes from _notes/ files
"""

import html as html_lib
import os
import re
import urllib.parse
from datetime import date
from pathlib import Path
from bs4 import BeautifulSoup


# =============================================================================
# PASTE YOUR GOODREADS WIDGET HTML HERE
# =============================================================================
html = r'''
      <style type="text/css" media="screen">
        .gr_grid_container {
          /* customize grid container div here. eg: width: 500px; */
        }

        .gr_grid_book_container {
          /* customize book cover container div here */
          float: left;
          width: 39px;
          height: 60px;
          padding: 0px 0px;
          overflow: hidden;
        }
      </style>
      <div id="gr_grid_widget_1796063655">
        <!-- Show static html as a placeholder in case js is not enabled - javascript include will override this if things work -->
            <h2>
      <a style="text-decoration: none;" rel="nofollow" href="https://www.goodreads.com/review/list/52165206-cheng-nie?shelf=read&utm_medium=api&utm_source=grid_widget">Cheng's bookshelf: read</a>
    </h2>
  <div class="gr_grid_container">
    <div class="gr_grid_book_container"><a title="Chasing Hope: A Reporter's Life" rel="nofollow" href="https://www.goodreads.com/review/show/9007265663"><img alt="Chasing Hope: A Reporter's Life" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1697717568l/196846120._SX50_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="The Better Angels of Our Nature: Why Violence Has Declined" rel="nofollow" href="https://www.goodreads.com/review/show/1814462998"><img alt="The Better Angels of Our Nature: Why Violence Has Declined" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1311281857l/11107244._SY75_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="我的阿勒泰" rel="nofollow" href="https://www.goodreads.com/book/show/28634773"><img alt="我的阿勒泰" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1501737321l/28634773._SX50_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="Building a Second Brain: A Proven Method to Organize Your Digital Life and Unlock Your Creative Potential" rel="nofollow" href="https://www.goodreads.com/book/show/59616977-building-a-second-brain"><img alt="Building a Second Brain: A Proven Method to Organize Your Digital Life and Unlock Your Creative Potential" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1652891488l/59616977._SY75_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="法治的细节" rel="nofollow" href="https://www.goodreads.com/book/show/59719801"><img alt="法治的细节" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1638157471l/59719801._SX50_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="稻草人手记" rel="nofollow" href="https://www.goodreads.com/book/show/34390505"><img alt="稻草人手记" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1487995444l/34390505._SX50_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="人生的智慧 (西方百年学术经典) (Chinese Edition)" rel="nofollow" href="https://www.goodreads.com/book/show/33555756"><img alt="人生的智慧 (西方百年学术经典)" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1482562149l/33555756._SX50_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="遥远的向日葵地" rel="nofollow" href="https://www.goodreads.com/book/show/38208028"><img alt="遥远的向日葵地" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1516957136l/38208028._SX50_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="Fresh Off the Boat" rel="nofollow" href="https://www.goodreads.com/book/show/15792558-fresh-off-the-boat"><img alt="Fresh Off the Boat" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1349367756l/15792558._SY75_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="棋王·树王·孩子王" rel="nofollow" href="https://www.goodreads.com/book/show/51635116"><img alt="棋王·树王·孩子王" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1582517645l/51635116._SY75_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="少年凯歌" rel="nofollow" href="https://www.goodreads.com/book/show/53362210"><img alt="少年凯歌" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1589126453l/53362210._SX50_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="病隙碎笔" rel="nofollow" href="https://www.goodreads.com/book/show/19309775"><img alt="病隙碎笔" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1386593387l/19309775._SX50_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="我与地坛" rel="nofollow" href="https://www.goodreads.com/book/show/18048869"><img alt="我与地坛" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1484362812l/18048869._SX50_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="The Blank Slate: The Modern Denial of Human Nature" rel="nofollow" href="https://www.goodreads.com/book/show/5752.The_Blank_Slate"><img alt="The Blank Slate: The Modern Denial of Human Nature" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1386925462l/5752._SY75_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="Beyond Training: Mastering Endurance, Health & Life" rel="nofollow" href="https://www.goodreads.com/book/show/18596602-beyond-training"><img alt="Beyond Training: Mastering Endurance, Health & Life" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1386921141l/18596602._SY75_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="撒哈拉的故事" rel="nofollow" href="https://www.goodreads.com/book/show/1207884._"><img alt="撒哈拉的故事" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1336307076l/1207884._SX50_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="How to American: An Immigrant's Guide to Disappointing Your Parents" rel="nofollow" href="https://www.goodreads.com/book/show/35959613-how-to-american"><img alt="How to American: An Immigrant's Guide to Disappointing Your Parents" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1517784874l/35959613._SY75_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="人生不怕从头再来" rel="nofollow" href="https://www.goodreads.com/book/show/28819122"><img alt="人生不怕从头再来" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1454304086l/28819122._SY75_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="Making a Scene" rel="nofollow" href="https://www.goodreads.com/book/show/60604383-making-a-scene"><img alt="Making a Scene" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1657848792l/60604383._SY75_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="Dear Girls: Intimate Tales, Untold Secrets, & Advice for Living Your Best Life" rel="nofollow" href="https://www.goodreads.com/book/show/44600621-dear-girls"><img alt="Dear Girls: Intimate Tales, Untold Secrets, & Advice for Living Your Best Life" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1553635552l/44600621._SY75_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="Free Will" rel="nofollow" href="https://www.goodreads.com/book/show/13259270-free-will"><img alt="Free Will" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1532072045l/13259270._SX50_.jpg" /></a></div>
    <div class="gr_grid_book_container"><a title="The Right to Oblivion: Privacy and the Good Life" rel="nofollow" href="https://www.goodreads.com/book/show/239615457-the-right-to-oblivion"><img alt="The Right to Oblivion: Privacy and the Good Life" border="0" src="https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1754109368l/239615457._SY75_.jpg" /></a></div>
    <br style="clear: both"/><br/><a class="gr_grid_branding" style="font-size: .9em; color: #382110; text-decoration: none; float: right; clear: both" rel="nofollow" href="https://www.goodreads.com/user/show/52165206-cheng-nie">Cheng Nie's favorite books »</a>
  <noscript><br/>Share <a rel="nofollow" href="/">book reviews</a> and ratings with Cheng, and even join a <a rel="nofollow" href="/group">book club</a> on Goodreads.</noscript>
  </div>

      </div>
      <script src="https://www.goodreads.com/review/grid_widget/52165206.Cheng's%20bookshelf:%20read?cover_size=small&hide_link=&hide_title=&num_books=20&order=d&shelf=read&sort=date_read&widget_id=1796063655" type="text/javascript" charset="utf-8"></script>

'''
# =============================================================================


def get_short_title(title):
    """Return the title up to the first subtitle separator (colon, comma, parens, brackets, or spaced hyphen)."""
    return re.split(r'[:(,\[]|\s+-\s+', title)[0].strip()


def get_slug_from_title(title):
    """Generate URL slug from book title."""
    title_core = get_short_title(title)
    slug = re.sub(r'[^\w\s-]', '', title_core.lower())
    slug = re.sub(r'\s+', '-', slug)
    return slug


def get_existing_slugs(notes_md_path):
    """Extract all existing book slugs from notes.md."""
    with open(notes_md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find all href="/notes/slug" patterns
    slugs = set(re.findall(r'href="/notes/([^"]+)"', content))
    # URL decode the slugs for proper matching
    return {urllib.parse.unquote(s) for s in slugs}


def parse_and_format_html(html, existing_slugs):
    """Parse Goodreads HTML and format for notes.md, skipping existing books."""
    if not html.strip():
        return '', [], []

    # Fix JavaScript-style escaped closing tags (e.g. <\/a> → </a>)
    html = html.replace('\\/', '/')

    pattern = re.compile(r'_(SX|SY)\d+_.jpg')
    soup = BeautifulSoup(html, 'html.parser')

    new_books = []
    skipped_books = []

    # Only book links: the full widget embed also has header, branding and noscript links
    for a_tag in soup.select('div.gr_grid_book_container > a'):
        title_original = a_tag.get('title', '')
        slug = get_slug_from_title(title_original)

        # Check if book already exists
        if slug in existing_slugs:
            skipped_books.append(title_original)
            # Remove this book's container from soup
            container = a_tag.find_parent('div', class_='gr_grid_book_container')
            if container:
                container.decompose()
            continue

        new_books.append(title_original)
        title_before_colon = get_short_title(title_original)

        a_tag['href'] = f"/notes/{slug}"
        a_tag['style'] = 'color: black; font-size: 10px;'

        img_tag = a_tag.img
        if img_tag:
            a_tag.clear()
            a_tag.append(img_tag)
            a_tag.append(' ')
            a_tag.append(title_before_colon)

    # Replace image size for all remaining images
    for img_tag in soup.find_all('img'):
        src = img_tag.get('src', '')
        img_tag['src'] = pattern.sub('_SX98_.jpg', src)

    # Generate formatted HTML
    formatted_html = ''
    for div in soup.find_all('div', class_='gr_grid_book_container'):
        formatted_html += '    ' + str(div) + '\n'

    return formatted_html, new_books, skipped_books


def add_books_to_notes(notes_md_path, formatted_html):
    """Insert new books at the beginning of the grid container."""
    with open(notes_md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    container_start = content.find('<div class="gr_grid_container">')
    if container_start == -1:
        print("ERROR: Could not find grid container in notes.md")
        return False

    container_start += len('<div class="gr_grid_container">\n')
    updated_content = content[:container_start] + formatted_html + content[container_start:]

    with open(notes_md_path, 'w', encoding='utf-8') as f:
        f.write(updated_content)

    return True


def extract_metadata_from_notes(notes_dir):
    """Extract year and rating from all _notes/ files."""
    metadata = {}

    for note_file in notes_dir.glob('*.md'):
        slug = note_file.stem

        with open(note_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Extract date from front matter
        date_match = re.search(r'^date:\s*(\d{4})-\d{2}-\d{2}', content, re.MULTILINE)
        year = date_match.group(1) if date_match else None

        # Extract rating from "Recommend: X/10" line
        rating_match = re.search(r'Recommend:\s*(\d+)/10', content)
        rating = int(rating_match.group(1)) if rating_match else None

        metadata[slug] = (year, rating)

    return metadata


def update_data_attributes(notes_md_path, metadata):
    """Update book divs with data-year and data-rating attributes."""
    with open(notes_md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Pattern to match book container divs (with or without existing data attributes)
    pattern = r'<div class="gr_grid_book_container"(?: data-year="\d+")?(?:\s*data-rating="\d+")?>'

    def replace_with_data(match):
        # Find the href in the following content to get the slug
        start = match.end()
        href_match = re.search(r'href="/notes/([^"]+)"', content[start:start+500])
        if not href_match:
            return match.group(0)

        slug = urllib.parse.unquote(href_match.group(1))
        year, rating = metadata.get(slug, (None, None))

        # Build data attributes
        data_attrs = []
        if year:
            data_attrs.append(f'data-year="{year}"')
        if rating:
            data_attrs.append(f'data-rating="{rating}"')

        if data_attrs:
            return f'<div class="gr_grid_book_container" {" ".join(data_attrs)}>'
        else:
            return '<div class="gr_grid_book_container">'

    # Process each div individually to get context
    result = []
    last_end = 0
    for match in re.finditer(pattern, content):
        result.append(content[last_end:match.start()])

        # Get the slug from href after this div
        search_area = content[match.end():match.end()+500]
        href_match = re.search(r'href="/notes/([^"]+)"', search_area)

        if href_match:
            slug = urllib.parse.unquote(href_match.group(1))
            year, rating = metadata.get(slug, (None, None))

            data_attrs = []
            if year:
                data_attrs.append(f'data-year="{year}"')
            if rating:
                data_attrs.append(f'data-rating="{rating}"')

            if data_attrs:
                result.append(f'<div class="gr_grid_book_container" {" ".join(data_attrs)}>')
            else:
                result.append('<div class="gr_grid_book_container">')
        else:
            result.append(match.group(0))

        last_end = match.end()

    result.append(content[last_end:])
    updated_content = ''.join(result)

    with open(notes_md_path, 'w', encoding='utf-8') as f:
        f.write(updated_content)

    return True


REQUIRED_CSS_RULES = """\
.gr_grid_container {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}

.gr_grid_book_container {
    width: 108px;
    overflow: hidden;
}

.gr_grid_book_container a {
    display: block;
    line-height: 1.2;
}

.gr_grid_book_container img {
    display: block;
    width: 100%;
    height: 145px;
    object-fit: cover;
}"""

def update_filter_buttons(notes_md_path):
    """Regenerate static filter buttons from current data-year values in notes.md."""
    with open(notes_md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    years = sorted(set(re.findall(r'data-year="(\d+)"', content)), key=int, reverse=True)
    recent_years = [y for y in years if int(y) > 2021]
    has_older = any(int(y) <= 2021 for y in years)

    lines = ['<div class="filter-container" id="yearFilter">']
    lines.append('  <button class="filter-btn active" data-filter="all">All</button>')
    lines.append('  <button class="filter-btn" data-filter="recommended">★ 9+</button>')
    for year in recent_years:
        lines.append(f'  <button class="filter-btn" data-filter="{year}">{year}</button>')
    if has_older:
        lines.append('  <button class="filter-btn" data-filter="older">≤ 2021</button>')
    lines.append('  <span class="book-count"></span>')
    lines.append('</div>')
    new_block = '\n'.join(lines)

    updated = re.sub(
        r'<div class="filter-container" id="yearFilter">.*?</div>',
        new_block,
        content,
        count=1,
        flags=re.DOTALL,
    )

    if updated == content:
        return False

    with open(notes_md_path, 'w', encoding='utf-8') as f:
        f.write(updated)
    return True


def ensure_css(notes_md_path):
    """Ensure CSS rules are present for flex layout, gaps, and aligned title baseline."""
    with open(notes_md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    if 'display: flex' in content and 'object-fit: cover' in content:
        return False  # already present

    # Insert before closing </style>
    updated = content.replace('</style>', REQUIRED_CSS_RULES + '\n</style>', 1)
    with open(notes_md_path, 'w', encoding='utf-8') as f:
        f.write(updated)
    return True


TODO_MARKER = 'TODO'

STUB_TEMPLATE = """\
---
layout: post
title: {title} - by {todo}
date: {today}
permalink: /notes/{slug}
author_profile: false
tags:
  - notes
---

## *{title}* - by {todo}

Read: {today}

Recommend: {todo}/10

{todo}: a few sentences about the book.
"""


def create_stub_notes(notes_md_path, notes_dir):
    """Create a stub note for every book linked in notes.md that has no _notes/ file.

    Books without exported highlights would otherwise link to a missing page and
    get no data-year/data-rating. The stub uses today's date; the author, rating
    and summary are left as TODO markers for manual editing.
    """
    with open(notes_md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    created = []
    for href, title in re.findall(r'href="/notes/([^"]+)"[^>]*title="([^"]*)"', content):
        slug = urllib.parse.unquote(href)
        note_path = notes_dir / f'{slug}.md'
        if note_path.exists():
            continue
        short_title = get_short_title(html_lib.unescape(title))
        note_path.write_text(
            STUB_TEMPLATE.format(title=short_title, slug=slug,
                                 today=date.today().isoformat(), todo=TODO_MARKER),
            encoding='utf-8',
        )
        created.append(note_path.name)

    return created


def find_todo_notes(notes_dir):
    """Find _notes/ files that still contain TODO markers from a stub."""
    return sorted(f.name for f in notes_dir.glob('*.md')
                  if TODO_MARKER in f.read_text(encoding='utf-8'))


def find_permalink_mismatches(notes_dir):
    """Find _notes/ files whose permalink is not /notes/<filename>, which breaks the grid link."""
    mismatches = []
    for note_file in notes_dir.glob('*.md'):
        content = note_file.read_text(encoding='utf-8')
        match = re.search(r'^permalink:\s*(.+)$', content, re.MULTILINE)
        if match and match.group(1).strip() != f'/notes/{note_file.stem}':
            mismatches.append((note_file.name, match.group(1).strip()))
    return mismatches


def find_missing_notes(notes_dir, existing_slugs):
    """Find _notes/ files that are not included in notes.md."""
    missing = []

    for note_file in notes_dir.glob('*.md'):
        slug = note_file.stem
        if slug not in existing_slugs:
            # Get the title from the file for better display
            with open(note_file, 'r', encoding='utf-8') as f:
                content = f.read()
            title_match = re.search(r'^title:\s*(.+)$', content, re.MULTILINE)
            title = title_match.group(1).strip() if title_match else slug
            missing.append((slug, title, note_file.name))

    return missing


def main():
    script_dir = Path(__file__).parent
    notes_md_path = script_dir / '_pages' / 'notes.md'
    notes_dir = script_dir / '_notes'

    print("=" * 60)
    print("NOTES.MD UPDATE SCRIPT")
    print("=" * 60)

    # Step 1: Get existing slugs
    existing_slugs = get_existing_slugs(notes_md_path)
    print(f"\nFound {len(existing_slugs)} existing books in notes.md")

    # Step 2: Parse and add new books (if HTML provided)
    if html.strip():
        print("\n--- Processing new books from HTML ---")
        formatted_html, new_books, skipped_books = parse_and_format_html(html, existing_slugs)

        if skipped_books:
            print(f"\nSkipped {len(skipped_books)} existing books:")
            for title in skipped_books:
                print(f"  - {title}")

        if new_books:
            print(f"\nAdding {len(new_books)} new books:")
            for title in new_books:
                print(f"  + {title}")

            if add_books_to_notes(notes_md_path, formatted_html):
                print("\nSuccessfully added new books to notes.md!")
        else:
            print("\nNo new books to add.")
    else:
        print("\nNo HTML provided - skipping book addition step.")

    # Step 3: Create stub notes for linked books that have no _notes/ file
    print("\n--- Creating stub notes for books without highlights ---")
    created_stubs = create_stub_notes(notes_md_path, notes_dir)
    if created_stubs:
        print(f"\nCreated {len(created_stubs)} stub notes (dated today):")
        for filename in created_stubs:
            print(f"  + _notes/{filename}")
    else:
        print("\nEvery linked book already has a note file.")

    # Step 4: Extract metadata from _notes/ files
    print("\n--- Updating data attributes ---")
    metadata = extract_metadata_from_notes(notes_dir)
    print(f"Found metadata for {len(metadata)} note files")

    # Count stats
    years = {}
    highly_recommended = 0
    for slug, (year, rating) in metadata.items():
        if year:
            years[year] = years.get(year, 0) + 1
        if rating and rating >= 9:
            highly_recommended += 1

    print("\nBooks by year:")
    for year in sorted(years.keys(), reverse=True):
        print(f"  {year}: {years[year]} books")
    print(f"\nHighly recommended (9+): {highly_recommended} books")

    # Step 4: Update data attributes
    if update_data_attributes(notes_md_path, metadata):
        print(f"\nSuccessfully updated data attributes in notes.md!")

    # Step 5: Find notes files not in notes.md
    print("\n--- Checking for missing notes ---")
    existing_slugs = get_existing_slugs(notes_md_path)
    missing_notes = find_missing_notes(notes_dir, existing_slugs)
    if missing_notes:
        print(f"\nFound {len(missing_notes)} note files NOT in notes.md:")
        for slug, title, filename in sorted(missing_notes, key=lambda x: x[1]):
            print(f"  ! {filename} ({title})")
    else:
        print("\nAll note files are included in notes.md!")

    mismatches = find_permalink_mismatches(notes_dir)
    if mismatches:
        print(f"\nFound {len(mismatches)} notes whose permalink does not match the filename"
              " (the grid link will be broken):")
        for filename, permalink in sorted(mismatches):
            print(f"  ! {filename}: permalink is {permalink}")

    # Step 6: Ensure display:block CSS is present for tight title wrapping
    print("\n--- Checking CSS ---")
    if ensure_css(notes_md_path):
        print("Added missing display:block CSS rules to notes.md.")
    else:
        print("CSS rules already present.")

    # Step 7: Update static filter buttons to match current years
    print("\n--- Updating filter buttons ---")
    if update_filter_buttons(notes_md_path):
        print("Updated filter buttons in notes.md.")
    else:
        print("Filter buttons already up to date.")

    print("\n" + "=" * 60)
    print("DONE!")
    print("=" * 60)

    todo_notes = find_todo_notes(notes_dir)
    if todo_notes:
        print(f"\nACTION NEEDED: {len(todo_notes)} notes still have {TODO_MARKER} markers.")
        print("Fill in the author, the Recommend: X/10 rating and a short summary,")
        print("fix the date if you did not finish the book today, then re-run this script")
        print("so the rating shows up in the grid:")
        for filename in todo_notes:
            print(f"  * _notes/{filename}")


if __name__ == '__main__':
    main()
