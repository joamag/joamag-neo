{%- set name = config.conf("NAME")|default("João Magalhães", True) -%}
{%- set topic = topic|default(none, True) -%}
<?xml version="1.0" encoding="utf-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:media="http://search.yahoo.com/mrss/">
    <channel>
        <title>{{ name }} - Blog{% if topic %} - #{{ topic }}{% endif %}</title>
        <link>{{ url_for('base.blog', topic = topic, absolute = True) }}</link>
        <description>Occasional writing about software, side projects and the odd experiment that got out of hand.</description>
        <language>en</language>
        <lastBuildDate>{{ posts[0].pub_date }}</lastBuildDate>
        <atom:link rel="self" type="application/rss+xml" href="{{ url_for('base.blog_rss', topic = topic, absolute = True) }}" />
        <image>
            <url>{{ url_for('static', filename = 'images/avatar_neo.png', absolute = True, touch = False) }}</url>
            <title>{{ name }} - Blog{% if topic %} - #{{ topic }}{% endif %}</title>
            <link>{{ url_for('base.blog', topic = topic, absolute = True) }}</link>
        </image>
        {% for post in posts %}
            <item>
                <title>{{ post.title }}</title>
                <link>{{ url_for('base.blog_post', slug = post.slug, absolute = True) }}</link>
                <guid isPermaLink="true">{{ url_for('base.blog_post', slug = post.slug, absolute = True) }}</guid>
                <pubDate>{{ post.pub_date }}</pubDate>
                <dc:creator>{{ name }}</dc:creator>
                {% for tag in post.topics %}
                    <category>{{ tag }}</category>
                {% endfor %}
                {% if post.summary %}
                    <description>{{ post.summary }}</description>
                {% endif %}
                {% if post.card %}
                    <media:thumbnail url="{{ url_for('static', filename = post.card, absolute = True, touch = False) }}" width="1200" height="630" />
                {% endif %}
                <content:encoded>{{ post.content }}</content:encoded>
            </item>
        {% endfor %}
    </channel>
</rss>
