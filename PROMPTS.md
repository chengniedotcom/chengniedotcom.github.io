2026_11_30
----------

> Can you update my research at all places including CV in overleaf based on
  https://aisel.aisnet.org/jais/vol27/iss6/2/

> https://book.douban.com/subject/38416948/ has the book but not in goodreads. How can I 1) make sure goodreads has this book and track; 2) create notes like other books that are in goodreads?
2026_11_04
----------
> Are there errors that you can correct before update and push the changes to main? Ask me before you make changes and push. 
> ❯ Some of the book notes like improve sight reading, there are no highlights exported to a markdown file. For these, I had to duplicate a file like
  and deep-learning-for-finance.md by just adding the information there. Can you streamline the process for me. For example, I think we can find
  such books when running note_add_text_filters.py and fill in most of the information with correct file name and remind me in the output I need to
  manuualy change something. Also, fix the issue for the sight reading book by creating a markdown file following the template md file.
> I've updated the sight reading book detail. Push changes to github after update.

2026_10_13
----------
> I have my notes of my marathon racing in Notion: 2026_10_11_ChicagoMarathon. I want you to mimic my voice to write an English blog post and a Chinese blog post at the correct spot. I had my old notes in 2025_10_12_ChicagoMarathon in Notion as well and the corresponding blog posts for the 2025 marathon in 2025-10-18-chicago2025.md and 2025-10-18-cn-chicago2025.md. You can use some of the photos in Notion, more importantly, emphisize what I have learned from that Marathon and what I can improve for the next. 

2026_08_30
----------

> python3 marathon.py -> ModuleNotFoundError: No module named 'getorg'

> correct the typo

> uv python notes_add_text_filters.py -> error: unrecognized subcommand

> the map did not update in this section for Sydney "Abbott World Marathon Majors"

> incldue cape town and Shanghai in the majors list as well

> Update and push the changes to main. 

2026_08_19
----------

> Update and push the changes to main. 

2026_07_06
----------

> 人生有我掌控 is not in goodreads. Can you update this book into the notes page and make sure: 1) the cover image is included: I've already download it to cover_人生有我掌控.png 2) You can use the template from another book 抑郁的力量 to do it; 3) make sure the filter and count include this manually added book as well. 4) insert in the order following the top of the file at @CHANGELOG.md. 

2026_06_06
----------

> can you make sure that when I run marathon.py, the USA States Progress is also updated in the marathon.html?
> The USA progress map look ugly, can you give me a few options that look more realistic like a map of various states? I want to select the best
> Update and push the changes to main. 


2026_05_07
----------
> Update txt2md.py so that add the /notes/ link to the top of @~/Dropbox/public/chengniedotcom.github.io/CHANGELOG.md

> --- Checking for missing notes --- considered the version of notes.md before the update, but @/Users/chengnie/Library/CloudStorage/Dropbox/public/chengniedotcom.github.io/notes_add_text_filters.py updated the notes.md file as well. Can you update the python file so that checking missing notes is for the updated version of notes.md?

> @/Users/chengnie/Library/CloudStorage/Dropbox/public/chengniedotcom.github.io/notes_add_text_filters.py when retriving the titile tag like "女皇武则天 (易中天中华史 15) (Chinese Edition)", we should keep only the text before - and ( as the title, or else, the notes/ link would be too long. 

> For these three books. Can you follow the notes.md to add the information for them?

  ! dear-friend.md (Dear Friend - by Yiyun Li)
  ! fear-and-trembling.md (Fear and Trembling - by Søren Kierkegaard and Alastair Hannay)
  ! the-country-of-the-blind.md (The Country Of The Blind - by Andrew Leland)

> Deep Learning for Finance in the notes page shows the title in two lines. Can you reduce the gap between the two lines so that the text (title) of each book are compact. 

  > Update this  line-height: to 0.2 since I don't see the difference. 

> I use @/Users/chengnie/Library/CloudStorage/Dropbox/public/chengniedotcom.github.io/notes_add_text_filters.py to update the notes.md. However, I want update: 1) Some of the book titles are quite long. When it is long, I want to keep only the part of the title that is before any special characters like comma, hyphen, parenthesis and so on. so the notes/ link and the title displayed in notes.md should be the short version. 

>  are there some good visualization to show the 7 abott world marjor marathons and the time when running these          
  marathons? I have running time recorded in a tsv file. 

> Update @marathon.py 1) London runing time was updated; 2) include the update of world majors to marathon.html; 3) add a visualization of the full table to marathon.html

> commit the changes for all files and push to repository

> Study the first row of books in https://chengnie.com/notes/. Deep Learning for Finance has a big gap between the first line of Deep Learning for and the second row for Finance. Can you make these two lines close to each other for all books that need to wrap the text for long titles

>  is it possible to keep the title text to be on the same horizontal line for the same row of books? I know the cover  
  might have different height when we restrict them to be the same width. Please keep css and the python file updated   
  as well.

> how come there are some empty spaces in the notes page. And I want maybe a small gap between books so that not all    
  books are connected to each other 

> what happened to the filters for different years and ratings in previous versions in the notes page.  

2026_04_01
----------

> Update the website to remove the page views in all pages
> Update notes_add_text_filters.py and the site so that 1) after running notes_add_text_filters.py, it will add the books to new year like 2026; 2) it should have different years in a dropdown menu

> In Chinese blog like: @http://localhost:4000/cn/review2025/, When I click on Cn of the breadcrumb at the top "Home / Cn / 我的 2025 年度回顾", it has error. Can you fix it so that clicking on Cn (change it to CN) would lead to 中文博客@http://localhost:4000/cn/blog/。
> https://chengnie.com/notes/ does not show the book cover of "身后无一物“ but the local site http://localhost:4000/notes shows the book cover picture correcly. Fix it. 
> Filters of the mobile end for the notes page does not show the different years. Update and push the changes to main. 