#!/usr/bin/python
# -*- coding: utf-8 -*-

import re
import sys
import json
import logging
import unittest
import xml.etree.ElementTree

import appier

import joamag_neo


class BaseTest(unittest.TestCase):
    def setUp(self):
        self.app = joamag_neo.JoamagNeoApp()
        self.app.start()
        self.index = self.app.template(
            "index.html.tpl", mode="simplified narrow center"
        )

        # keeps only the first post of the blog, so that the tests hold
        # no matter how many posts come after it
        controller = self.app.get_controller("BaseController")
        self.posts = sys.modules[controller.__module__].POSTS
        self.all_posts = list(self.posts)
        self.posts[:] = self.posts[-1:]

    def tearDown(self):
        self.posts[:] = self.all_posts
        self.app.unload()

    def test_index(self):
        self.assertNotEqual(self.index.find("João Magalhães"), -1)
        self.assertEqual(self.index.find('<section class="links">'), -1)
        self.assertEqual(self.index.find("<dt>Company</dt>"), -1)

    def test_index_punch_line(self):
        self.assertNotEqual(
            self.index.find(
                "Old-school software engineer building the new-school way: "
                "small teams and AI as leverage.<br/>"
            ),
            -1,
        )
        self.assertNotEqual(
            self.index.find(
                "Software engineer since the 2000s. "
                "Building mostly in Rust, TypeScript and C.<br/>"
            ),
            -1,
        )
        self.assertNotEqual(
            re.search(
                "I build software end to end: idea, design, code, ship - "
                "old school, but with new tools\\.\\s*</p>\\s*<p>\\s*Partner at",
                self.index,
            ),
            None,
        )
        self.assertEqual(self.index.find("technology enthusiast"), -1)
        self.assertEqual(self.index.find("sharp tools"), -1)
        self.assertEqual(self.index.find("betting on the maker"), -1)

    def test_index_secure(self):
        self.assertEqual(self.index.find('href="http://'), -1)
        self.assertEqual(self.index.find('href="//'), -1)
        self.assertEqual(self.index.find('src="//'), -1)

        unsafe = re.findall('target="_blank"(?![^>]*rel="noopener")', self.index)
        self.assertEqual(len(unsafe), 0)

    def test_index_avatar(self):
        self.assertNotEqual(self.index.find('alt="João Magalhães"'), -1)
        self.assertNotEqual(self.index.find('width="256"'), -1)
        self.assertNotEqual(self.index.find('height="256"'), -1)
        self.assertEqual(self.index.find('alt="avatar"'), -1)

    def test_index_mailto(self):
        self.assertNotEqual(
            self.index.find("mailto:joao@joao.me?subject=Hey%20Jo%C3%A3o"), -1
        )
        self.assertEqual(self.index.find("?subject=Hey João"), -1)

    def test_index_name(self):
        self.assertNotEqual(self.index.find("<h1>João Magalhães</h1>"), -1)
        self.assertNotEqual(self.index.find("<title>João Magalhães</title>"), -1)

        appier.conf_s("NAME", "Joao Magalhaes")
        try:
            result = self.app.template(
                "index.html.tpl", mode="simplified narrow center"
            )
        finally:
            appier.conf_r("NAME")

        self.assertNotEqual(result.find("<h1>Joao Magalhaes</h1>"), -1)
        self.assertNotEqual(result.find("<title>Joao Magalhaes</title>"), -1)
        self.assertNotEqual(result.find('name="author" content="Joao Magalhaes"'), -1)

    def test_index_handle(self):
        self.assertNotEqual(self.index.find("<h3>@joamag</h3>"), -1)

        appier.conf_s("HANDLE", "joaomagalhaes")
        try:
            result = self.app.template(
                "index.html.tpl", mode="simplified narrow center"
            )
        finally:
            appier.conf_r("HANDLE")

        self.assertNotEqual(result.find("<h3>@joaomagalhaes</h3>"), -1)
        self.assertEqual(result.find("<h3>@joamag</h3>"), -1)

    def test_index_menu(self):
        self.assertNotEqual(self.index.find('href="/experience">Experience</a>'), -1)

        appier.conf_s("FEATURES", ["about", "blog", "projects", "resume"])
        try:
            result = self.app.template(
                "index.html.tpl", mode="simplified narrow center"
            )
        finally:
            appier.conf_r("FEATURES")

        self.assertEqual(result.find('href="/experience"'), -1)
        self.assertNotEqual(result.find('href="/projects">Projects</a>'), -1)

    def test_index_resume(self):
        self.assertNotEqual(
            self.index.find('rel="noopener" href="https://resume.joao.me/compact"'), -1
        )

        appier.conf_s("RESUME", "resume.joao.me")
        try:
            result = self.app.template(
                "index.html.tpl", mode="simplified narrow center"
            )
        finally:
            appier.conf_r("RESUME")

        self.assertNotEqual(
            result.find('rel="noopener" href="https://resume.joao.me">'), -1
        )
        self.assertEqual(result.find("resume.joao.me/compact"), -1)

    def test_index_socials(self):
        self.assertNotEqual(self.index.find('href="https://github.com/joamag"'), -1)
        self.assertNotEqual(
            self.index.find('href="https://linkedin.com/in/joamag"'), -1
        )
        self.assertNotEqual(self.index.find('href="https://x.com/joamag"'), -1)
        self.assertEqual(self.index.find('href="https://gitlab.com/joamag"'), -1)
        self.assertEqual(self.index.find('href="https://joamag.bsky.social"'), -1)
        self.assertEqual(self.index.find('href="https://twitter.com/joamag"'), -1)

        appier.conf_s("TWITTER", "joaomagalhaes")
        try:
            result = self.app.template(
                "index.html.tpl", mode="simplified narrow center"
            )
        finally:
            appier.conf_r("TWITTER")

        self.assertNotEqual(result.find('href="https://x.com/joaomagalhaes"'), -1)
        self.assertNotEqual(
            result.find('name="twitter:site" content="@joaomagalhaes"'), -1
        )
        self.assertEqual(result.find('href="https://x.com/joamag"'), -1)

    def test_index_footer(self):
        self.assertNotEqual(self.index.find("&copy; 2008-2026 João Magalhães"), -1)
        self.assertNotEqual(self.index.find('aria-label="GitHub"'), -1)
        self.assertNotEqual(self.index.find('aria-label="LinkedIn"'), -1)
        self.assertNotEqual(self.index.find('aria-label="X (Twitter)"'), -1)
        self.assertEqual(self.index.find('aria-label="GitLab"'), -1)
        self.assertEqual(self.index.find("2008-2024"), -1)

    def test_index_footer_escape(self):
        appier.conf_s("GITHUB", 'joamag" onmouseover="alert(1)')
        try:
            result = self.app.template(
                "index.html.tpl", mode="simplified narrow center"
            )
        finally:
            appier.conf_r("GITHUB")

        self.assertNotEqual(
            result.find(
                'href="https://github.com/joamag&#34; onmouseover=&#34;alert(1)"'
            ),
            -1,
        )
        self.assertEqual(result.find('onmouseover="alert(1)"'), -1)

    def test_index_description(self):
        self.assertNotEqual(
            self.index.find(
                'name="description" content="Old-school software engineer '
                "building the new-school way: small teams and AI as "
                "leverage. Partner at Hive Solutions and "
                "Frontdoor, previously Co-founder and Chief Technology Officer"
            ),
            -1,
        )
        self.assertEqual(self.index.find("Kraken"), -1)
        self.assertEqual(self.index.find("Amplemarket"), -1)

    def test_index_experience(self):
        self.assertNotEqual(self.index.find('href="https://www.hive.pt"'), -1)
        self.assertNotEqual(self.index.find('href="https://frontdoorhq.com"'), -1)
        self.assertEqual(self.index.find('href="https://www.kraken.com"'), -1)
        self.assertEqual(
            self.index.find("Previously Senior Engineering Manager at"), -1
        )
        self.assertEqual(self.index.find("Chief Executive Officer"), -1)

    def test_index_schema(self):
        match = re.search(
            '<script type="application/ld\\+json">(.*?)</script>', self.index, re.DOTALL
        )
        self.assertNotEqual(match, None)

        schema = json.loads(match.group(1))
        self.assertEqual(schema["@type"], "Person")
        self.assertEqual(schema["name"], "João Magalhães")
        self.assertEqual(schema["jobTitle"], "Partner")
        self.assertEqual(schema["worksFor"]["name"], "Hive Solutions")
        self.assertEqual(schema["address"]["addressCountry"], "PT")
        self.assertEqual(len(schema["sameAs"]), 6)
        self.assertNotEqual(schema["sameAs"].count("https://x.com/joamag"), 0)
        self.assertNotEqual(schema["knowsAbout"].count("Python"), 0)
        self.assertNotEqual(schema["knowsAbout"].count("Rust"), 0)

    def test_index_analytics(self):
        self.assertEqual(self.index.find("google-analytics.com/ga.js"), -1)
        self.assertEqual(self.index.find("_gaq"), -1)
        self.assertEqual(self.index.find("googletagmanager.com"), -1)

        appier.conf_s("ANALYTICS_ID", "G-XXXXXXXXXX")
        try:
            result = self.app.template(
                "index.html.tpl", mode="simplified narrow center"
            )
        finally:
            appier.conf_r("ANALYTICS_ID")

        self.assertNotEqual(
            result.find("https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"), -1
        )
        self.assertNotEqual(result.find('gtag("config", "G-XXXXXXXXXX")'), -1)

    def test_index_preconnect(self):
        self.assertNotEqual(
            self.index.find(
                '<link rel="preconnect" href="https://libs.bemisc.com" crossorigin />'
            ),
            -1,
        )
        self.assertNotEqual(
            self.index.find(
                '<link rel="preconnect" href="https://ajax.googleapis.com" />'
            ),
            -1,
        )

    def test_index_og(self):
        self.assertNotEqual(
            self.index.find('property="og:image:width" content="256"'), -1
        )
        self.assertNotEqual(
            self.index.find('property="og:image:height" content="256"'), -1
        )
        self.assertNotEqual(self.index.find('property="og:locale" content="en_US"'), -1)
        self.assertEqual(self.index.find('rel="canonical"'), -1)

    def test_index_twitter(self):
        self.assertNotEqual(
            self.index.find('name="twitter:creator" content="@joamag"'), -1
        )
        self.assertNotEqual(self.index.find('name="twitter:image:alt"'), -1)

    def test_index_feeds(self):
        self.assertNotEqual(
            self.index.find(
                '<link rel="alternate" type="application/atom+xml" '
                'title="João Magalhães - Blog (Atom)" href="/blog/feed.atom" />'
            ),
            -1,
        )
        self.assertNotEqual(
            self.index.find(
                '<link rel="alternate" type="application/rss+xml" '
                'title="João Magalhães - Blog (RSS)" href="/blog/feed.rss" />'
            ),
            -1,
        )
        self.assertNotEqual(
            self.index.find('href="/blog/feed.rss" aria-label="RSS feed"'), -1
        )
        self.assertEqual(self.index.find("?topic="), -1)

        appier.conf_s("FEATURES", ["about", "experience", "projects", "resume"])
        try:
            result = self.app.template(
                "index.html.tpl", mode="simplified narrow center"
            )
        finally:
            appier.conf_r("FEATURES")

        self.assertEqual(result.find("/blog/feed."), -1)
        self.assertEqual(result.find('aria-label="RSS feed"'), -1)

    def test_index_favicon(self):
        self.assertNotEqual(self.index.find("/static/images/favicon.ico"), -1)

        result = self.app.get("/static/images/favicon.ico")

        self.assertEqual(result.code, 200)
        self.assertEqual(result.data[:4], b"\x00\x00\x01\x00")

        # the sizes come in the entries of 16 bytes that follow the header of
        # the icon, the one of 256 pixels being represented as zero, and go
        # from the one of a tab to the ones of the high resolution screens
        data = bytearray(result.data)
        sizes = [data[6 + index * 16] or 256 for index in range(data[4])]

        self.assertEqual(sizes, [16, 32, 48, 64, 128, 256])

    def test_experience(self):
        result = self.app.template(
            "experience.html.tpl", mode="simplified narrow center"
        )

        self.assertNotEqual(result.find("<h1>Experience</h1>"), -1)
        self.assertNotEqual(
            result.find("<title>João Magalhães - Experience</title>"), -1
        )
        self.assertNotEqual(result.find('class="simple active" href="/experience"'), -1)
        self.assertNotEqual(
            result.find('rel="noopener" href="https://resume.joao.me/compact"'), -1
        )
        self.assertEqual(result.count("<details>"), 11)
        self.assertEqual(result.count("<summary>"), 11)
        self.assertNotEqual(result.find("Senior Engineering Manager, Kraken"), -1)
        self.assertNotEqual(result.find("Jan 2024 - Nov 2026"), -1)
        self.assertNotEqual(result.find("Partner &amp; Advisor, Hive Solutions"), -1)
        self.assertNotEqual(result.find("X++, C++, C#, Microsoft SQL Server"), -1)
        self.assertEqual(result.find("<details open"), -1)
        self.assertEqual(re.search("<ul>\\s*</ul>", result), None)

    def test_experience_secure(self):
        result = self.app.template(
            "experience.html.tpl", mode="simplified narrow center"
        )

        self.assertEqual(result.find('href="http://'), -1)
        self.assertEqual(result.find('href="//'), -1)
        self.assertEqual(result.find('src="//'), -1)

        unsafe = re.findall('target="_blank"(?![^>]*rel="noopener")', result)
        self.assertEqual(len(unsafe), 0)

    def test_experience_period(self):
        result = self.app.template(
            "experience.html.tpl", mode="simplified narrow center"
        )

        self.assertNotEqual(result.find("<dt>2023 - Now</dt>"), -1)
        self.assertNotEqual(result.find("<dt>2024 - 2026</dt>"), -1)
        self.assertNotEqual(result.find("<dt>2008</dt>"), -1)
        self.assertEqual(result.find("<dt>2008 - 2008</dt>"), -1)

    def test_experience_route(self):
        result = self.app.get("/experience")

        self.assertEqual(result.code, 200)
        self.assertNotEqual(result.data.find("<h1>Experience</h1>".encode("utf-8")), -1)

    def test_blog(self):
        controller = self.app.get_controller("BaseController")
        result = self.app.template(
            "blog.html.tpl",
            mode="simplified narrow center",
            posts=controller._published(),
        )

        self.assertNotEqual(result.find('<section class="header">'), -1)
        self.assertNotEqual(result.find("<h1>Blog</h1>"), -1)
        self.assertNotEqual(result.find('<p class="condensed">'), -1)
        self.assertNotEqual(result.find("<title>João Magalhães - Blog</title>"), -1)
        self.assertNotEqual(result.find('<section class="blog">'), -1)
        self.assertNotEqual(
            result.find('rel="noopener" href="https://resume.joao.me/compact"'), -1
        )
        self.assertEqual(result.find("Amplemarket"), -1)
        self.assertNotEqual(
            result.find(
                'href="/blog/the-return-of-the-maker">The return of the maker</a>'
            ),
            -1,
        )
        self.assertNotEqual(
            result.find("<time>21-12-2026</time> &middot; 4 min read"), -1
        )
        self.assertEqual(result.count('<p class="highlight">'), 1)
        self.assertNotEqual(
            re.search(
                "the odd experiment\\s+that got out of hand, from old-school "
                "engineering to building the\\s+new-school way with AI\\.\\s+</p>",
                result,
            ),
            None,
        )
        self.assertNotEqual(
            re.search(
                "to be worth writing down, usually after building it, shipping it "
                "and\\s+living with it for a while\\.\\s+</p>",
                result,
            ),
            None,
        )
        self.assertEqual(result.count('<p class="condensed">'), 3)
        self.assertNotEqual(
            re.search(
                '<p class="condensed">\\s+Follow along through the <a class="simple" '
                'href="/blog/feed.atom">Atom</a>\\s+or <a class="simple" '
                'href="/blog/feed.rss">RSS</a> feed\\.',
                result,
            ),
            None,
        )
        self.assertEqual(result.find("/blog/feed.atom?topic="), -1)
        self.assertEqual(result.find('href="/post"'), -1)
        self.assertEqual(result.find("Telegram"), -1)
        self.assertEqual(result.find("FLAN-T5"), -1)

    def test_blog_route(self):
        result = self.app.get("/blog")

        self.assertEqual(result.code, 200)
        self.assertNotEqual(result.data.find("<h1>Blog</h1>".encode("utf-8")), -1)
        self.assertEqual(result.data.count('<p class="highlight">'.encode("utf-8")), 1)

    def test_blog_draft(self):
        controller = self.app.get_controller("BaseController")
        post = controller._post("the-return-of-the-maker")
        post["published"] = False
        try:
            result = self.app.get("/blog")
        finally:
            post["published"] = True

        self.assertEqual(result.code, 200)
        self.assertEqual(
            result.data.find("The return of the maker".encode("utf-8")), -1
        )
        self.assertEqual(result.data.count('<p class="highlight">'.encode("utf-8")), 0)

    def test_blog_multiple(self):
        controller = self.app.get_controller("BaseController")
        posts = sys.modules[controller.__module__].POSTS
        posts.insert(
            0,
            dict(
                slug="the-next-one",
                title="The next one",
                date="28-12-2026",
                published=True,
            ),
        )
        posts.insert(
            0, dict(slug="a-draft", title="A draft", date="30-12-2026", published=False)
        )
        try:
            result = self.app.template(
                "blog.html.tpl",
                mode="simplified narrow center",
                posts=controller._published(),
            )
        finally:
            del posts[:2]

        self.assertEqual(result.count('<p class="highlight">'), 2)
        self.assertNotEqual(
            result.find('href="/blog/the-next-one">The next one</a>'), -1
        )
        self.assertEqual(
            result.find("The next one") < result.find("The return of the maker"), True
        )
        self.assertEqual(result.find("A draft"), -1)
        self.assertEqual(result.find("/blog/a-draft"), -1)

        # a post with no summary leaves it out, instead of an empty one
        self.assertEqual(result.count('<span class="summary">'), 1)

        # a post with no reading time only shows its date
        self.assertNotEqual(
            re.search("<time>28-12-2026</time>\\s*</span>\\s*</p>", result), None
        )
        self.assertEqual(result.count("min read"), 1)

    def test_blog_summary(self):
        controller = self.app.get_controller("BaseController")
        post = dict(controller._post("the-return-of-the-maker"))
        post["summary"] = "Tools & <b>makers</b>"
        result = self.app.template(
            "blog.html.tpl", mode="simplified narrow center", posts=[post]
        )

        # the summary is the last thing of the post, after its date and its
        # topics, and is always escaped, as it is written as plain text
        self.assertNotEqual(
            re.search(
                '4 min read\\s*<span class="topics">(\\s*<a [^>]*>[^<]*</a>)+\\s*</span>'
                "\\s*</span>\\s*"
                '<span class="summary">Tools &amp; &lt;b&gt;makers&lt;/b&gt;</span>'
                "\\s*</p>",
                result,
            ),
            None,
        )

    def test_blog_topics(self):
        controller = self.app.get_controller("BaseController")
        result = self.app.template(
            "blog.html.tpl",
            mode="simplified narrow center",
            posts=controller._published(),
            topics=controller._topics(),
        )

        self.assertNotEqual(result.find('<nav class="topics">'), -1)
        self.assertEqual(result.count('<span class="topics">'), 1)
        self.assertEqual(
            result.count('href="/blog?topic=ai-processes">#ai-processes</a>'), 2
        )
        self.assertEqual(
            result.count(
                'href="/blog?topic=software-development-lifecycle">'
                "#software-development-lifecycle</a>"
            ),
            2,
        )
        self.assertEqual(result.count('href="/blog?topic=opinion">#opinion</a>'), 2)
        self.assertEqual(result.find('class="topic active"'), -1)
        self.assertNotEqual(result.find("Occasional writing about software"), -1)
        self.assertEqual(result.find("Show all posts"), -1)

    def test_blog_topic(self):
        controller = self.app.get_controller("BaseController")
        result = self.app.template(
            "blog.html.tpl",
            mode="simplified narrow center",
            posts=controller._published(topic="opinion"),
            topics=controller._topics(),
            topic="opinion",
        )

        self.assertNotEqual(
            re.search("Showing the only post\\s+tagged <b>#opinion</b>\\.", result),
            None,
        )
        self.assertNotEqual(
            result.find('<a class="simple" href="/blog">Show all posts</a>'), -1
        )
        self.assertEqual(
            result.count(
                'class="topic active" href="/blog?topic=opinion">#opinion</a>'
            ),
            2,
        )
        self.assertEqual(result.count('class="topic active"'), 2)
        self.assertEqual(result.count('<p class="highlight">'), 1)
        self.assertEqual(result.find("Occasional writing about software"), -1)

        # the posts of the topic can be followed through its own feeds,
        # that are also announced to the browsers and the feed readers
        self.assertNotEqual(
            re.search(
                "Show all posts</a>, or follow #opinion\\s+through its "
                '<a class="simple" href="/blog/feed.atom\\?topic=opinion">Atom</a>'
                '\\s+or <a class="simple" href="/blog/feed.rss\\?topic=opinion">'
                "RSS</a> feed\\.",
                result,
            ),
            None,
        )
        self.assertNotEqual(
            result.find(
                'title="João Magalhães - Blog - #opinion (Atom)" '
                'href="/blog/feed.atom?topic=opinion"'
            ),
            -1,
        )
        self.assertNotEqual(
            result.find(
                'title="João Magalhães - Blog - #opinion (RSS)" '
                'href="/blog/feed.rss?topic=opinion"'
            ),
            -1,
        )
        self.assertNotEqual(
            result.find('title="João Magalhães - Blog (Atom)" href="/blog/feed.atom"'),
            -1,
        )
        self.assertEqual(result.find("Follow along through"), -1)

    def test_blog_topic_route(self):
        result = self.app.get("/blog?topic=ai-processes")

        self.assertEqual(result.code, 200)
        self.assertNotEqual(
            result.data.find("tagged <b>#ai-processes</b>.".encode("utf-8")), -1
        )
        self.assertEqual(result.data.count('<p class="highlight">'.encode("utf-8")), 1)
        self.assertEqual(result.data.count('class="topic active"'.encode("utf-8")), 2)

        result = self.app.get("/blog?topic=")

        self.assertEqual(result.code, 200)
        self.assertNotEqual(
            result.data.find("Occasional writing about software".encode("utf-8")), -1
        )
        self.assertEqual(result.data.find('class="topic active"'.encode("utf-8")), -1)

    def test_blog_topic_multiple(self):
        controller = self.app.get_controller("BaseController")
        posts = sys.modules[controller.__module__].POSTS
        posts.insert(
            0,
            dict(
                slug="the-next-one",
                title="The next one",
                date="28-12-2026",
                topics=["opinion", "rust"],
                published=True,
            ),
        )
        posts.insert(
            0,
            dict(slug="untagged", title="Untagged", date="29-12-2026", published=True),
        )
        posts.insert(
            0,
            dict(
                slug="a-draft",
                title="A draft",
                date="30-12-2026",
                topics=["opinion", "secret"],
                published=False,
            ),
        )
        try:
            topics = controller._topics()
            result = self.app.template(
                "blog.html.tpl",
                mode="simplified narrow center",
                posts=controller._published(topic="opinion"),
                topics=topics,
                topic="opinion",
            )
            listing = self.app.template(
                "blog.html.tpl",
                mode="simplified narrow center",
                posts=controller._published(),
                topics=topics,
            )
        finally:
            del posts[:3]

        self.assertEqual(
            topics,
            ["opinion", "ai", "ai-processes", "rust", "software-development-lifecycle"],
        )
        self.assertNotEqual(
            re.search("Showing the 2 posts\\s+tagged <b>#opinion</b>\\.", result), None
        )
        self.assertEqual(result.count('<p class="highlight">'), 2)
        self.assertEqual(
            result.find("The next one") < result.find("The return of the maker"), True
        )
        self.assertEqual(result.find("Untagged"), -1)
        self.assertEqual(result.find("A draft"), -1)
        self.assertEqual(result.find("#secret"), -1)
        self.assertNotEqual(result.find('href="/blog?topic=rust">#rust</a>'), -1)
        self.assertEqual(listing.count('<p class="highlight">'), 3)
        self.assertEqual(listing.count('<span class="topics">'), 2)
        self.assertNotEqual(listing.find("Untagged"), -1)
        self.assertEqual(listing.find("#secret"), -1)

    def test_blog_topic_unknown(self):
        result = self.app.get("/blog?topic=unknown")
        self.assertEqual(result.code, 404)

        result = self.app.get("/blog?topic=Opinion")
        self.assertEqual(result.code, 404)

        result = self.app.get("/blog?topic=%23opinion")
        self.assertEqual(result.code, 404)

        result = self.app.get("/blog?topic=%3Cscript%3Ealert(1)%3C%2Fscript%3E")
        self.assertEqual(result.code, 404)
        self.assertEqual(result.data.find("<script>alert(1)".encode("utf-8")), -1)

    def test_blog_topic_draft(self):
        controller = self.app.get_controller("BaseController")
        post = controller._post("the-return-of-the-maker")
        post["published"] = False
        try:
            topics = controller._topics()
            result = self.app.get("/blog")
            topic = self.app.get("/blog?topic=opinion")
        finally:
            post["published"] = True

        self.assertEqual(topics, [])
        self.assertEqual(result.code, 200)
        self.assertEqual(result.data.find('<nav class="topics">'.encode("utf-8")), -1)
        self.assertEqual(topic.code, 404)
        self.assertEqual(topic.data.find("The return of the maker".encode("utf-8")), -1)

    def test_blog_atom(self):
        controller = self.app.get_controller("BaseController")
        post = controller._post("the-return-of-the-maker")
        result = self.app.template("atom.xml.tpl", posts=[controller._entry(post)])
        feed = xml.etree.ElementTree.fromstring(result)

        self.assertEqual(
            result.startswith('<?xml version="1.0" encoding="utf-8"?>'), True
        )
        self.assertEqual(feed.tag, "{http://www.w3.org/2005/Atom}feed")
        self.assertNotEqual(result.find("<title>João Magalhães - Blog</title>"), -1)
        self.assertNotEqual(
            result.find(
                '<link rel="self" type="application/atom+xml" '
                'href="http://localhost:8080/blog/feed.atom" />'
            ),
            -1,
        )
        self.assertNotEqual(
            result.find("<id>http://localhost:8080/blog/the-return-of-the-maker</id>"),
            -1,
        )
        self.assertEqual(
            result.count("<updated>2026-12-21T00:00:00+00:00</updated>"), 2
        )
        self.assertNotEqual(
            result.find("<published>2026-12-21T00:00:00+00:00</published>"), -1
        )
        self.assertEqual(result.count("<entry>"), 1)
        self.assertEqual(result.count("<category "), 4)
        self.assertNotEqual(result.find('<category term="ai" />'), -1)
        self.assertNotEqual(result.find("<summary>AI is merging the product"), -1)
        self.assertNotEqual(
            result.find(
                '<media:thumbnail url="http://localhost:8080/static/images/cards/'
                'the-return-of-the-maker.png" width="1200" height="630" />'
            ),
            -1,
        )

        # the post is carried in full, escaped as HTML and without the
        # layout of the page, while the shared post is left unchanged
        content = feed.find(
            "{http://www.w3.org/2005/Atom}entry/{http://www.w3.org/2005/Atom}content"
        )
        self.assertEqual(content.get("type"), "html")
        self.assertEqual(content.text.startswith("<p>"), True)
        self.assertEqual(content.text.endswith("</p>"), True)
        self.assertEqual(content.text.count("<h2 "), 6)
        self.assertNotEqual(content.text.find(">Back to the origins</h2>"), -1)
        self.assertNotEqual(result.find("&gt;Back to the origins&lt;/h2&gt;"), -1)
        self.assertEqual(content.text.find("<h1>"), -1)
        self.assertEqual(content.text.find('class="menu"'), -1)
        self.assertEqual(content.text.find("<meta "), -1)
        self.assertEqual("content" in post, False)
        self.assertEqual("updated" in post, False)

    def test_blog_atom_images(self):
        self.posts[:] = self.all_posts
        controller = self.app.get_controller("BaseController")
        entry = controller._entry(controller._post("ai-made-my-ram-expensive"))

        # the images are given their full address, the version for phones
        # included, with none left relative to the website
        address = (
            "http://localhost:8080/static/images/posts/ai-made-my-ram-expensive/charts/"
        )
        self.assertNotEqual(
            entry["content"].find('srcset="%sprice-changes.phone.svg' % address), -1
        )
        self.assertNotEqual(
            entry["content"].find('src="%sprice-changes.svg' % address), -1
        )
        self.assertEqual(entry["content"].find('="/'), -1)

    def test_blog_atom_route(self):
        result = self.app.get("/blog/feed.atom")

        self.assertEqual(result.code, 200)
        self.assertEqual(result.headers.get("Content-Type"), "application/atom+xml")
        self.assertEqual(result.data.count("<entry>".encode("utf-8")), 1)
        self.assertEqual(
            xml.etree.ElementTree.fromstring(result.data).tag,
            "{http://www.w3.org/2005/Atom}feed",
        )

        result = self.app.get("/blog/feed.xml")
        self.assertEqual(result.code, 404)

    def test_blog_atom_topic(self):
        result = self.app.get("/blog/feed.atom?topic=ai")

        self.assertEqual(result.code, 200)
        self.assertNotEqual(
            result.data.find(
                "<title>João Magalhães - Blog - #ai</title>".encode("utf-8")
            ),
            -1,
        )
        self.assertNotEqual(
            result.data.find('/blog/feed.atom?topic=ai" />'.encode("utf-8")), -1
        )
        self.assertEqual(result.data.count("<entry>".encode("utf-8")), 1)

        result = self.app.get("/blog/feed.atom?topic=")
        self.assertEqual(result.code, 200)
        self.assertEqual(result.data.find("?topic=".encode("utf-8")), -1)
        self.assertNotEqual(
            result.data.find("<title>João Magalhães - Blog</title>".encode("utf-8")),
            -1,
        )

        result = self.app.get("/blog/feed.atom?topic=unknown")
        self.assertEqual(result.code, 404)

        result = self.app.get("/blog/feed.atom?topic=AI")
        self.assertEqual(result.code, 404)

        result = self.app.get(
            "/blog/feed.atom?topic=%3Cscript%3Ealert(1)%3C%2Fscript%3E"
        )
        self.assertEqual(result.code, 404)
        self.assertEqual(result.data.find("<script>alert(1)".encode("utf-8")), -1)

    def test_blog_atom_multiple(self):
        controller = self.app.get_controller("BaseController")
        posts = sys.modules[controller.__module__].POSTS

        # every post needs a template, so the extra ones take the one of
        # the existing post, each of them with its own title and date
        posts.insert(
            0,
            dict(
                slug="the-return-of-the-maker",
                title="The next one",
                date="28-12-2026",
                topics=["opinion"],
                published=True,
            ),
        )
        posts.insert(
            0,
            dict(
                slug="the-return-of-the-maker",
                title="A draft",
                date="30-12-2026",
                topics=["drafts"],
                published=False,
            ),
        )
        try:
            result = self.app.get("/blog/feed.atom")
            topic = self.app.get("/blog/feed.atom?topic=ai")
            draft = self.app.get("/blog/feed.atom?topic=drafts")
        finally:
            del posts[:2]

        data = result.data.decode("utf-8")
        self.assertEqual(result.code, 200)
        self.assertEqual(data.count("<entry>"), 2)
        self.assertEqual(
            data.find("The next one") < data.find("The return of the maker"), True
        )
        self.assertEqual(
            data.find("<updated>2026-12-28T00:00:00+00:00</updated>")
            < data.find("<entry>"),
            True,
        )
        self.assertEqual(data.find("A draft"), -1)
        self.assertEqual(data.find("2026-12-30"), -1)

        # a post with no summary or card simply leaves them out
        self.assertEqual(data.count("<summary>"), 1)
        self.assertEqual(data.count("<media:thumbnail "), 1)

        self.assertEqual(topic.code, 200)
        self.assertEqual(topic.data.count("<entry>".encode("utf-8")), 1)
        self.assertEqual(topic.data.find("The next one".encode("utf-8")), -1)
        self.assertEqual(draft.code, 404)

    def test_blog_atom_draft(self):
        controller = self.app.get_controller("BaseController")
        post = controller._post("the-return-of-the-maker")
        post["published"] = False
        level = self.app.level
        try:
            # not even in development mode a draft is carried by the feeds,
            # as these are read by the feed readers and never previewed
            self.app.level = logging.DEBUG
            result = self.app.get("/blog/feed.atom")
            topic = self.app.get("/blog/feed.atom?topic=opinion")
        finally:
            self.app.level = level
            post["published"] = True

        self.assertEqual(result.code, 404)
        self.assertEqual(
            result.data.find("The return of the maker".encode("utf-8")), -1
        )
        self.assertEqual(topic.code, 404)
        self.assertEqual(topic.data.find("The return of the maker".encode("utf-8")), -1)

    def test_blog_rss(self):
        controller = self.app.get_controller("BaseController")
        result = self.app.template(
            "rss.xml.tpl",
            posts=[controller._entry(post) for post in controller._published()],
        )
        feed = xml.etree.ElementTree.fromstring(result)

        self.assertEqual(
            result.startswith('<?xml version="1.0" encoding="utf-8"?>'), True
        )
        self.assertEqual(feed.tag, "rss")
        self.assertEqual(feed.get("version"), "2.0")
        self.assertNotEqual(result.find("<title>João Magalhães - Blog</title>"), -1)
        self.assertNotEqual(result.find("<link>http://localhost:8080/blog</link>"), -1)
        self.assertNotEqual(
            result.find(
                '<atom:link rel="self" type="application/rss+xml" '
                'href="http://localhost:8080/blog/feed.rss" />'
            ),
            -1,
        )
        self.assertNotEqual(
            result.find(
                "<lastBuildDate>Mon, 21 Dec 2026 00:00:00 +0000</lastBuildDate>"
            ),
            -1,
        )
        self.assertEqual(result.count("<item>"), 1)
        self.assertNotEqual(
            result.find(
                '<guid isPermaLink="true">'
                "http://localhost:8080/blog/the-return-of-the-maker</guid>"
            ),
            -1,
        )
        self.assertNotEqual(
            result.find("<pubDate>Mon, 21 Dec 2026 00:00:00 +0000</pubDate>"), -1
        )
        self.assertNotEqual(result.find("<dc:creator>João Magalhães</dc:creator>"), -1)
        self.assertEqual(result.count("<category>"), 4)
        self.assertNotEqual(result.find("<category>ai</category>"), -1)
        self.assertNotEqual(result.find("<description>AI is merging the product"), -1)
        self.assertNotEqual(result.find("<media:thumbnail "), -1)

        # the post is carried in full and escaped, next to its summary
        content = feed.find(
            "channel/item/{http://purl.org/rss/1.0/modules/content/}encoded"
        )
        self.assertEqual(content.text.startswith("<p>"), True)
        self.assertEqual(content.text.count("<h2 "), 6)
        self.assertEqual(content.text.find("<h1>"), -1)
        self.assertNotEqual(result.find("&gt;Back to the origins&lt;/h2&gt;"), -1)

    def test_blog_rss_route(self):
        result = self.app.get("/blog/feed.rss")

        self.assertEqual(result.code, 200)
        self.assertEqual(result.headers.get("Content-Type"), "application/rss+xml")
        self.assertEqual(result.data.count("<item>".encode("utf-8")), 1)
        self.assertEqual(xml.etree.ElementTree.fromstring(result.data).tag, "rss")

        result = self.app.get("/blog/feed.rss?topic=opinion")
        self.assertEqual(result.code, 200)
        self.assertNotEqual(
            result.data.find(
                "<title>João Magalhães - Blog - #opinion</title>".encode("utf-8")
            ),
            -1,
        )

        result = self.app.get("/blog/feed.rss?topic=unknown")
        self.assertEqual(result.code, 404)

    def test_blog_post(self):
        controller = self.app.get_controller("BaseController")
        result = self.app.template(
            "posts/the-return-of-the-maker.html.tpl",
            mode="simplified narrow center",
            post=controller._post("the-return-of-the-maker"),
        )

        self.assertNotEqual(result.find('<section class="title">'), -1)
        self.assertNotEqual(result.find('<script type="application/ld+json">'), -1)
        self.assertNotEqual(result.find("<h1>The return of the maker</h1>"), -1)
        self.assertNotEqual(
            result.find(
                "<h4>21-12-2026 &middot; João Magalhães &middot; "
                '<span class="minutes">4 min read</span></h4>'
            ),
            -1,
        )
        self.assertNotEqual(
            result.find("<title>João Magalhães - The return of the maker</title>"), -1
        )
        self.assertEqual(result.count("<h2 "), 6)
        self.assertNotEqual(
            result.find('<h2 id="back-to-the-origins">Back to the origins</h2>'), -1
        )
        self.assertNotEqual(result.find('class="simple active" href="/blog"'), -1)
        self.assertEqual(result.find("ChatGPT"), -1)
        self.assertEqual(result.find("blog/001/"), -1)

    def test_blog_post_topics(self):
        controller = self.app.get_controller("BaseController")
        result = self.app.template(
            "posts/the-return-of-the-maker.html.tpl",
            mode="simplified narrow center",
            post=controller._post("the-return-of-the-maker"),
        )

        self.assertNotEqual(
            re.search(
                '<h4>21-12-2026 &middot; [^<]*<span class="minutes">4 min read</span>'
                '</h4>\\s*<nav class="topics">',
                result,
            ),
            None,
        )
        self.assertNotEqual(
            result.find(
                '<a class="topic" href="/blog?topic=ai-processes">#ai-processes</a>'
            ),
            -1,
        )
        self.assertNotEqual(
            result.find(
                '<a class="topic" href="/blog?topic=software-development-lifecycle">'
                "#software-development-lifecycle</a>"
            ),
            -1,
        )
        self.assertNotEqual(
            result.find('<a class="topic" href="/blog?topic=opinion">#opinion</a>'), -1
        )
        self.assertNotEqual(
            result.find('<a class="topic" href="/blog?topic=ai">#ai</a>'), -1
        )
        self.assertNotEqual(
            result.find(
                'name="keywords" content="ai processes,'
                'software development lifecycle,opinion,ai"'
            ),
            -1,
        )
        self.assertNotEqual(result.find('property="og:type" content="article"'), -1)
        self.assertEqual(result.count('property="article:tag"'), 4)
        self.assertNotEqual(
            result.find(
                'property="article:tag" content="software development lifecycle"'
            ),
            -1,
        )
        self.assertNotEqual(self.index.find('property="og:type" content="website"'), -1)
        self.assertEqual(self.index.find('property="article:tag"'), -1)

        post = dict(controller._post("the-return-of-the-maker"))
        del post["topics"]
        result = self.app.template(
            "posts/the-return-of-the-maker.html.tpl",
            mode="simplified narrow center",
            post=post,
        )

        self.assertEqual(result.find('<nav class="topics">'), -1)
        self.assertEqual(result.find('property="article:tag"'), -1)
        self.assertNotEqual(
            result.find('name="keywords" content="software development,'), -1
        )

    def test_blog_post_summary(self):
        controller = self.app.get_controller("BaseController")
        post = dict(controller._post("the-return-of-the-maker"))
        post["summary"] = "Tools & <b>makers</b>"
        result = self.app.template(
            "posts/the-return-of-the-maker.html.tpl",
            mode="simplified narrow center",
            post=post,
        )

        # the summary is the last thing of the top of the post, after its
        # topics, and is always escaped, as it is written as plain text
        self.assertNotEqual(
            re.search(
                "</nav>\\s*"
                '<p class="summary">Tools &amp; &lt;b&gt;makers&lt;/b&gt;</p>'
                "\\s*</section>",
                result,
            ),
            None,
        )

        del post["summary"]
        result = self.app.template(
            "posts/the-return-of-the-maker.html.tpl",
            mode="simplified narrow center",
            post=post,
        )

        self.assertEqual(result.find('class="summary"'), -1)

    def test_blog_post_metadata(self):
        controller = self.app.get_controller("BaseController")
        result = self.app.template(
            "posts/the-return-of-the-maker.html.tpl",
            mode="simplified narrow center",
            post=controller._post("the-return-of-the-maker"),
        )

        self.assertNotEqual(
            result.find(
                '<link rel="canonical" href="/blog/the-return-of-the-maker" />'
            ),
            -1,
        )
        self.assertNotEqual(
            result.find('property="og:title" content="The return of the maker"'), -1
        )
        self.assertNotEqual(
            result.find('name="twitter:title" content="The return of the maker"'), -1
        )
        self.assertNotEqual(
            result.find('property="og:site_name" content="João Magalhães"'), -1
        )
        self.assertNotEqual(
            result.find(
                'name="description" content="AI is merging the product manager, '
                "the designer and the engineer back into one role, the maker."
            ),
            -1,
        )
        self.assertNotEqual(
            result.find('name="twitter:card" content="summary_large_image"'), -1
        )
        self.assertEqual(
            result.count("/static/images/cards/the-return-of-the-maker.png"), 3
        )
        self.assertEqual(result.find("avatar_neo.png"), result.rfind("avatar_neo.png"))
        self.assertNotEqual(result.find('property="og:image:width" content="1200"'), -1)
        self.assertNotEqual(result.find('property="og:image:height" content="630"'), -1)
        self.assertNotEqual(
            result.find(
                'name="twitter:image:alt" content="The return of the maker: AI is merging'
            ),
            -1,
        )
        self.assertNotEqual(
            result.find('property="article:published_time" content="2026-12-21"'), -1
        )
        self.assertNotEqual(
            result.find('name="twitter:data1" content="João Magalhães"'), -1
        )
        self.assertNotEqual(
            result.find('name="twitter:data2" content="4 min read"'), -1
        )

        schemas = [
            json.loads(match)
            for match in re.findall(
                '<script type="application/ld\\+json">(.*?)</script>', result, re.DOTALL
            )
        ]
        self.assertEqual(
            [schema["@type"] for schema in schemas], ["Person", "BlogPosting"]
        )
        self.assertEqual(schemas[1]["headline"], "The return of the maker")
        self.assertEqual(schemas[1]["datePublished"], "2026-12-21")
        self.assertEqual(schemas[1]["author"]["name"], "João Magalhães")
        self.assertEqual(len(schemas[1]["keywords"]), 4)
        self.assertEqual(
            schemas[1]["url"].endswith("/blog/the-return-of-the-maker"), True
        )
        self.assertEqual(
            schemas[1]["image"].endswith("/images/cards/the-return-of-the-maker.png"),
            True,
        )

        self.assertNotEqual(
            self.index.find('name="twitter:card" content="summary"'), -1
        )
        self.assertNotEqual(
            self.index.find('property="og:title" content="João Magalhães"'), -1
        )
        self.assertEqual(self.index.find("BlogPosting"), -1)
        self.assertEqual(self.index.find("article:published_time"), -1)
        self.assertEqual(self.index.find("twitter:label1"), -1)

        post = dict(controller._post("the-return-of-the-maker"))
        del post["summary"], post["minutes"], post["card"]
        result = self.app.template(
            "posts/the-return-of-the-maker.html.tpl",
            mode="simplified narrow center",
            post=post,
        )

        self.assertNotEqual(
            result.find('property="og:title" content="The return of the maker"'), -1
        )
        self.assertNotEqual(result.find('name="twitter:card" content="summary"'), -1)
        self.assertNotEqual(result.find('property="og:image:width" content="256"'), -1)
        self.assertNotEqual(
            result.find('name="description" content="Old-school software engineer'), -1
        )
        self.assertEqual(result.find("/images/cards/"), -1)
        self.assertEqual(result.find("twitter:label1"), -1)
        self.assertNotEqual(
            result.find("<h4>21-12-2026 &middot; João Magalhães</h4>"), -1
        )

    def test_blog_post_all(self):
        self.posts[:] = self.all_posts

        dates = ["-".join(reversed(post["date"].split("-"))) for post in self.all_posts]
        self.assertEqual(dates, sorted(dates, reverse=True))

        # every post of the blog has its page, its card and the images it
        # shows, and is carried by the feeds
        feed = self.app.get("/blog/feed.atom")
        self.assertEqual(feed.code, 200)
        self.assertEqual(
            feed.data.count("<entry>".encode("utf-8")), len(self.all_posts)
        )
        for post in self.all_posts:
            result = self.app.template(
                "posts/%s.html.tpl" % post["slug"],
                mode="simplified narrow center",
                post=post,
            )
            self.assertNotEqual(result.find("<h1>%s</h1>" % post["title"]), -1)

            # every section has an address of its own, to be linked by
            content = result.split('<section class="blog">')[1]
            anchors = re.findall('<h[2-6] id="([a-z0-9-]+)">', content)
            self.assertEqual(len(anchors), len(re.findall("<h[2-6]", content)))
            self.assertEqual(len(anchors), len(set(anchors)))

            images = re.findall('(?:src|srcset)="(/static/images/posts/[^"?]+)', result)
            for path in images + ["/static/%s" % post["card"]]:
                self.assertEqual(self.app.get(path).code, 200)

    def test_blog_post_feed(self):
        controller = self.app.get_controller("BaseController")
        result = self.app.template(
            "posts/the-return-of-the-maker.html.tpl",
            feed=True,
            post=controller._post("the-return-of-the-maker"),
        )

        self.assertEqual(result.strip().startswith("<p>"), True)
        self.assertEqual(result.strip().endswith("</p>"), True)
        self.assertEqual(result.count("<h2 "), 6)
        self.assertEqual(result.find("<html"), -1)
        self.assertEqual(result.find("<h1>"), -1)
        self.assertEqual(result.find('<section class="title">'), -1)
        self.assertEqual(result.find('class="menu"'), -1)
        self.assertEqual(result.find("<meta "), -1)

    def test_blog_post_secure(self):
        controller = self.app.get_controller("BaseController")
        result = self.app.template(
            "posts/the-return-of-the-maker.html.tpl",
            mode="simplified narrow center",
            post=controller._post("the-return-of-the-maker"),
        )

        self.assertEqual(result.find('href="http://'), -1)
        self.assertEqual(result.find('href="//'), -1)
        self.assertEqual(result.find('src="//'), -1)

        unsafe = re.findall('target="_blank"(?![^>]*rel="noopener")', result)
        self.assertEqual(len(unsafe), 0)

    def test_blog_post_route(self):
        result = self.app.get("/blog/the-return-of-the-maker")

        self.assertEqual(result.code, 200)
        self.assertNotEqual(
            result.data.find("<h1>The return of the maker</h1>".encode("utf-8")), -1
        )

    def test_blog_post_alias(self):
        controller = self.app.get_controller("BaseController")
        post = controller._post("2026-12-21-the-return-of-the-maker")

        self.assertEqual(post["slug"], "the-return-of-the-maker")
        self.assertEqual(controller._alias(post), "2026-12-21-the-return-of-the-maker")

        result = self.app.get("/blog/2026-12-21-the-return-of-the-maker")

        self.assertEqual(result.code, 200)
        self.assertNotEqual(
            result.data.find("<h1>The return of the maker</h1>".encode("utf-8")), -1
        )
        self.assertNotEqual(
            re.search(
                '<link rel="canonical" href="[^"]*/blog/the-return-of-the-maker" />'.encode(
                    "utf-8"
                ),
                result.data,
            ),
            None,
        )

        # the preview of the link is of the address of the alias, so that
        # it is fetched again by the services that cached the one of the slug
        self.assertNotEqual(
            re.search(
                '<meta property="og:url" content="[^"]*'
                '/blog/2026-12-21-the-return-of-the-maker" />'.encode("utf-8"),
                result.data,
            ),
            None,
        )

        # only the ISO date of the post, in front of its slug, makes for
        # its alias, any other date or order is not found
        result = self.app.get("/blog/2026-12-22-the-return-of-the-maker")
        self.assertEqual(result.code, 404)

        result = self.app.get("/blog/21-12-2026-the-return-of-the-maker")
        self.assertEqual(result.code, 404)

        result = self.app.get("/blog/the-return-of-the-maker-2026-12-21")
        self.assertEqual(result.code, 404)

        result = self.app.get("/blog/2026-12-21")
        self.assertEqual(result.code, 404)

        # the alias of a draft is not served either, as its slug
        post["published"] = False
        try:
            result = self.app.get("/blog/2026-12-21-the-return-of-the-maker")
        finally:
            post["published"] = True

        self.assertEqual(result.code, 404)
        self.assertEqual(
            result.data.find("The return of the maker".encode("utf-8")), -1
        )

    def test_blog_post_moved(self):
        controller = self.app.get_controller("BaseController")
        moved = sys.modules[controller.__module__].MOVED

        result = self.app.get("/blog/ai-ate-my-ram")

        self.assertEqual(result.code, 301)
        self.assertEqual(
            result.headers.get("Location").endswith("/blog/ai-made-my-ram-expensive"),
            True,
        )

        # an address that moved always leads to a post that exists, and
        # is never the one of a post itself, that would not be reachable
        slugs = [post["slug"] for post in self.all_posts]
        for slug, target in moved.items():
            self.assertEqual(target in slugs, True)
            self.assertEqual(slug in slugs, False)

        result = self.app.get("/blog/ai-ate-my-ram/extra")
        self.assertEqual(result.code, 404)

    def test_blog_post_card(self):
        result = self.app.get("/static/images/cards/the-return-of-the-maker.png")

        self.assertEqual(result.code, 200)
        self.assertEqual(result.headers.get("Content-Type"), "image/png")
        self.assertEqual(result.data.startswith(b"\x89PNG"), True)

    def test_blog_post_unknown(self):
        result = self.app.get("/blog/unknown")
        self.assertEqual(result.code, 404)

        result = self.app.get("/blog/The-Return-Of-The-Maker")
        self.assertEqual(result.code, 404)

        result = self.app.get("/blog/..%2Fpartials%2Flayout")
        self.assertEqual(result.code, 404)

        result = self.app.get("/blog/the-return-of-the-maker/extra")
        self.assertEqual(result.code, 404)

    def test_blog_post_draft(self):
        controller = self.app.get_controller("BaseController")
        post = controller._post("the-return-of-the-maker")
        post["published"] = False
        level = self.app.level
        try:
            self.app.level = logging.DEBUG
            preview = self.app.get("/blog/the-return-of-the-maker")
            self.app.level = logging.INFO
            result = self.app.get("/blog/the-return-of-the-maker")
        finally:
            self.app.level = level
            post["published"] = True

        self.assertEqual(preview.code, 200)
        self.assertNotEqual(
            preview.data.find("<h1>The return of the maker</h1>".encode("utf-8")), -1
        )
        self.assertEqual(result.code, 404)
        self.assertNotEqual(
            result.data.find("<h1>Page Not Found</h1>".encode("utf-8")), -1
        )
        self.assertEqual(
            result.data.find("The return of the maker".encode("utf-8")), -1
        )

    def test_post(self):
        result = self.app.get("/post")

        self.assertEqual(result.code, 303)
        self.assertEqual(
            result.headers.get("Location").endswith("/blog/the-return-of-the-maker"),
            True,
        )

    def test_post_latest(self):
        controller = self.app.get_controller("BaseController")
        posts = sys.modules[controller.__module__].POSTS
        posts.insert(
            0,
            dict(
                slug="the-next-one",
                title="The next one",
                date="28-12-2026",
                published=True,
            ),
        )
        posts.insert(
            0, dict(slug="a-draft", title="A draft", date="30-12-2026", published=False)
        )
        try:
            result = self.app.get("/post")
        finally:
            del posts[:2]

        self.assertEqual(result.code, 303)
        self.assertEqual(
            result.headers.get("Location").endswith("/blog/the-next-one"), True
        )

    def test_post_draft(self):
        controller = self.app.get_controller("BaseController")
        post = controller._post("the-return-of-the-maker")
        post["published"] = False
        try:
            result = self.app.get("/post")
        finally:
            post["published"] = True

        self.assertEqual(result.code, 404)
        self.assertEqual(result.headers.get("Location"), None)

    def test_projects(self):
        result = self.app.template("projects.html.tpl", mode="simplified narrow center")

        self.assertNotEqual(result.find("<h1>Projects</h1>"), -1)
        self.assertNotEqual(result.find('<p class="condensed">'), -1)
        self.assertNotEqual(
            result.find("github.com/hivesolutions/appier, since 2013"), -1
        )
        self.assertNotEqual(result.find("github.com/joamag/boytacean, since 2022"), -1)
        self.assertNotEqual(
            result.find(
                "WSGI &amp; ASGI Python web framework, with batteries included"
            ),
            -1,
        )

    def test_projects_route(self):
        result = self.app.get("/projects")

        self.assertEqual(result.code, 200)
        self.assertNotEqual(result.data.find("<h1>Projects</h1>".encode("utf-8")), -1)

    def test_llms(self):
        result = self.app.template("llms.txt.tpl", content_type="text/plain")

        self.assertEqual(result.startswith("# João Magalhães"), True)
        self.assertNotEqual(
            result.find(
                "> Old-school software engineer building the new-school way: "
                "small teams and AI as leverage. Partner at"
            ),
            -1,
        )
        self.assertEqual(result.find("technology enthusiast"), -1)
        self.assertNotEqual(result.find("## Pages"), -1)
        self.assertNotEqual(result.find("- [Experience]("), -1)
        self.assertNotEqual(
            result.find("- [Atom feed](http://localhost:8080/blog/feed.atom): "), -1
        )
        self.assertNotEqual(
            result.find("- [RSS feed](http://localhost:8080/blog/feed.rss): "), -1
        )
        self.assertNotEqual(result.find("## Projects"), -1)
        self.assertNotEqual(
            result.find("[Boytacean](https://github.com/joamag/boytacean)"), -1
        )
        self.assertNotEqual(result.find("joao@joao.me"), -1)
        self.assertNotEqual(result.find("[Résumé](https://resume.joao.me/compact)"), -1)
        self.assertEqual(result.find("Kraken"), -1)
        self.assertEqual(result.find("Chief Executive Officer"), -1)
        self.assertEqual(result.find("Amplemarket"), -1)

    def test_llms_route(self):
        result = self.app.get("/llms.txt")

        self.assertEqual(result.code, 200)
        self.assertEqual(result.headers.get("Content-Type"), "text/plain")
        self.assertEqual(
            result.data.startswith("# João Magalhães".encode("utf-8")), True
        )
