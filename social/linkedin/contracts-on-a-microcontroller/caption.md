# What a C++26 contract check costs on a microcontroller

## Body
With GCC 16.2 and the default enforce semantic, every contract check keeps a 20-byte violation record and a 16-byte source location in .data. On a microcontroller that is RAM. The record points at the full function name, template arguments included, which sits in flash.

In the Cortex-M4 test program of lvgl26, 112 checks cost 22,784 B of flash and 4,032 B of RAM. 98 of those records came from one function template, because a check in a template gets a record for each instantiation. Moving the check into a plain function leaves one.

quick_enforce keeps no record, but its call of std::terminate links libstdc++'s exception run-time (about 10 KB) even under -fno-exceptions. A linker defsym that maps std::terminate to newlib's abort removes it. That is outside the standard, so it belongs in a bare-metal toolchain file. After the fixes the checks stay on for 364 B of flash and no RAM.

The post has three assembly views on Compiler Explorer (ARM GCC 16.2) and a local link table. lvgl26 is my own project.

https://wrocpp.github.io/posts/contracts-on-a-microcontroller/

## Hashtags
#cpp #cpp26 #contracts #embedded #gcc #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "A contract check in GCC 16.2 takes 36 bytes of RAM" with a subtitle about GCC 16.2 with enforce on a Cortex-M4, and quick_enforce with terminate mapped to abort keeping no record. Citation footer: wro.cpp, 2026-12-13.

## Suggested post time
Sunday 2026-12-13, 16:00 UTC
Reason: the second slot of the day, beside the 08:00 UTC RAII ffmpeg post.
