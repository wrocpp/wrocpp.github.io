# Where did my flash go? Finding 36 KB in a C++ firmware

## Body
The C++ version of a small GUI screen took 283,724 bytes of flash on a Cortex-M4. The same screen in plain LVGL C took 244,472. This post is the method that found the 39,252 extra bytes, one step and one command at a time.

Sizes per object came first. One object held a 17 KB string pool of function names, left there by contract checks. The link map, summed by object, showed my code pulling 4 KB more of LVGL than the fixed build links. nm sorted by size named the function: a 6,298-byte template that tested every member of an options struct at run time and so linked every setter.

A call graph predicted 255 of the 262 symbols that the fix removed. The build with that one change removed 34,024 bytes, because records and names are not code and no call graph sees them. So the rule I kept: estimate to find, build to measure.

After six fixes the gap is 2,528 bytes, 2,304 with full LTO (0.99 %). lvgl26 matches C on flash; it does not beat it. It uses less heap per widget, and its task frame costs 92 bytes more than C's timer.

The four scripts, a 392-byte sample firmware and their tests are in the examples repository, and they run without an ARM toolchain. lvgl26 is written by Filip Sajdak, who runs wro.cpp.

https://wrocpp.github.io/posts/where-did-my-flash-go/

## Hashtags
#cpp #cpp26 #embedded #firmware #binutils #lvgl #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "Seven steps found 36 KB of flash" with a subtitle about a C++ GUI program on a Cortex-M4 that was 39,252 B larger than C and is now 2,528 B larger. Citation footer: wro.cpp, 2026-12-20.

## Suggested post time
Sunday 2026-12-20, 16:00 UTC
Reason: the second slot of the day, beside the 08:00 UTC from_chars short, after the 13 and 16 December posts it links.
