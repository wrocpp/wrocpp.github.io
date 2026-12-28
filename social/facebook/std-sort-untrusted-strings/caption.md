# A crafted input makes std::sort read quadratically many bytes

## Body
std::sort limits the number of comparisons, not their cost. On GCC 16.2, 49 KB of crafted strings made it read 201 million bytes, against 218 thousand for the same strings shuffled. The slow-sort repository reports hours for 100 MB files. If others choose your keys, cap their length.

https://wrocpp.github.io/posts/std-sort-untrusted-strings/

## Hashtags
#cpp #security #algorithms #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "std::sort, quadratic on crafted strings" with a subtitle giving 201 million bytes against 218 thousand on GCC 16.2. Citation footer: wro.cpp, 2027-01-10.

## Suggested post time
Sunday 2027-01-10, 08:00 UTC
Reason: the morning slot on the publication day.
