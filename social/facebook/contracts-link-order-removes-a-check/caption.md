# Link order can remove an enforced contract

## Body
Two files include one inline function with a precondition. One is built to enforce it, the other to ignore it. On GCC 16.2 the linker keeps one copy, so swapping the two object files turns an abort into exit 0. It takes a call that is not inlined. Building the whole program with one semantic avoids it.

https://wrocpp.github.io/posts/contracts-link-order-removes-a-check/

## Hashtags
#cpp #cpp26 #contracts #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "Swap two object files, lose a contract check" with a subtitle about one inline function, GCC 16.2 and the link order. Citation footer: wro.cpp, 2026-12-30.

## Suggested post time
Wednesday 2026-12-30, 08:00 UTC
Reason: the morning slot on the publication day; it is the only post of that day.
