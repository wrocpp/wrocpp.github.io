# GCC trunk warns when a marked length is stored in an int

## Body
A 64-bit length goes into an int and comes back as 16. GCC's development branch can now warn about this with no flags, if you mark the length type with a new attribute. It is not in a release yet, and unmarked types stay quiet. On GCC 16.2, -Wconversion flagged every implicit narrowing in my example.

https://wrocpp.github.io/posts/gcc-trunk-no-implicit-truncation/

## Hashtags
#cpp #gcc #cplusplus #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "Mark a length type and GCC trunk warns". Citation footer: wro.cpp, 2027-01-08.

## Suggested post time
Friday 2027-01-08, 08:00 UTC
Reason: the morning slot on the publication day.
