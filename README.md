# MIPS Assembly Coursework

Course exercises and experiments retained by William Richmond from SDEV-310-40. This repository shows practice with registers, integer/floating-point arithmetic, branches, loops, memory, syscall I/O, and function calls. It is not a computing architecture implementation or a performance benchmark.

## Attribution and status

These are historical coursework materials, including files named as examples or sample code. Their presence does not establish that every exercise was independently designed from scratch. Original comments are preserved; exact instructor/example provenance still needs confirmation before broader reuse. See LICENSE, subject to any third-party rights.

Portfolio maintenance fixes a multiplication input-register error, value/address confusion in a function exercise, missing exit syscalls, string termination, and selected input boundaries. It also gives three experiment files descriptive names. The Fibonacci example uses an **iterative loop**, not recursion.

## Exercise index

| File | Purpose / sample check |
|---|---|
| `Calculates two numbers.asm` | Two-integer arithmetic; 8 and 2 give product 16, quotient 4, sum 10, difference 6. Zero/overflow division is reported as undefined. |
| `Example 1 Multiply.asm` | Floating-point multiplication; 8 and 0.25 give 2.0. |
| `Example 2 Fibonacci Series.asm` | First N terms, starting at 0; supports counts 0–46 within displayed signed 32-bit values. |
| `Example 3 odd or even.asm` | Parity using bitwise AND; check -3, 0, and 4. |
| `First conversion of a C program.asm` | Value-based addition function; prints 8. |
| `First conversion of a C program 1.asm` | Alternative register implementation of the same function; prints 8. |
| `First conversion of a C program.txt` | Historical C source/reference. |
| `MIPS hello world.asm` | Concatenate two strings; prints Hello, world! |
| `multiply_by_4.asm` | Shift-left arithmetic; 7 gives 28. |
| `bitwise_and.asm` | Register bitwise AND; 5 AND 10 gives 0. |
| `linear_function.asm` | Function call with saved registers; computes 3×7+5 = 26. |
| `Sample code.asm` | Historical arithmetic menu example; options 1, 2, 3 select add, subtract, multiply. |
| `SDEV-310-40 week6.asm` | Character-by-character string output with a busy-wait loop; the delay is not a reliable time measurement. |
| `Text segment.asm` | Arithmetic register-inspection exercise with no printed output. |

## Running and checking

Use a teaching simulator such as [MARS](https://github.com/dpetersanderson/MARS). Load **one file at a time**, assemble it, then run it with delayed branching disabled (the original exercises assume this setting). These simulator syscalls are not native operating-system APIs. Support in other simulators has not been verified.

Use small inputs: general signed overflow handling is not implemented across all arithmetic exercises. The shift and low-word multiplication examples can discard high bits. Floating-point exercises use single precision. No hardware timing or production-readiness claims are made.

The exercise index provides sample checks. With Python and an independently installed MARS available, run:

```sh
python tests/check_examples.py --mars-classpath path/to/Mars.jar
```

The script assembles every source file and executes 20 smoke cases. It leaves the busy-wait example at assembly-only verification. Pass `--java` to select a Java executable. The simulator itself is not bundled. These checks cover selected cases, not exhaustive instruction or overflow correctness.

William Richmond — [portfolio](https://www.wbr.it.com/).
