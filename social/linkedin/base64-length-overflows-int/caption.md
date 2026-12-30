# A base64 buffer size computed in int overflows at 1.6 GB

## Body
The size of a padded base64 buffer is 4 * ((len + 2) / 3) + 1. Written with int, it overflows from 1,610,612,734 input bytes. In my runs it then returned a negative number, and at the largest int a positive one about half of what is needed.

I compiled the formula with warnings on GCC 16.2, GCC trunk, Clang 22.1 and MSVC and saw none about the overflow. UBSan with -fsanitize=signed-integer-overflow named both failing operations, and no large buffer was needed to trigger it.

The occasion is CVE-2026-121481 in the OpenSSL advisory of 22 December, an overflow of this class in EVP_EncodeBlock. OpenSSL rates it Low, has identified no path for an attacker to trigger it, and schedules fixed releases for 26 January 2027.

In your own code, compute the size in std::size_t and report a result that does not fit.

https://wrocpp.github.io/posts/base64-length-overflows-int/

## Hashtags
#cpp #cpp26 #security #ubsan #openssl #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "This int buffer size goes negative at 1.6 GB" with a subtitle about the padded base64 length, silent warnings and UBSan. Citation footer: wro.cpp, 2026-12-31.

## Suggested post time
Thursday 2026-12-31, 08:00 UTC
Reason: the morning slot on the publication day; it is the only post of that day.
