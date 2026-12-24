# CppReflectUI: where the watch's memory goes on an ESP32-S3

## Body
On 23 December the CppReflectUI watch kept about 1.3 MB in external RAM, most of it nine map tiles.

In C++ a declaration and its first value lead to a section of the object file, not to a memory. The build decides where that section lands. A small example shows the sections on the ESP32-S3 compiler, and the project's report shows the bytes. It counts no heap or stack.

CppReflectUI is written by Filip Sajdak, who runs wro.cpp. MIT, as is LVGL.

https://wrocpp.github.io/posts/cppreflectui-watch-memory-on-esp32s3/

## Hashtags
#cpp #embedded #esp32 #lvgl #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "const does not pick the memory, the build does" with a subtitle saying it was measured on a watch for the ESP32-S3, part by part. Citation footer: wro.cpp, 2027-01-05.

## Suggested post time
Tuesday 2027-01-05, 08:00 UTC
Reason: the morning slot on the publication day; episode 4 of the CppReflectUI series.
