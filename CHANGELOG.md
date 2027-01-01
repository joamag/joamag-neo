# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

*

### Changed

*

### Fixed

*

## [1.16.1] - 2027-01-01

### Changed

* Line endings of the files normalized to LF

### Fixed

* Topics of the blog no longer animate or shift the page when hovered

## [1.16.0] - 2026-12-23

### Added

* Titles of the sections of a blog post now link to their own section, to share a link straight to it

## [1.15.1] - 2026-12-23

### Changed

* List of blog posts with larger titles, more space and the summary of each post at the end

## [1.15.0] - 2026-12-23

### Added

* Summary of each blog post shown in the list of posts and at the top of the post

### Changed

* Titles and texts of the blog now avoid leaving a lone word on their last line
* Post on the cost of hardware also listed under the RAMageddon topic, and with more on the second life of old consoles

### Fixed

* Title, date and topics of a blog post no longer under the menu on phones
* Icon of the website no longer blurry on high resolution screens

## [1.14.0] - 2026-12-23

### Added

* Pictures of the two NES demos in the post on the cost of hardware, credited to their authors

### Changed

* Post on the cost of hardware now titled "AI made my RAM expensive, but my hardware better", with an address to match, the old one leading to it
* Long titles of the blog posts now split into even lines

## [1.13.1] - 2026-12-23

### Changed

* Tables of the blog posts now as wide as their text

## [1.13.0] - 2026-12-23

### Added

* New blog post, "AI ate my RAM, but it made my hardware better"

### Changed

* Python 3.15 as the reference version of the code checks

### Fixed

* Tables of the blog posts now readable in dark mode
* Images of the blog posts now shown by every feed reader

## [1.12.1] - 2026-12-21

### Fixed

* Dated address of a blog post now gets a link preview of its own

## [1.12.0] - 2026-12-21

### Added

* Blog posts also served at an address with their date, the plain one kept as canonical

## [1.11.0] - 2026-12-21

### Added

* Atom and RSS feeds of the blog, also one per topic, found from every page

### Changed

* "The return of the maker" also listed under the AI topic
* Longer blog intro in three paragraphs, so its lines no longer end on a lone word on desktop

## [1.10.0] - 2026-12-21

### Added

* Blog list now shows the reading time of each post after its date

## [1.9.1] - 2026-12-21

### Changed

* Reworded personal summary on the home page, search results and link previews

## [1.9.0] - 2026-12-21

### Added

* Topics for blog posts, shown as hashtags that list every post on the same topic
* Post topics shared with search engines and link previews
* Rich link previews for blog posts, with their title, summary and a card image
* Post pages now show the author and the reading time next to the date

### Changed

* New punch line on the home page, set apart from the professional details
* Search results and social previews now open with the new punch line
* Tighter line spacing in blog posts, a little tighter still on phones
* Home page now mentions building in TypeScript and C, alongside Rust

## [1.8.0] - 2026-12-21

### Added

* First blog post, "The return of the maker"
* Support for multiple blog posts, each with its own address
* Unpublished posts, kept off the blog until they are ready

### Changed

* Blog no longer lists the placeholder posts
* Old post address now opens the latest post
* Post titles now shown in the browser tab
* Tests now also run on Python 3.15

## [1.7.0] - 2026-12-11

### Added

* Experience page listing every role, with the details shown on click

### Changed

* Bio now covers the partner roles at Hive Solutions and Frontdoor
* Company and email list no longer shown on the home page
* Social links moved to the footer as GitHub, LinkedIn and X icons
* Résumé links now open the one-page CV by default

### Fixed

* Copyright year in the footer now reaches 2026

## [1.6.0] - 2026-08-24

### Added

* Side menu can now be collapsed on mobile

### Changed

* Side menu now sits on a translucent background

### Fixed

* Content no longer shifts sideways when moving between pages

## [1.5.1] - 2026-08-24

### Changed

* More precise descriptions for the projects

## [1.5.0] - 2026-08-24

### Added

* Dedicated projects page, controlled by a feature flag
* Handle shown above the navigation menu

### Changed

* Blog page now opens with a short introduction
* Home page no longer lists the projects
* Fewer contact links on the home page

## [1.4.0] - 2026-08-24

### Added

* Structured data to improve search engine and AI discovery
* Bluesky, Keybase and résumé links in the contacts list
* Projects list featuring Appier, Netius, Colony and Boytacean
* Machine readable site summary for AI agents
* Apache License, Version 2.0

### Changed

* Code format to be compliant with [Black](https://github.com/psf/black)
* Analytics upgraded to Google Analytics 4, disabled unless configured
* Twitter links replaced by X
* Many more website details are now configurable
* Container image now based on the official Python image

### Fixed

* Outdated role description used in search results and social previews
* Contact subject line broken in some email clients
* Insecure and unsafe external links

## [1.3.3] - 2023-12-24

### Changed

* Removed reference to Amplemarket

## [1.3.2] - 2023-11-04

### Changed

* Small rebranding in punch line

## [1.3.1] - 2023-07-03

### Fixed

* Better config values

## [1.3.0] - 2023-06-27

### Added

* New UI
* Blog support, controlled by feature flag
* Feature control

## [1.2.0] - 2023-04-17

### Added

* Added Amplemarket experience

### Fixed

* Some of the profile outdated information

## [1.1.2] - 2022-11-19

### Fixed

* Some of the profile outdated information

## [1.1.1] - 2022-11-19

### Changed

* Better call to action

## [1.1.0] - 2022-11-19

### Changed

* More flexibility in page data configuration
* New call to action for opportunities

## [1.0.1] - 2022-11-19

### Fixed

* Restored old include model, avoiding loading issues

## [1.0.0] - 2022-11-11

### Added

* Better copyright support, allowing `COPYRIGHT` config values
