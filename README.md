# CMSE 495 Spring 2027 Course Website

This repository contains the source for the CMSE 495 Experiential Learning in
Data Science course website for Spring 2027. It was generated from the
[CMSE course website template](https://github.com/msu-cmse-courses/cmse_course_template)
and uses its calendar-driven schedule workflow to generate the published site.

Visit the course website at
[msu-cmse-courses.github.io/cmse495-SS27](https://msu-cmse-courses.github.io/cmse495-SS27/).

## Reviewing schedule pages

To mark all Markdown files in `Schedule/` unpublished, preview the changes with
`python scripts/Unpublish_all.py --verbose`, then run
`python scripts/Unpublish_all.py --apply`. The script adds `published: false`
to front matter where needed. As you review each page, change the flag to
`published: true`.

Run `make schedule-spring` after changing publication flags to regenerate the
schedule and calendar data; this also updates schedule page dates from the
semester calendar. Unpublished items can still appear by title in the schedule,
but without links. Changes take effect on the website after it is rebuilt and
deployed.
