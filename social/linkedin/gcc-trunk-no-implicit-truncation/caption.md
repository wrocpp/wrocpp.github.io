# GCC trunk warns when a marked length is stored in an int

## Body
A cached length of 4294967312 bytes, written through an int pointer, comes back as 16.

GCC's development branch has a new type attribute, no_implicit_truncation. Mark a 64-bit length type with it, and trunk warns on the narrowing assignment with no warning flags. The branch is GCC 17 in development, not a release.

The limits I found on the 23 December snapshot: an unmarked long stays quiet, and the warning is lost when the value passes through auto or a function template.

OpenSSL's advisory of 1 December has a length truncated to int (CVE-2026-120667). Its field is a plain long, so the attribute alone would not have changed anything there.

On GCC 16.2 today, -Wconversion flagged all four implicit narrowings in my example. -Wall -Wextra flagged none of them. Check the range with std::in_range before you cast.

https://wrocpp.github.io/posts/gcc-trunk-no-implicit-truncation/

## Hashtags
#cpp #gcc #cplusplus #security #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "Mark a length type and GCC trunk warns" with a subtitle about the new attribute, unmarked types and -Wconversion on GCC 16.2. Citation footer: wro.cpp, 2027-01-08.

## Suggested post time
Friday 2027-01-08, 08:00 UTC
Reason: the morning slot on the publication day.
