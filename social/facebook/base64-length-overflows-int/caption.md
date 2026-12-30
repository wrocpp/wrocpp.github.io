# A base64 buffer size computed in int overflows at 1.6 GB

## Body
4 * ((len + 2) / 3) + 1 is the size of a padded base64 buffer. In int it overflows from 1,610,612,734 input bytes, and my warning runs on GCC, Clang and MSVC said nothing about it. UBSan reported it at run time. The post shows a std::size_t version and what the recent OpenSSL advisory says about an overflow of this class.

https://wrocpp.github.io/posts/base64-length-overflows-int/

## Hashtags
#cpp #cpp26 #security #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "This int buffer size goes negative at 1.6 GB" with a subtitle about the padded base64 length, silent warnings and UBSan. Citation footer: wro.cpp, 2026-12-31.

## Suggested post time
Thursday 2026-12-31, 08:00 UTC
Reason: the morning slot on the publication day; it is the only post of that day.
