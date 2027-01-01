# Clang trunk checks the size you pass to read()

## Body
Ask read() for 20 bytes into a 10-byte buffer, and Clang trunk now warns. GCC 16.2 already did, though not for getcwd. When the count is only known at run time, none of the compilers I tried says a word. Take the size from the buffer you pass.

https://wrocpp.github.io/posts/clang-trunk-fortify-read-sizes/

## Hashtags
#cpp #clang #gcc #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "20 bytes into 10: Clang trunk now warns" with a subtitle about compile-time and run-time sizes. Citation footer: wro.cpp, 2027-01-03.

## Suggested post time
Sunday 2027-01-03, 08:00 UTC
Reason: the morning slot on the publication day; it is the only post of that day.
