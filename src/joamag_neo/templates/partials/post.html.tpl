{% extends "partials/entry.html.tpl" if feed else "partials/layout.html.tpl" %}
{% block title %} - {{ post.title }}{% endblock %}
{% set type = "article" %}
{% set tags = post.topics|default([], True)|map("replace", "-", " ")|list %}
{% set keywords = tags|join(",") %}
{% set headline = post.title %}
{% set description = post.summary %}
{% set image = post.card %}
{% set image_width = 1200 if post.card else none %}
{% set image_height = 630 if post.card else none %}
{% set image_alt = "%s: %s" % (post.title, post.summary) if post.card else none %}
{% set twitter_card = "summary_large_image" if post.card else none %}
{% set published = post.date.split("-")|reverse|join("-") %}
{% set reading = "%d min read" % post.minutes if post.minutes else none %}
{% set canonical = url_for('base.blog_post', slug = post.slug) %}
{% block content %}
    {{ menu("blog") }}
    <section class="title">
        <h1>{{ post.title }}</h1>
        <h4>{{ post.date }} &middot; {{ name }}{% if post.minutes %} &middot; <span class="minutes">{{ post.minutes }} min read</span>{% endif %}</h4>
        {% if post.topics %}
            <nav class="topics">
                {% for tag in post.topics %}
                    <a class="topic" href="{{ url_for('base.blog', topic = tag) }}">#{{ tag }}</a>
                {% endfor %}
            </nav>
        {% endif %}
        {% if post.summary %}
            <p class="summary">{{ post.summary }}</p>
        {% endif %}
    </section>
    <section class="blog">
        {% block post %}{% endblock %}
    </section>
{% endblock %}
