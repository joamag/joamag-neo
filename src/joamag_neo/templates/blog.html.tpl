{% extends "partials/layout.html.tpl" %}
{% block title %} - Blog{% endblock %}
{% block content %}
    {{ menu("blog") }}
    <section class="header">
        <h1>Blog</h1>
        <p class="condensed">
            Occasional writing about software, side projects and the odd experiment
            that got out of hand.<br/>
            Nothing on a schedule, just whatever turned out interesting enough
            to be worth writing down.
        </p>
    </section>
    <section class="blog">
        {% for post in posts %}
            <p class="highlight">
                <a class="simple" href="{{ url_for('base.blog_post', slug = post.slug) }}">{{ post.title }}</a><br/>
                <time>{{ post.date }}</time>
            </p>
        {% endfor %}
    </section>
{% endblock %}
