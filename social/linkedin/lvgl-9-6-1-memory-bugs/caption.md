# LVGL 9.6.1 fixes four memory advisories

## Body
If your device draws its screen with LVGL, check which version it builds. 9.6.1 fixes four security advisories, and older minor releases get no patch of their own.

The four are in the GIF decoder, the indexed .bin image loader, the binary font loader and reads from files held in memory. Three need a configuration option that is off in LVGL's template. The font loader matters if you load font files at run time.

A pinned commit needs more than a version check. The post lists ten fix commits for the 9.6 release branch and ten for master, with a git loop that prints the missing ones.

One of the bugs is a single character, > where >= was needed. A reduced model of it runs on Compiler Explorer under AddressSanitizer.

https://wrocpp.github.io/posts/lvgl-9-6-1-memory-bugs/

## Hashtags
#cpp #lvgl #embedded #security #addresssanitizer #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "LVGL 9.6.1 fixes four memory advisories" with a subtitle naming the four affected parts and the options three of them need. Citation footer: wro.cpp, 2027-01-07.

## Suggested post time
Thursday 2027-01-07, 08:00 UTC
Reason: the morning slot on the publication day.
