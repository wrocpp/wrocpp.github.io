# A vector does not promise a destruction order

## Body
I let a std::vector of three objects go out of scope. With libstdc++ and MSVC they were destroyed 1, 2, 3. With libc++ they were destroyed 3, 2, 1. The C++ draft says every element is destroyed and gives no order.

Cleanup that nests has to run last-in first-out. A V8 commit that fixes a critical JSON.parse flaw in Node.js 26 moves such a std::vector into a class whose destructor pops it from the back. If you run Node.js 26, upgrade to 26.15.1.

What you can do in your own code: put the vector inside a class and call pop_back until it is empty. In my runs all three libraries then closed in the same order.

https://wrocpp.github.io/posts/vector-element-destruction-order/

## Hashtags
#cpp #cpp26 #raii #nodejs #security #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "Your vector may destroy guards oldest first" with a subtitle giving the orders 1 2 3 and 3 2 1 by standard library. Citation footer: wro.cpp, 2027-01-06.

## Suggested post time
Wednesday 2027-01-06, 08:00 UTC
Reason: the morning slot on the publication day; it is the only post of that day.
