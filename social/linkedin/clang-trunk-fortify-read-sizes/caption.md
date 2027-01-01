# Clang trunk checks the size you pass to read()

## Body
Ask read() for 20 bytes into a 10-byte buffer, and Clang trunk now warns. It needs no flag.

A commit of 23 December adds nine unistd calls to -Wfortify-source, among them read, write, readlink and getcwd. In my runs Clang 23.1.8 was silent on all nine. GCC 16.2 already warned on eight, everything but getcwd.

GCC is also ahead elsewhere. I wrote six overflows that go through a pointer, a container or a parameter. Clang trunk reports none of them. GCC 16.2 reports four at -O2, and all six with -fno-ipa-icf added.

And no compiler warns when the count arrives at run time. My program read 20 bytes into 10 and exited 0. AddressSanitizer stopped it.

The habit that helps: pass a span, and take the size from it.

https://wrocpp.github.io/posts/clang-trunk-fortify-read-sizes/

## Hashtags
#cpp #clang #gcc #safety #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "20 bytes into 10: Clang trunk now warns" with a subtitle about compile-time and run-time sizes. Citation footer: wro.cpp, 2027-01-03.

## Suggested post time
Sunday 2027-01-03, 08:00 UTC
Reason: the morning slot on the publication day; it is the only post of that day.
