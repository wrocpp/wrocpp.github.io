# A new GCC flag treats unextended classes as final

## Body
GCC trunk has a new flag, -fcomplete-class-hierarchy. It assumes a class is final when nothing derived from it is in view. In my test a shared library did derive from it, and the call returned 1 instead of 9 with no warning. Writing final yourself gets the same speed-up and is checked.

https://wrocpp.github.io/posts/gcc-trunk-complete-class-hierarchy/

## Hashtags
#cpp #gcc #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "One GCC flag, and a virtual call goes wrong" with a subtitle about a shared library override that never runs under a new GCC trunk flag. Citation footer: wro.cpp, 2027-01-02.

## Suggested post time
Saturday 2027-01-02, 08:00 UTC
Reason: the morning slot on the publication day; it is the only post of that day.
