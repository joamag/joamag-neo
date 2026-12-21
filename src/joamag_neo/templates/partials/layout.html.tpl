{% extends "partials/base.html.tpl" %}
{% set features = config.conf("FEATURES", ["about", "experience", "blog", "projects", "resume"], cast = list) %}
{% set resume = config.conf("RESUME")|default("resume.joao.me/compact", True) %}
{% set handle = config.conf("HANDLE")|default("joamag", True) %}
{% macro menu(section) -%}
    <div class="menu">
        <h3>@{{ handle }}</h3>
        <ul>
            {% if "about" in features %}
                <li><a class="simple {% if section == 'about' %}active{% endif %}" href="/">About</a></li>
            {% endif %}
            {% if "experience" in features %}
                <li><a class="simple {% if section == 'experience' %}active{% endif %}" href="/experience">Experience</a></li>
            {% endif %}
            {% if "blog" in features %}
                <li><a class="simple {% if section == 'blog' %}active{% endif %}" href="/blog">Blog</a></li>
            {% endif %}
            {% if "projects" in features %}
                <li><a class="simple {% if section == 'projects' %}active{% endif %}" href="/projects">Projects</a></li>
            {% endif %}
            {% if "resume" in features %}
                <li><a class="simple {% if section == 'resume' %}active{% endif %}" target="_blank" rel="noopener" href="https://{{ resume }}">Résumé</a></li>
            {% endif %}
        </ul>
    </div>
{%- endmacro %}
{% block html %}
    {% include "partials/doctype.html.tpl" %}
    <head>
        {% block head scoped %}
            {% include "partials/content_type.html.tpl" %}
            {% include "partials/includes.html.tpl" %}
            {% include "partials/analytics.html.tpl" %}
            {% include "partials/meta.html.tpl" %}
            {% include "partials/og.html.tpl" %}
            {% include "partials/twitter.html.tpl" %}
            {% include "partials/schema.html.tpl" %}
            {% include "partials/feeds.html.tpl" %}
            <title>{{ title }}{% block title %}{% endblock %}</title>
        {% endblock %}
    </head>
    <body class="ux wait-load {{ mode }} {% block body_extras %}{% endblock %}" data-locale="en-us">
        <div id="header" class="header replace">
            {% block header %}
                {% include "partials/header.html.tpl" with context %}
            {% endblock %}
        </div>
        <div id="content" class="content {{ mode }}">{% block content %}{% endblock %}</div>
        <div id="footer" class="footer">
            {% block footer %}
                {% include "partials/footer.html.tpl" with context %}
            {% endblock %}
        </div>
    </body>
    <footer>
        {% include "partials/includes.footer.html.tpl" %}
    </footer>
    {% include "partials/end_doctype.html.tpl" %}
{% endblock %}
