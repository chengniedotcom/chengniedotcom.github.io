---
permalink: /
title: "About Me"
excerpt: "Cheng Nie — Associate Professor of Information Systems at Iowa State University. Research on digital platforms, sharing economy and blockchain; blog on reading and marathons."
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

---

I am an Associate Professor in the department of Information Systems and Business Analytics at the Ivy College of Business, Iowa State University. I earned my PhD in Management Science (with concentration in Information Systems) at the University of Texas at Dallas. My research interests include Digital Platforms, Sharing Economy, Online Reputation, and Blockchain.

In my spare time, I enjoy reading books and running marathons. My fastest time in a full marathon is [2:36:29](https://results.chicagomarathon.com/2026/?content=detail&fpid=search&pid=search&idp=2EFG96382D4DCA&lang=EN_CAP&event=MAR&event_main_group=runner&search%5Bname%5D=nie&search%5Bfirstname%5D=cheng&search_event=MAR) in the [2026 Chicago Marathon](/chicago2026/). [See a map of all the places I've run a Marathon!](/marathon).

# Recent Posts

---

{% assign recent_posts = site.posts | where: "lang", "en" %}
{% for post in recent_posts limit: 5 -%}
- {{ post.date | date: "%Y-%m-%d" }} [{{ post.title }}]({{ post.url }})
{% endfor %}

[All posts](/blog/) · [中文博客](/cn/blog/)


<div style="background-color: #f0f0f0; padding: 0px; border-radius: 5px;" markdown="1">

## Employment

Associate Professor with tenure, Iowa State University, 2024 – Now  
Assistant Professor, Iowa State University, 2018 – 2024  

## Education

Ph.D., The University of Texas at Dallas, USA, 2018  
M.S., The Pennsylvania State University, USA, 2012  
M.E., Chinese Academy of Sciences, China, 2010  
B.S., Huazhong University of Science and Technology, China, 2007  

</div>

# Research 

---

{% include research-include.html %}

<div style="background-color: #f0f0f0; padding: 0px; border-radius: 5px;" markdown="1">

# Teaching

---

{% include teaching-include.html %}

</div>