"""PCF (R-062), step 5: how a run of random numbers is named and made, with a worked example over two blocks.

The name is a line of text. Its SHA-256, read as one whole number, starts NumPy's PCG64; 64 raw numbers for each repeat are one block, row
by row; each raw number loses its last 11 bits and is multiplied by 2^-53. A uses the first row, B's repeat r the row r. The example is
what the program's own test must give, to the last digit, with the same names: another answer means other random numbers.
Run from this folder:   python3 -B pcf_random_example.py"""
import hashlib
import json
from pathlib import Path

import numpy as np

SEEDS = Path(__file__).resolve().parents[2] / 'CLAUDE_WEB_TOOLS' / 'pcf_r062' / 'nist_seeds' / 'the_five_seeds.json'


def block(name: str, repeats: int) -> tuple:
    """(the SHA-256 of the name, the block's numbers: repeats x 64)."""
    digest = hashlib.sha256(name.encode('ascii'))
    raw = np.random.PCG64(int.from_bytes(digest.digest(), 'big')).random_raw(64 * repeats)
    return digest.hexdigest(), ((raw >> np.uint64(11)) * 2. ** -53).reshape(repeats, 64)


if __name__ == '__main__':
    pulse = json.loads(SEEDS.read_text())['seeds'][0]['outputValue']
    print(f'NumPy {np.__version__}. <pulse> is the output value of seed 1, all 128 characters: {pulse[:16]}...{pulse[-8:]}')
    for use, barrel in (('CATCH', 'MAIN'), ('ANY', 'POWERBALL')):
        for k in range(2):
            name = f'PCF|{use}|POWERBALL|{barrel}|1598|seed|{pulse}|block|{k}'
            digest, its = block(name, 10000)
            print(f"{name.replace(pulse, '<pulse>')}\n  SHA-256 {digest}")
            for row, whose in ((0, "A's run, and B's repeat 1"), (1, "B's repeat 2"), (9999, "B's repeat 10,000")):
                print(f'  {whose}: numbers {64 * k + 1}, {64 * k + 2} ... {64 * k + 64}: {its[row, 0]!r}, {its[row, 1]!r} ... '
                      f'{its[row, 63]!r}'.replace('np.float64(', '').replace(')', ''))
            alone = block(name, 1)[1]
            assert (alone[0] == its[0]).all() and (block(name, 1000)[1] == its[:1000]).all()
    name = 'PCF|TIE|POWERBALL|MAIN|1598|block|0'
    digest, its = block(name, 1)
    print(f'{name}\n  SHA-256 {digest}\n  the tie order begins with numbers '
          f"{' '.join(str(one + 1) for one in np.argsort(its[0, :35], kind='stable')[:7])}: the seven smallest of its first 35 "
          'random numbers')
    print('The first row is the same whether 1, 1,000 or 10,000 rows are made: yes, in each block above.')
