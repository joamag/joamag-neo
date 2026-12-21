{% extends "partials/layout.html.tpl" %}
{% block title %} - {{ post.title }}{% endblock %}
{% set type = "article" %}
{% set tags = post.topics|default([], True)|map("replace", "-", " ")|list %}
{% set keywords = tags|join(",") %}
{% block content %}
    {{ menu("blog") }}
    <section class="title">
        <h1>{{ post.title }}</h1>
        <h4>{{ post.date }}</h4>
        {% if post.topics %}
            <nav class="topics">
                {% for tag in post.topics %}
                    <a class="topic" href="{{ url_for('base.blog', topic = tag) }}">#{{ tag }}</a>
                {% endfor %}
            </nav>
        {% endif %}
    </section>
    <section class="blog">
        {% block post %}{% endblock %}
    </section>
{% endblock %}
