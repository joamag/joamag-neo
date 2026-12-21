# João Magalhães (Neo) Website

The new website for João Magalhães.

## Features

* Built on top of [Appier](https://github.com/hivesolutions/appier)
* Cool and typographic based UI
* Blog support out of the box, with Atom and RSS feeds
* Easy to maintain and evolve

## Configuration

| Name             | Type   | Default                                                                        | Description                                                    |
| ---------------- | ------ | ------------------------------------------------------------------------------ | -------------------------------------------------------------- |
| **FEATURES**     | `list` | `["about", "experience", "blog", "projects", "resume"]`                        | The features that are enabled for the website.                 |
| **NAME**         | `str`  | `João Magalhães`                                                               | The name of the owner of the website.                          |
| **HANDLE**       | `str`  | `joamag`                                                                       | The handle shown above the navigation menu.                    |
| **EMAIL**        | `str`  | `joao@joao.me`                                                                 | The email used for the contact links.                          |
| **GITHUB**       | `str`  | `joamag`                                                                       | The GitHub handle.                                             |
| **GITLAB**       | `str`  | `joamag`                                                                       | The GitLab handle.                                             |
| **LINKEDIN**     | `str`  | `joamag`                                                                       | The LinkedIn handle.                                           |
| **TWITTER**      | `str`  | `joamag`                                                                       | The X handle.                                                  |
| **BLUESKY**      | `str`  | `joamag.bsky.social`                                                           | The Bluesky handle.                                            |
| **KEYBASE**      | `str`  | `joamag`                                                                       | The Keybase handle.                                            |
| **RESUME**       | `str`  | `resume.joao.me/compact`                                                       | The address of the résumé linked from the website.             |
| **JOB_TITLE**    | `str`  | `Partner`                                                                      | The job title used in the structured data.                     |
| **COMPANY**      | `str`  | `Hive Solutions`                                                               | The company used in the structured data.                       |
| **COMPANY_URL**  | `str`  | `https://www.hive.pt`                                                          | The company URL used in the structured data.                   |
| **KNOWS_ABOUT**  | `list` | `["Python", "Rust", "Web Frameworks", "Software Architecture", "Open Source"]` | The areas of expertise used in the structured data.            |
| **ANALYTICS_ID** | `str`  | `None`                                                                         | The Google Analytics measurement ID, unset disables analytics. |
