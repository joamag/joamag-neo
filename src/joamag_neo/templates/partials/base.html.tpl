{% set type = type|default("website", True) %}
{% set name = config.conf("NAME")|default("João Magalhães", True) %}
{% set title = title|default(name, True) %}
{% set author = author|default(name, True) %}
{% set description = description|default("Old-school software engineer building the new-school way: small teams and AI as leverage. Partner at Hive Solutions and Frontdoor, previously Co-founder and Chief Technology Officer at Platforme. Creator of Appier, Netius and Colony framework.", True) %}
{% set keywords = keywords|default("software development,ios development,full stack development,developers", True) %}
{% set tags = tags|default([], True) %}
{% set twitter = config.conf("TWITTER")|default("joamag", True) %}
{% set email = config.conf("EMAIL")|default("joao@joao.me", True) %}
{% set github = config.conf("GITHUB")|default("joamag", True) %}
{% set gitlab = config.conf("GITLAB")|default("joamag", True) %}
{% set linkedin = config.conf("LINKEDIN")|default("joamag", True) %}
{% set bluesky = config.conf("BLUESKY")|default("joamag.bsky.social", True) %}
{% set keybase = config.conf("KEYBASE")|default("joamag", True) %}
{% set job_title = config.conf("JOB_TITLE")|default("Partner", True) %}
{% set company = config.conf("COMPANY")|default("Hive Solutions", True) %}
{% set company_url = config.conf("COMPANY_URL")|default("https://www.hive.pt", True) %}
{% set analytics_id = config.conf("ANALYTICS_ID")|default("", True) %}
{% set knows_about = config.conf("KNOWS_ABOUT", ["Python", "Rust", "Web Frameworks", "Software Architecture", "Open Source"], cast = list) %}
{% set projects = [
    {"label": "Appier", "prefix": "github.com/hivesolutions/", "handle": "appier", "description": "WSGI & ASGI Python web framework, with batteries included", "year": "2013"},
    {"label": "Netius", "prefix": "github.com/hivesolutions/", "handle": "netius", "description": "Asynchronous networking library with everything imaginable", "year": "2014"},
    {"label": "Colony", "prefix": "github.com/hivesolutions/", "handle": "colony", "description": "OSGi inspired Python plugin based component framework", "year": "2011"},
    {"label": "Boytacean", "prefix": "github.com/joamag/", "handle": "boytacean", "description": "Fast and safe Game Boy emulator written in Rust", "year": "2022"}
] %}
{% set street_address = street_address|default("Rua 31 de Janeiro, 190A 3º Dto.", True) %}
{% set locality = locality|default("Porto", True) %}
{% set postal_code = postal_code|default("4000-542", True) %}
{% set country = country|default("Portugal", True) %}
{% set country_code = country_code|default("PT", True) %}
{% set latitude = latitude|default("41.146117", True) %}
{% set longitude = longitude|default("-8.607893", True) %}
{% set copyright = owner.copyright|default(copyright, True)|default("João Magalhães", True) %}
{% set copyright_year = owner.copyright_year|default(copyright_year, True)|default("2008-2026", True) %}
{% if htitle %}{% set title = htitle + " - " + title %}{% endif %}
{% if hdescription %}{% set description = hdescription %}{% endif %}
{% set headline = headline|default(title, True) %}
{% set image = image|default("images/avatar_neo.png", True) %}
{% set image_width = image_width|default(256, True) %}
{% set image_height = image_height|default(256, True) %}
{% set image_alt = image_alt|default(name, True) %}
{% set twitter_card = twitter_card|default("summary", True) %}
{% set published = published|default("", True) %}
{% set reading = reading|default("", True) %}
{% set canonical = canonical|default("", True) %}
{% block html scoped %}{% endblock %}
