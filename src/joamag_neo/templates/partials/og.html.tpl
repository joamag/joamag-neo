<meta property="og:type" content="{{ type }}" />
<meta property="og:site_name" content="{{ title }}" />
<meta property="og:title" content="{{ headline }}" />
<meta property="og:description" content="{{ description }}" />
<meta property="og:locale" content="en_US" />
<meta property="og:url" content="{{ canonical|absolute_url if canonical else url_for('location', absolute = True) }}" />
<meta property="og:image" content="{{ url_for('static', filename = image, absolute = True, touch = False) }}" />
<meta property="og:image:width" content="{{ image_width }}" />
<meta property="og:image:height" content="{{ image_height }}" />
<meta property="og:image:alt" content="{{ image_alt }}" />
{% if published %}
<meta property="article:published_time" content="{{ published }}" />
<meta property="article:author" content="{{ url_for('base.index', absolute = True) }}" />
{% endif %}
{% for tag in tags %}
<meta property="article:tag" content="{{ tag }}" />
{% endfor %}
<meta property="business:contact_data:street_address" content="{{ street_address }}" />
<meta property="business:contact_data:locality" content="{{ locality }}" />
<meta property="business:contact_data:postal_code" content="{{ postal_code }}" />
<meta property="business:contact_data:country_name" content="{{ country }}" />
<meta property="place:location:latitude" content="{{ latitude }}" />
<meta property="place:location:longitude" content="{{ longitude }}" />
