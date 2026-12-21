{% if "blog" in features %}
{% if topic %}
<link rel="alternate" type="application/atom+xml" title="{{ name }} - Blog - #{{ topic }} (Atom)" href="{{ url_for('base.blog_atom', topic = topic) }}" />
<link rel="alternate" type="application/rss+xml" title="{{ name }} - Blog - #{{ topic }} (RSS)" href="{{ url_for('base.blog_rss', topic = topic) }}" />
{% endif %}
<link rel="alternate" type="application/atom+xml" title="{{ name }} - Blog (Atom)" href="{{ url_for('base.blog_atom') }}" />
<link rel="alternate" type="application/rss+xml" title="{{ name }} - Blog (RSS)" href="{{ url_for('base.blog_rss') }}" />
{% endif %}
