{% extends "partials/layout.html.tpl" %}
{% block title %} - Blog{% endblock %}
{% block content %}
    {{ menu("blog") }}
    <section class="header">
        <h1>Blog</h1>
        {% if topic %}
            <p class="condensed">
                Showing {% if posts|length == 1 %}the only post{% else %}the {{ posts|length }} posts{% endif %}
                tagged <b>#{{ topic }}</b>.<br/>
                <a class="simple" href="{{ url_for('base.blog') }}">Show all posts</a>, or follow #{{ topic }}
                through its <a class="simple" href="{{ url_for('base.blog_atom', topic = topic) }}">Atom</a>
                or <a class="simple" href="{{ url_for('base.blog_rss', topic = topic) }}">RSS</a> feed.
            </p>
        {% else %}
            <p class="condensed">
                Occasional writing about software, side projects and the odd experiment
                that got out of hand, from old-school engineering to building the
                new-school way with AI.
            </p>
            <p class="condensed">
                Nothing on a schedule, just whatever turned out interesting enough
                to be worth writing down, usually after building it, shipping it and
                living with it for a while.
            </p>
            <p class="condensed">
                Follow along through the <a class="simple" href="{{ url_for('base.blog_atom') }}">Atom</a>
                or <a class="simple" href="{{ url_for('base.blog_rss') }}">RSS</a> feed.
            </p>
        {% endif %}
        {% if topics %}
            <nav class="topics">
                {% for tag in topics %}
                    <a class="topic {% if tag == topic %}active{% endif %}" href="{{ url_for('base.blog', topic = tag) }}">#{{ tag }}</a>
                {% endfor %}
            </nav>
        {% endif %}
    </section>
    <section class="blog">
        {% for post in posts %}
            <p class="highlight">
                <a class="simple" href="{{ url_for('base.blog_post', slug = post.slug) }}">{{ post.title }}</a><br/>
                <span class="details">
                    <time>{{ post.date }}</time>{% if post.minutes %} &middot; {{ post.minutes }} min read{% endif %}
                    {% if post.topics %}
                        <span class="topics">
                            {% for tag in post.topics %}
                                <a class="topic {% if tag == topic %}active{% endif %}" href="{{ url_for('base.blog', topic = tag) }}">#{{ tag }}</a>
                            {% endfor %}
                        </span>
                    {% endif %}
                </span>
                {% if post.summary %}
                    <span class="summary">{{ post.summary }}</span>
                {% endif %}
            </p>
        {% endfor %}
    </section>
{% endblock %}
