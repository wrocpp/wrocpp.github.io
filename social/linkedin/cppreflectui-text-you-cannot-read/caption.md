# CppReflectUI: a text you cannot read is a compile error

## Body
White text on LVGL's default blue, #2196f3, has a contrast of 3.1 to 1. WCAG 2.2 asks 4.5 to 1.

A screen written as a C++26 constant can be checked for this while it compiles. CppReflectUI walks the tree of widgets with the theme, look and styles that LVGL will apply, carries the ground and the text colour down, and stops the build on a faint pair. The message names both colours. A label over a picture is an error too, until the code says what lies under it.

An early version of the check failed 20 example files of the project itself. In 14 the only cause was that blue button.

The post has the message, the walk, a one-file model you can run on Compiler Explorer, the compile cost, and the list of what the check does not see. It checks contrast only, and it is on main, not yet released.

CppReflectUI is written by Filip Sajdak, who runs wro.cpp. MIT, as is LVGL: no fee per developer seat, no royalty per device.

https://wrocpp.github.io/posts/cppreflectui-text-you-cannot-read/

## Hashtags
#cpp #cpp26 #lvgl #embedded #ui #consteval #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "White on LVGL's blue is 3.1 to 1" with a subtitle saying a C++26 compiler can walk a screen's widgets and stop the build on a text that faint. Citation footer: wro.cpp, 2026-12-29.

## Suggested post time
Tuesday 2026-12-29, 08:00 UTC
Reason: the morning slot on the publication day; episode 3 of the CppReflectUI series.
