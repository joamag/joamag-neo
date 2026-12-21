{% set socials = [
    {"label": "GitHub", "prefix": "github.com/", "handle": github, "icon": "M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"},
    {"label": "LinkedIn", "prefix": "linkedin.com/in/", "handle": linkedin, "icon": "M0 1.15C0 .52.52 0 1.18 0h13.64C15.48 0 16 .52 16 1.15v13.7c0 .63-.52 1.15-1.18 1.15H1.18C.52 16 0 15.48 0 14.85V1.15zm4.94 12.24V6.17H2.54v7.22h2.4zM3.74 5.18c.84 0 1.36-.55 1.36-1.25-.02-.71-.52-1.25-1.34-1.25-.82 0-1.36.54-1.36 1.25 0 .7.52 1.25 1.33 1.25h.01zm4.91 8.21V9.36c0-.22.02-.43.08-.59.17-.43.57-.88 1.23-.88.87 0 1.22.66 1.22 1.63v3.87h2.4V9.25c0-2.22-1.18-3.25-2.76-3.25-1.27 0-1.84.7-2.16 1.19v.02h-.02l.02-.02V6.17h-2.4c.03.68 0 7.22 0 7.22h2.4z"},
    {"label": "X (Twitter)", "prefix": "x.com/", "handle": twitter, "icon": "M12.6.75h2.45L9.7 6.87 16 15.25h-4.93l-3.86-5.05-4.42 5.05H.33l5.73-6.55L0 .75h5.05l3.49 4.62L12.6.75zm-.86 13.03h1.36L4.32 2.15H2.86l8.88 11.63z"}
] %}
<div class="footer-container">
    {% if own.config.footer %}
        <span>&copy; {{ copyright_year }} {{ copyright }}</span>
    {% endif %}
    <span class="social">
        {% for social in socials %}
            {% if social.handle %}
                <a href="https://{{ social.prefix }}{{ social.handle }}" target="_blank" rel="noopener" aria-label="{{ social.label }}" title="{{ social.label }}">
                    <svg viewBox="0 0 16 16" aria-hidden="true"><path d="{{ social.icon }}"/></svg>
                </a>
            {% endif %}
        {% endfor %}
        {% if "blog" in features %}
            <a href="{{ url_for('base.blog_rss') }}" aria-label="RSS feed" title="RSS feed">
                <svg viewBox="0 0 16 16" aria-hidden="true"><path d="M0 13.75a2.25 2.25 0 1 0 4.5 0a2.25 2.25 0 1 0-4.5 0zM0 5.5A10.5 10.5 0 0 1 10.5 16H8A8 8 0 0 0 0 8zM0 0A16 16 0 0 1 16 16H13.5A13.5 13.5 0 0 0 0 2.5z"/></svg>
            </a>
        {% endif %}
    </span>
</div>
