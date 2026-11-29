# At -Os, an options struct links every setter

## Body
A program that sets one property through an options struct can link every setter of the widget.

The demo has a dial with six optional members and an apply function that tests each one at run time. Which members the caller wrote is data, so every branch names its setter, and the linker keeps all six. A template that takes the member names as template arguments, set<&dial_options::value>(w, v), names one setter and links one.

I linked both on ARM GCC 16.2 for a Cortex-M4. At -Os the struct form kept 6 of 6 setters, the named form 1. At -O2 GCC inlined the small apply function and folded the branches, so both kept 1. Measure with the options you ship.

In lvgl26, my C++26 layer over LVGL, the same change to one line was 34,024 B of flash and 3,600 B of RAM on the Cortex-M4 slice. Most of that was contract checks that came with the setters. With the contract settings lvgl26 ships now, the struct form still costs 15,392 B of flash.

The post has both forms on Compiler Explorer, the link table and the lvgl26 numbers. lvgl26 is written by Filip Sajdak, who runs this blog.

https://wrocpp.github.io/posts/options-struct-links-every-setter/

## Hashtags
#cpp #cpp26 #embedded #apidesign #microcontrollers #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "At -Os, one option set links six setters" with a subtitle about an options struct on ARM GCC 16.2 at -Os and 34,024 B of flash in lvgl26. Citation footer: wro.cpp, 2026-12-16.

## Suggested post time
Wednesday 2026-12-16, 16:00 UTC
Reason: the second slot of the day, beside the 08:00 UTC constexpr assembler post.
