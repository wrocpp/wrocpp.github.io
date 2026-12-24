# CppReflectUI: where the watch's memory goes on an ESP32-S3

## Body
The CppReflectUI watch keeps about 1.3 MB in external RAM, most of it nine map tiles.

A const or constinit in C++ picks a section of the object file, not a memory. The build decides where that section lands. A small example shows the sections on the ESP32-S3 compiler, and the project's report shows the bytes. It counts no heap or stack.

CppReflectUI is written by Filip Sajdak, who runs wro.cpp. MIT, as is LVGL.

https://wrocpp.github.io/posts/cppreflectui-watch-memory-on-esp32s3/

## Hashtags
#cpp #embedded #esp32 #lvgl #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "This watch keeps 1.3 MB in external RAM" with a subtitle saying it is mostly map tiles, and that the build picks the memory. Citation footer: wro.cpp, 2027-01-05.

## Suggested post time
Tuesday 2027-01-05, 08:00 UTC
Reason: the morning slot on the publication day; episode 4 of the CppReflectUI series.
