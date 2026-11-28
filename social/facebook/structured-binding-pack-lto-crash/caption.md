# A C++26 structured binding pack crashes GCC's LTO writer

## Body
Three lines of C++26 crash GCC when you add -flto: a structured binding pack, auto [...x] = t;, in a function template. GCC 16.1, 16.2 and trunk all stop with an internal compiler error, and the error points at the end of the file. It is GCC bug 123970. The post shows two rewrites through an index sequence that build with -flto, and the per-file -fno-lto escape.

https://wrocpp.github.io/posts/structured-binding-pack-lto-crash/

## Hashtags
#cpp #cpp26 #gcc #lto #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "Three lines of C++26 crash GCC under -flto" with a subtitle about a structured binding pack in a function template and an index sequence that avoids it. Citation footer: wro.cpp, 2026-12-04.

## Suggested post time
Friday 2026-12-04, 16:00 UTC
Reason: the second slot of the day, beside the 08:00 UTC tidy-agent episode.
