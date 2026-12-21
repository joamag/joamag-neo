<meta name="twitter:card" content="{{ twitter_card }}" />
<meta name="twitter:site" content="@{{ twitter }}" />
<meta name="twitter:creator" content="@{{ twitter }}" />
<meta name="twitter:title" content="{{ headline }}" />
<meta name="twitter:description" content="{{ description }}" />
<meta name="twitter:image" content="{{ url_for('static', filename = image, absolute = True, touch = False) }}" />
<meta name="twitter:image:alt" content="{{ image_alt }}" />
{% if reading %}
<meta name="twitter:label1" content="Written by" />
<meta name="twitter:data1" content="{{ name }}" />
<meta name="twitter:label2" content="Reading time" />
<meta name="twitter:data2" content="{{ reading }}" />
{% endif %}
