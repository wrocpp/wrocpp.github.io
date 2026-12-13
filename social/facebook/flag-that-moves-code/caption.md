# A flag that moved a loop erased a 1.7x gap between two designs

## Body
One assembler flag made two builds of the same benchmark run at the same speed, and showed that a 1.7x gap between two designs was never about the designs.

In a Qt model benchmark on x86-64, one design was 1.73 times slower than the other. Both ran the same loop. Padding the code with -Wa,-mbranches-within-32B-boundaries made them equal at 8.2 microseconds. Aligning loops to 64 bytes made them equal too, but slower, at 15.1. The loop's position decided the result.

I could not name the hardware reason, and I did not rerun the numbers for the post. It also shows how to see what the flag does to a loop, and I would not ship the flag to fix a benchmark.

https://wrocpp.github.io/posts/flag-that-moves-code/

## Hashtags
#cpp #gcc #performance #compilers #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "A flag moved a loop and erased a 1.7x gap" with a subtitle about a Qt model benchmark where padding both builds made them equal at 8.2 microseconds. Citation footer: wro.cpp, 2026-12-14.

## Suggested post time
Monday 2026-12-14, 08:00 UTC
Reason: the regular morning slot.
