#!/usr/bin/python
# -*- coding: utf-8 -*-

import appier

POSTS = [
    dict(
        slug="the-return-of-the-maker",
        title="The return of the maker",
        date="21-12-2026",
        published=True,
    )
]
""" The blog posts, newest first, each one rendered from the
template under the posts directory named after its slug, the
unpublished ones are only reachable in development mode """


class BaseController(appier.Controller):
    @appier.route("/", "GET")
    def index(self):
        return self.template("index.html.tpl", mode="simplified narrow center")

    @appier.route("/experience", "GET")
    def experience(self):
        return self.template("experience.html.tpl", mode="simplified narrow center")

    @appier.route("/blog", "GET")
    def blog(self):
        return self.template(
            "blog.html.tpl", mode="simplified narrow center", posts=self._published()
        )

    @appier.route("/blog/<str:slug>", "GET")
    def blog_post(self, slug):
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

    def _published(self):
        return [post for post in POSTS if post["published"]]

    def _post(self, slug):
        # looks for the post with the provided slug, the template is
        # only ever resolved from a known post (never from the slug
        # itself) and unpublished posts are only served in development
        # mode, so that they can be previewed before being published
        for post in POSTS:
            if not post["slug"] == slug:
                continue
            if not post["published"] and not self.is_devel():
                break
            return post
        raise appier.NotFoundError(message="Post not found")
