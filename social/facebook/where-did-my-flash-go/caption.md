# Where did my flash go? Finding 36 KB in a C++ firmware

## Body
A C++ GUI screen on a Cortex-M4 took 39,252 bytes more flash than the same screen in C. Seven steps with binutils and four small scripts found why: function names from contract checks, and one template that linked every setter of a widget. After six fixes the gap is 2,528 bytes. The post shows each command and what it printed, and the scripts come with a sample firmware you can try without an ARM toolchain.

https://wrocpp.github.io/posts/where-did-my-flash-go/

## Hashtags
#cpp #embedded #firmware #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "Seven steps found 36 KB of flash" with a subtitle about a C++ GUI program on a Cortex-M4 that was 39,252 B larger than C and is now 2,528 B larger. Citation footer: wro.cpp, 2026-12-20.

## Suggested post time
Sunday 2026-12-20, 16:00 UTC
Reason: the second slot of the day, beside the 08:00 UTC from_chars short, after the 13 and 16 December posts it links.
