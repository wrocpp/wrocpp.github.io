# Qt intends to make plain text the default for labels in 6.14

## Body
A Qt label looks at the string to decide whether it is text or markup. With a user name or a server message, the sender gets a say.

The Qt Company announced on 15 December that it intends to change the default to plain text in Qt 6.14. Qt 6.13 adds a warning when a component relies on detection. I read the 6.13 beta 1 sources: the warning needs a string that already looks like markup, so a test run with harmless names should stay quiet.

What you can do now: set PlainText on every component that shows a string you do not control, and escape the data where you keep your own markup.

The post also has a table of twelve December security advisories, with the first fix release each page names. download.qt.io did not list several of those releases on 24 December.

https://wrocpp.github.io/posts/qt-plaintext-default-rich-text/

## Hashtags
#cpp #qt #qml #security #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "Qt plans to stop guessing that text is HTML" with a subtitle about Qt 6.14, the 6.13 warning and auditing the code. Citation footer: wro.cpp, 2027-01-04.

## Suggested post time
Monday 2027-01-04, 08:00 UTC
Reason: the morning slot on the publication day.
