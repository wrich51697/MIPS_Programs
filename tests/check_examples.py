"""Run coursework smoke checks with an independently installed MARS simulator.

Usage: python tests/check_examples.py --mars-classpath path/to/Mars.jar
The simulator is not bundled or downloaded by this script.
"""
import argparse
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mars-classpath', required=True)
    parser.add_argument('--java', default='java')
    args = parser.parse_args()
    base = [args.java, '-cp', args.mars_classpath, 'Mars', 'nc', 'ae1', 'se1']
    checked = 0
    for file in sorted(ROOT.glob('*.asm')):
        result = subprocess.run([*base, 'a', str(file)], capture_output=True, text=True, timeout=20)
        if result.returncode:
            raise AssertionError(f'{file.name}: assembly failed\n{result.stdout}\n{result.stderr}')
        checked += 1
    print(f'Assembled {checked} source files.')

    cases = [
        ('Calculates two numbers.asm', '8\n2\n', ['Product: 16', 'Quotient: 4', 'Sum: 10', 'Difference: 6']),
        ('Calculates two numbers.asm', '8\n0\n', ['undefined', 'Sum: 8']),
        ('Calculates two numbers.asm', '-2147483648\n-1\n', ['undefined']),
        ('Example 1 Multiply.asm', '8\n0.25\n', ['Answer: 2.0']),
        ('Example 2 Fibonacci Series.asm', '6\n', ['0,1,1,2,3,5,']),
        ('Example 2 Fibonacci Series.asm', '-1\n', ['Enter a term count from 0 through 46.']),
        ('Example 2 Fibonacci Series.asm', '47\n', ['Enter a term count from 0 through 46.']),
        ('Example 2 Fibonacci Series.asm', '46\n', ['1134903170,']),
        ('Example 3 odd or even.asm', '-3\n', ['odd']),
        ('Example 3 odd or even.asm', '0\n', ['even']),
        ('First conversion of a C program.asm', '', ['the answer is 8']),
        ('First conversion of a C program 1.asm', '', ['the answer is 8']),
        ('MIPS hello world.asm', '', ['Hello, world!']),
        ('multiply_by_4.asm', '7\n', ['Result: 28']),
        ('bitwise_and.asm', '', ['Result is: 0']),
        ('linear_function.asm', '', ['Result is: 26']),
        ('Sample code.asm', '8\n2\n1\n', ['Your final result is: 10']),
        ('Sample code.asm', '8\n2\n2\n', ['Your final result is: 6']),
        ('Sample code.asm', '8\n2\n3\n', ['Your final result is: 16']),
        ('Text segment.asm', '', []),
    ]
    for file, stdin, expected in cases:
        result = subprocess.run([*base, '2000000', str(ROOT / file)], input=stdin,
                                capture_output=True, text=True, timeout=20)
        if result.returncode or 'maximum step limit' in result.stdout.lower():
            raise AssertionError(f'{file}: execution failed\n{result.stdout}\n{result.stderr}')
        for fragment in expected:
            if fragment not in result.stdout:
                raise AssertionError(f'{file}: expected {fragment!r}\n{result.stdout}')
    print(f'Passed {len(cases)} execution checks (delayed branching disabled).')


if __name__ == '__main__':
    main()
