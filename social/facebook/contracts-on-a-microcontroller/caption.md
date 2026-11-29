# What a C++26 contract check costs on a microcontroller

## Body
With GCC 16.2 and enforce, each C++26 contract check keeps a 36-byte record in RAM and its full function name in flash. In lvgl26's Cortex-M4 program, 112 checks cost 22,784 B of flash and 4,032 B of RAM. The post shows why a check in a template multiplies, why quick_enforce still links the exception run-time, and how the shipped build keeps the checks on for 364 B and no RAM.

https://wrocpp.github.io/posts/contracts-on-a-microcontroller/

## Hashtags
#cpp #cpp26 #contracts #embedded #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "A contract check in GCC 16.2 takes 36 bytes of RAM" with a subtitle about GCC 16.2 with enforce on a Cortex-M4, and quick_enforce with terminate mapped to abort keeping no record. Citation footer: wro.cpp, 2026-12-13.

## Suggested post time
Sunday 2026-12-13, 16:00 UTC
Reason: the second slot of the day, beside the 08:00 UTC RAII ffmpeg post.
