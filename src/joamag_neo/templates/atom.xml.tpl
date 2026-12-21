{%- set name = config.conf("NAME")|default("João Magalhães", True) -%}
{%- set topic = topic|default(none, True) -%}
<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xmlns:media="http://search.yahoo.com/mrss/" xml:lang="en" xml:base="{{ url_for('base.index', absolute = True) }}">
    <title>{{ name }} - Blog{% if topic %} - #{{ topic }}{% endif %}</title>
    <subtitle>Occasional writing about software, side projects and the odd experiment that got out of hand.</subtitle>
    <link rel="self" type="application/atom+xml" href="{{ url_for('base.blog_atom', topic = topic, absolute = True) }}" />
    <link rel="alternate" type="text/html" href="{{ url_for('base.blog', topic = topic, absolute = True) }}" />
    <id>{{ url_for('base.blog_atom', topic = topic, absolute = True) }}</id>
    <updated>{{ posts[0].updated }}</updated>
    <author>
        <name>{{ name }}</name>
        <uri>{{ url_for('base.index', absolute = True) }}</uri>
    </author>
    <icon>{{ url_for('static', filename = 'images/avatar_neo.png', absolute = True, touch = False) }}</icon>
    {% for post in posts %}
        <entry>
            <title>{{ post.title }}</title>
            <link rel="alternate" type="text/html" href="{{ url_for('base.blog_post', slug = post.slug, absolute = True) }}" />
            <id>{{ url_for('base.blog_post', slug = post.slug, absolute = True) }}</id>
            <published>{{ post.updated }}</published>
            <updated>{{ post.updated }}</updated>
            {% for tag in post.topics %}
                <category term="{{ tag }}" />
            {% endfor %}
            {% if post.summary %}
                <summary>{{ post.summary }}</summary>
            {% endif %}
            {% if post.card %}
                <media:thumbnail url="{{ url_for('static', filename = post.card, absolute = True, touch = False) }}" width="1200" height="630" />
            {% endif %}
            <content type="html">{{ post.content }}</content>
        </entry>
    {% endfor %}
</feed>
