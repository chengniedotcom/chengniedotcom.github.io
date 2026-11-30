---
name: add-book-note
description: Add a book to the chengnie.com notes grid when it isn't in the Goodreads widget, typically a Chinese book found on Douban. Use when Cheng gives a book.douban.com link (or any book not in his Goodreads export) and/or a _notes/<title>.md file, and wants it tracked on Goodreads and shown on /notes with a cover.
---

# Add a book note (non-Goodreads / Douban)

Books in the Goodreads widget go through `notes_add_text_filters.py` as usual. This skill is for
books that aren't in the widget. They get a local cover in `files/pics/` instead of a
`gr-assets` cover. Existing examples in `_pages/notes.md` include 100个人生遗愿, 人生有我掌控 and 抑郁的力量.

## 1. Get the book's metadata

Pull the title, author, ISBN and cover URL from the Douban page:

```bash
curl -sL -A "Mozilla/5.0" "<douban url>" | grep -E 'og:title|og:image|book:author|book:isbn'
```

## 2. Check Goodreads (tracking)

Search `https://www.goodreads.com/search?q=<ISBN>`. Chinese books are often listed under an
English title (100个人生遗愿 → "100 Wishes for Life"), so a title search can miss them.

- **Found:** give Cheng the book URL so he can shelve it as Read with the date and rating.
  Convert the rating from the note: 10/10 → 5 stars, 8/10 → 4 stars.
- **Not found:** he can add it at goodreads.com/book/new with the title, author, ISBN,
  publisher and Chinese language, plus the Douban cover.

Either way, the site uses the local cover, so nothing waits on Goodreads. If the book later
appears in the widget, the script skips it because the slug already exists.

Claude in Chrome has been flaky on Goodreads, with tab groups switching and clicks refused.
If clicks fail twice, hand the shelving step to Cheng instead of retrying.

## 3. Note file: `_notes/<title>.md`

The slug is the full Chinese title, which is also the filename and permalink. If Cheng already
wrote the file, check it for:

- Paste damage, such as a revised paragraph spliced into the original. Keep the clean version
  and tell him what changed.
- A `date:` year that doesn't match `Read:`. The grid's year filter comes from the
  front-matter `date:`, not from `Read:`. Ask about a mismatch instead of guessing.
- `$` characters, which must be removed because they trigger LaTeX.

If there's no file, follow the format of an existing note: front matter (layout post,
`title: <title> - by <author>`, date, `permalink: /notes/<slug>`, author_profile false,
tags notes), then `## *<title>* - by <author>`, `Read:`, `Recommend: N/10`, a summary,
`## Notes`, and the highlights as a numbered list.

## 4. Cover

Douban blocks hotlinking, so send a referer:

```bash
curl -sL -A "Mozilla/5.0" -e "https://book.douban.com/" \
  -o "files/pics/cover_<title>.jpg" "<og:image url>"
file "files/pics/cover_<title>.jpg"   # confirm it's a real JPEG, not 0 bytes or HTML
```

## 5. Grid entry

Insert this at the top of `<div class="gr_grid_container">` in `_pages/notes.md`, after
checking that `/notes/<slug>` isn't already there:

```html
    <div class="gr_grid_book_container"><a href="/notes/<slug>" rel="nofollow" style="color: black; font-size: 10px;" title="<title>"><img alt="<title>" border="0" src="/files/pics/cover_<title>.jpg" width="98" height="147"/> <title></a></div>
```

Then run `uv run python notes_add_text_filters.py`. It fills in `data-year` and
`data-rating` from the note and updates the filter buttons. Confirm with
`grep -n "<slug>" _pages/notes.md` that the line now has both attributes.

## 6. Wrap up

Add a line to `CHANGELOG.md`. Commit only when Cheng asks.
