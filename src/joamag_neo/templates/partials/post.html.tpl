{% extends "partials/layout.html.tpl" %}
{% block title %} - {{ post.title }}{% endblock %}
{% block content %}
    {{ menu("blog") }}
    <section class="title">
        <h1>{{ post.title }}</h1>
        <h4>{{ post.date }}</h4>
    </section>
    <section class="blog">
        {% block post %}{% endblock %}
    </section>
{% endblock %}
