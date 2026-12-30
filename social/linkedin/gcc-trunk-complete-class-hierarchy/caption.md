# A new GCC flag treats unextended classes as final

## Body
A shared library derives from my class and overrides one method. With one new GCC flag, the program runs the base method instead.

The flag is -fcomplete-class-hierarchy, on GCC trunk. With -fwhole-program or -flto it lets the optimizer treat a class as final when it sees nothing derived from it. In my two-file test the call returned 1 where 9 was correct, exited 0 and printed no warning.

The manual names plug-ins as the risk. A shared library linked at build time did the same, and so did a static library built without LTO.

Writing final on the class gives the same code, and the compiler rejects a later derived class.

https://wrocpp.github.io/posts/gcc-trunk-complete-class-hierarchy/

## Hashtags
#cpp #gcc #optimization #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "One GCC flag, and a virtual call goes wrong" with a subtitle about a shared library override that never runs under a new GCC trunk flag. Citation footer: wro.cpp, 2027-01-02.

## Suggested post time
Saturday 2027-01-02, 08:00 UTC
Reason: the morning slot on the publication day; it is the only post of that day.
