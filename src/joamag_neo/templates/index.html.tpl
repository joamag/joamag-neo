{% extends "partials/layout.html.tpl" %}
{% block content %}
    {{ menu("about") }}
    <div class="above">
        <img class="avatar" alt="{{ name }}" width="256" height="256" fetchpriority="high"
             src="{{ url_for('static', filename = 'images/avatar_neo.png') }}" />
    </div>
    <section class="header">
        <h1>{{ name }}</h1>
        <p>
            Old-school software engineer building the new-school way: small teams, sharp tools, AI as leverage.<br/>
            Software engineer since the 2000s. Building mostly in Rust, TypeScript and C, betting on the maker.<br/>
            I build software end to end: idea, design, code, ship. Old school, with new tools.
        </p>
        <p>
            Partner at <a class="simple" href="https://www.hive.pt" target="_blank" rel="noopener">Hive Solutions</a> and <a class="simple" href="https://frontdoorhq.com" target="_blank" rel="noopener">Frontdoor</a>.<br/>
            Previously Co-founder and Chief Technology Officer at <a class="simple" href="https://www.platforme.com" target="_blank" rel="noopener">Platforme</a>.<br/>
            Creator of <a class="simple" href="https://github.com/hivesolutions/appier" target="_blank" rel="noopener">Appier</a>,
            <a class="simple" href="https://github.com/hivesolutions/netius" target="_blank" rel="noopener">Netius</a> and
            <a class="simple" href="https://github.com/hivesolutions/colony" target="_blank" rel="noopener">Colony framework</a>.
        </p>
        <p class="highlight">
            Always up for a conversation about software, open source or new ideas.<br/>
            Want to get in touch? Ping me at <a class="simple" href="mailto:{{ email }}?subject={{ ("Hey %s, let's have a chat" % name)|urlencode }}">{{ email }}</a>.
        </p>
    </section>
{% endblock %}
