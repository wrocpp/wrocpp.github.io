# A C++26 structured binding pack crashes GCC's LTO writer

## Body
Three lines are enough: a struct, a function template with auto [...x] = t;, and one instantiation. Compiled with -std=c++26 -flto, GCC 16.1, GCC 16.2 and trunk of 28 November all stop with "internal compiler error: tree code 'decltype_type' is not supported in LTO streams". Without -flto the same file builds and runs.

It is GCC bug 123970, open since February. In a template, the variable that names the pack keeps a type only the C++ front end knows, and the LTO writer cannot stream it. The error points at the end of the file, not at the pack.

The post shows two rewrites that build with -flto: an index sequence with std::get (or std::apply) for tuple-like types, and reflection for plain structs. A pack in a consteval function is safe. You can also put -fno-lto after -flto for one file.

I hit it in lvgl26, which I write. There, rewriting the packs let LTO cover every file, and the Cortex-M4 test program took 30,356 B less flash than with LTO on the C files alone.

https://wrocpp.github.io/posts/structured-binding-pack-lto-crash/

## Hashtags
#cpp #cpp26 #gcc #lto #structuredbindings #embedded #wrocpp

## Alt-text
wro.cpp card with the magnet logo. Headline reads "Three lines of C++26 crash GCC under -flto" with a subtitle about a structured binding pack in a function template and an index sequence that avoids it. Citation footer: wro.cpp, 2026-12-04.

## Suggested post time
Friday 2026-12-04, 16:00 UTC
Reason: the second slot of the day, beside the 08:00 UTC tidy-agent episode.
