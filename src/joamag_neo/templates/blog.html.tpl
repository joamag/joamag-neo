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
                <a class="simple" href="{{ url_for('base.blog') }}">Show all posts</a>
            </p>
        {% else %}
            <p class="condensed">
                Occasional writing about software, side projects and the odd experiment
                that got out of hand.<br/>
                Nothing on a schedule, just whatever turned out interesting enough
                to be worth writing down.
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
                <time>{{ post.date }}</time>{% if post.minutes %} &middot; {{ post.minutes }} min read{% endif %}
                {% if post.topics %}
                    <span class="topics">
                        {% for tag in post.topics %}
                            <a class="topic {% if tag == topic %}active{% endif %}" href="{{ url_for('base.blog', topic = tag) }}">#{{ tag }}</a>
                        {% endfor %}
                    </span>
                {% endif %}
            </p>
        {% endfor %}
    </section>
{% endblock %}
