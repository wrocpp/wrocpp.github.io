# Link order can remove an enforced contract

## Body
I linked the same two object files twice and changed only their order. One program stopped on a bad value. The other printed it and exited 0.

The two files include one inline function with a precondition. One is built with the enforce semantic, the other with ignore. The linker keeps one compiled copy of the function, and in my runs on GCC 16.2 and GCC trunk it was the copy from the first object. It happens when the call is not inlined, which is usual in a Debug build.

The C++26 draft allows this. A WG21 paper from December, P4502R0, proposes a fix, and it is not adopted.

What you can do today: build the whole program with one semantic, and check compile_commands.json for a mix. GCC's -fcontracts-client-check=pre adds the check at a file's own call sites. It held for a direct call in my example, and failed when the call went through a second inline function.

https://wrocpp.github.io/posts/contracts-link-order-removes-a-check/

## Hashtags
#cpp #cpp26 #contracts #gcc #linker #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "Swap two object files, lose a contract check" with a subtitle about one inline function, GCC 16.2 and the link order. Citation footer: wro.cpp, 2026-12-30.

## Suggested post time
Wednesday 2026-12-30, 08:00 UTC
Reason: the morning slot on the publication day; it is the only post of that day.
