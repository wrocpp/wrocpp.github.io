# CppReflectUI: where the watch's memory goes on an ESP32-S3

## Body
The CppReflectUI watch puts 2,307,913 bytes in flash, 196,316 in the chip's own RAM and 1,308,352 in external RAM. The project's nightly build measured that on 23 December 2026.

In C++, a static object's declaration and its first value decide which section of the object file it gets. const, constexpr and constinit do not choose a memory. The build does that: a linker file sends the nine map tiles to external RAM, and their declaration stays as it is on a desktop.

One trap: a const value that is known only at run time takes RAM. constinit refuses it.

The post has a one-file example to read on Compiler Explorer with the ESP32-S3 compiler, the table by part, and what the report does not count. It counts no heap and no stack, and nothing automated runs the watch on the board.

CppReflectUI is written by Filip Sajdak, who runs wro.cpp. MIT, as is LVGL: no fee per developer seat, no royalty per device.

https://wrocpp.github.io/posts/cppreflectui-watch-memory-on-esp32s3/

## Hashtags
#cpp #cpp26 #embedded #esp32 #lvgl #constinit #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "const does not pick the memory, the build does" with a subtitle saying it was measured on a watch for the ESP32-S3, part by part. Citation footer: wro.cpp, 2027-01-05.

## Suggested post time
Tuesday 2027-01-05, 08:00 UTC
Reason: the morning slot on the publication day; episode 4 of the CppReflectUI series.
