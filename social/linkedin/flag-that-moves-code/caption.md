# A flag that moved a loop erased a 1.7x gap between two designs

## Body
One assembler flag erased a 1.7x gap between two builds of a benchmark. It changed no source line.

Herik Lima asked on LinkedIn whether anyone got a big speedup from compiler flags alone. I have a case, but it is not a speedup. In a Qt model benchmark on an x86-64 runner, one design drained a hash model 1.73 times slower than another at 100,000 entries (16.1 against 9.3 microseconds). Both designs ran the same scan loop.

Building both with -Wa,-mbranches-within-32B-boundaries made them equal at 8.2 microseconds per removal. Building both with -falign-loops=64 made them equal too, but slow, at 15.1. Moving the loop moved the cost, so the gap was code placement, not either design.

I could not find the mechanism. The runner's CPU was an AMD EPYC, so this is not the Intel jump-conditional-code erratum by name, and hardware counters were not available in its VM. I also did not rerun the numbers for the post. The post shows how to check what the flag does to a loop on Compiler Explorer, and I would not ship that flag to fix a benchmark.

https://wrocpp.github.io/posts/flag-that-moves-code/

## Hashtags
#cpp #gcc #performance #compilers #benchmarking #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "A flag moved a loop and erased a 1.7x gap" with a subtitle about a Qt model benchmark on x86-64 where padding both builds made them equal at 8.2 microseconds. Citation footer: wro.cpp, 2026-12-14.

## Suggested post time
Monday 2026-12-14, 08:00 UTC
Reason: the regular morning slot. The CppReflectUI episode takes 16:00 UTC the same day.
