#!/usr/bin/python
# -*- coding: utf-8 -*-

import datetime
import email.utils

import appier

POSTS = [
    dict(
        slug="ai-made-my-ram-expensive",
        title="AI made my RAM expensive, but my hardware better",
        summary="The same gaming PC now costs 56% more, and memory is to blame. But AI is also helping data centers, home computers and even the NES do more with less.",
        date="23-12-2026",
        minutes=9,
        topics=["ai", "hardware", "omarchy", "opinion", "ramageddon"],
        card="images/cards/ai-made-my-ram-expensive.png",
        published=True,
    ),
    dict(
        slug="the-return-of-the-maker",
        title="The return of the maker",
        summary="AI is merging the product manager, the designer and the engineer back into one role, the maker. Why it is happening, and what it means for engineers, PMs and companies.",
        date="21-12-2026",
        minutes=4,
        topics=["ai-processes", "software-development-lifecycle", "opinion", "ai"],
        card="images/cards/the-return-of-the-maker.png",
        published=True,
    ),
]
""" The blog posts, newest first, each one rendered from the
template under the posts directory named after its slug and
listed under each of its topics, the unpublished ones are only
reachable in development mode """

MOVED = {"ai-ate-my-ram": "ai-made-my-ram-expensive"}
""" The slugs that posts used to have, associated with their
current ones, so that the links to them keep on working """


class BaseController(appier.Controller):
    @appier.route("/", "GET")
    def index(self):
        return self.template("index.html.tpl", mode="simplified narrow center")

    @appier.route("/experience", "GET")
    def experience(self):
        return self.template("experience.html.tpl", mode="simplified narrow center")

    @appier.route("/blog", "GET")
    def blog(self):
        topics = self._topics()
        topic = self._topic(topics)
        return self.template(
            "blog.html.tpl",
            mode="simplified narrow center",
            posts=self._published(topic=topic),
            topics=topics,
            topic=topic,
        )

    @appier.route("/blog/feed.atom", "GET")
    def blog_atom(self):
        # the routes of the feeds come before the one of the posts, as
        # the slug of a post may hold a dot and would then match them
        return self._feed("atom.xml.tpl", "application/atom+xml")

    @appier.route("/blog/feed.rss", "GET")
    def blog_rss(self):
        return self._feed("rss.xml.tpl", "application/rss+xml")

    @appier.route("/blog/<str:slug>", "GET")
    def blog_post(self, slug):
        if slug in MOVED:
            return self.redirect(
                self.url_for("base.blog_post", slug=MOVED[slug]), code=301
            )
        post = self._post(slug)
        return self.template(
            "posts/%s.html.tpl" % post["slug"],
            mode="simplified narrow center",
            post=post,
        )

    @appier.route("/post", "GET")
    def post(self):
        posts = self._published()
        if not posts:
            raise appier.NotFoundError(message="No published posts")
        return self.redirect(self.url_for("base.blog_post", slug=posts[0]["slug"]))

    @appier.route("/projects", "GET")
    def projects(self):
        return self.template("projects.html.tpl", mode="simplified narrow center")

    @appier.route("/robots.txt", "GET")
    def robots(self):
        return self.template("robots.txt.tpl", content_type="text/plain")

    @appier.route("/keybase.txt", "GET")
    def keybase(self):
        return self.template("keybase.txt.tpl", content_type="text/plain")

    @appier.route("/llms.txt", "GET")
    def llms(self):
        return self.template("llms.txt.tpl", content_type="text/plain")

    @appier.error_handler(404)
    def not_found_code(self, error):
        if self.is_devel():
            return False
        return self.template("404.html.tpl", mode="simplified")

    @appier.exception_handler(BaseException)
    def base_exception_handle(self, error):
        if self.is_devel():
            return False
        return self.template("error.html.tpl", mode="simplified", error=error)

    def _published(self, topic=None):
        return [
            post
            for post in POSTS
            if post["published"] and (not topic or topic in post.get("topics", []))
        ]

    def _post(self, slug):
        # looks for the post with the provided slug (or its alias), the
        # template is only ever resolved from a known post (never from
        # the slug itself) and unpublished posts are only served in
        # development mode, so that they can be previewed before being
        # published
        for post in POSTS:
            if not post["slug"] == slug and not self._alias(post) == slug:
                continue
            if not post["published"] and not self.is_devel():
                break
            return post
        raise appier.NotFoundError(message="Post not found")

    def _alias(self, post):
        # the alias of a post prefixes its slug with its ISO date, a new
        # address for the same post (as for bypassing the cache of the
        # link previews) that keeps the one of the slug as canonical
        date = datetime.datetime.strptime(post["date"], "%d-%m-%Y")
        return "%s-%s" % (date.strftime("%Y-%m-%d"), post["slug"])

    def _topics(self):
        # counts the published posts under each topic so that the most
        # used topics come first, with ties broken by name to keep the
        # order stable, a topic only used by drafts is never listed
        counts = dict()
        for post in self._published():
            for topic in post.get("topics", []):
                counts[topic] = counts.get(topic, 0) + 1
        return sorted(counts, key=lambda topic: (-counts[topic], topic))

    def _topic(self, topics):
        # only the topics of the published posts are accepted as a
        # filter, so that an unknown (or crafted) topic is never echoed
        # back into the page nor reveals the topics of the drafts
        topic = self.field("topic", None)
        if topic and not topic in topics:
            raise appier.NotFoundError(message="Topic not found")
        return topic

    def _feed(self, template, content_type):
        # the feeds take the same topic filter as the blog listing and
        # carry every post in full, newest first, an empty blog having
        # no feed as there is no post to date it from
        topic = self._topic(self._topics())
        posts = self._published(topic=topic)
        if not posts:
            raise appier.NotFoundError(message="No published posts")
        return self.template(
            template,
            content_type=content_type,
            posts=[self._entry(post) for post in posts],
            topic=topic,
        )

    def _entry(self, post):
        # renders the post without the page layout, as carried by the
        # feeds, and dates it at midnight UTC in the formats of both of
        # them, the one of RSS formatted apart from the current locale
        # (that would otherwise translate the names of days and months)
        date = datetime.datetime.strptime(post["date"], "%d-%m-%Y")
        date = date.replace(tzinfo=datetime.timezone.utc)
        content = self.template(
            "posts/%s.html.tpl" % post["slug"], detached=True, feed=True, post=post
        )

        # gives the images and the links of the post their full address,
        # as the feed readers show them outside of the website
        content = content.replace('="/', '="%s/' % self.owner.base_url())
        return dict(
            post,
            content=content.strip(),
            updated=date.isoformat(),
            pub_date=email.utils.format_datetime(date),
        )
