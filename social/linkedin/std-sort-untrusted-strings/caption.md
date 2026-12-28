# A crafted input makes std::sort read quadratically many bytes

## Body
std::sort bounds how many comparisons it makes. It does not bound what each one costs, and comparing two strings can read both to the end.

On GCC 16.2, 49 KB of strings in a crafted order made std::sort read 201 million bytes. The same strings shuffled needed 218 thousand. The trick is two equal long strings that the heapsort fallback compares again and again.

The slow-sort repository by tczajka reports about 4 hours for a 100 MB file with libstdc++, and over 8 hours with libc++. Those are the author's timings; we did not repeat them. Our programs count bytes on small inputs and show the growth.

The practical advice is short. If someone else chooses your keys, cap their length before you sort.

https://wrocpp.github.io/posts/std-sort-untrusted-strings/

## Hashtags
#cpp #security #algorithms #gcc #llvm #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "std::sort, quadratic on crafted strings" with a subtitle giving 201 million bytes against 218 thousand on GCC 16.2. Citation footer: wro.cpp, 2027-01-10.

## Suggested post time
Sunday 2027-01-10, 08:00 UTC
Reason: the morning slot on the publication day.
