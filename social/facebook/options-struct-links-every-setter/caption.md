# At -Os, an options struct links every setter

## Body
Set one property through an options struct, and the linker can keep every setter of the widget. On ARM GCC 16.2 at -Os a demo dial kept 6 of 6 setters; naming the member as a template argument kept 1. At -O2 both kept 1. In lvgl26, my C++26 layer over LVGL, the change was 34,024 B of flash. lvgl26 is written by Filip Sajdak, who runs this blog.

https://wrocpp.github.io/posts/options-struct-links-every-setter/

## Hashtags
#cpp #cpp26 #embedded #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "At -Os, one option set links six setters" with a subtitle about an options struct on ARM GCC 16.2 at -Os and 34,024 B of flash in lvgl26. Citation footer: wro.cpp, 2026-12-16.

## Suggested post time
Wednesday 2026-12-16, 16:00 UTC
Reason: the second slot of the day, beside the 08:00 UTC constexpr assembler post.
