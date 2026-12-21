{%- set name = config.conf("NAME")|default("João Magalhães", True) -%}
{%- set email = config.conf("EMAIL")|default("joao@joao.me", True) -%}
{%- set github = config.conf("GITHUB")|default("joamag", True) -%}
{%- set resume = config.conf("RESUME")|default("resume.joao.me/compact", True) -%}
# {{ name }}

> Old-school software engineer building the new-school way: small teams and AI as leverage. Partner at Hive Solutions and Frontdoor, previously Co-founder and Chief Technology Officer at Platforme. Creator of Appier, Netius and Colony framework.

## Pages

- [About]({{ url_for('base.index', absolute = True) }}): Profile, contacts and links.
- [Experience]({{ url_for('base.experience', absolute = True) }}): Professional experience, role by role.
- [Blog]({{ url_for('base.blog', absolute = True) }}): Posts about software, open source and side projects.
- [Atom feed]({{ url_for('base.blog_atom', absolute = True) }}): Every blog post in full, newest first, narrowed to one topic with `?topic=`.
- [RSS feed]({{ url_for('base.blog_rss', absolute = True) }}): The same blog posts as an RSS feed.
- [Résumé](https://{{ resume }}): Detailed professional experience.

## Projects

- [Appier](https://github.com/hivesolutions/appier): WSGI and ASGI Python web framework, with batteries included.
- [Netius](https://github.com/hivesolutions/netius): Asynchronous networking library with everything imaginable.
- [Colony](https://github.com/hivesolutions/colony): OSGi inspired Python plugin based component framework.
- [Boytacean](https://github.com/joamag/boytacean): Fast and safe Game Boy emulator written in Rust.

## Contact

- Email: {{ email }}
- GitHub: https://github.com/{{ github }}
