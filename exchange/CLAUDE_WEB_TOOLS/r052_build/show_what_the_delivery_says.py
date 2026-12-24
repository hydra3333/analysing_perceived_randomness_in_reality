"""R-052 stage 4, slice 6: what the owner sees, printed: the approval, a release, an install, a takeover, a copy.

What this file is for
    The delivery's messages are part of its design (paper B 6.4 and 9). This walks one invented DEV, QA and PROD
    through the commands' own functions, as the tests do, and prints the lines each says about DB. It changes nothing
    of the repository: everything is in a temporary folder.
Which part of the specification it carries out
    doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md (RAT-193), sections 6.2 to 6.4, 7 and 9.
Which of the project's own modules it uses
    test_research_db_delivery (tests/): its case, with its trees and its commands
What uses it
    Nothing: it is evidence.   Run from a_p_r_i_r_DEV with PYTHONPATH=src:src/methods:tests:deploy:DB/system:.
"""
import unittest

from test_research_db_delivery import PROJECT_LIST, CopyingDbFiles


def show(heading: str, said) -> None:
    """Print what a command said of DB, under a heading."""
    lines = said.split('\n') if isinstance(said, str) else said
    print(f'\n== {heading}')
    for line in lines:
        if any(word in line for word in ('DB', '***', 'database', 'Everything', 'replace:', 'owner', 'longer', 'new:',
                                         'software:', 'record', 'edited')) or line.startswith('    '):
            print('  | ' + line)


class Walk(CopyingDbFiles):
    """One walk through the commands."""

    def runTest(self):
        """Print each step."""
        dev = self.dev()
        for name in ('mine.sql', 'archived/old query.sql', 'passing.sql'):
            self.put(dev, name)
        listed = self.bytes_of(dev, PROJECT_LIST)
        (dev / 'DB' / PROJECT_LIST).write_bytes(listed + b'passing.sql\r\n')
        self.his_list(dev, 'mine.sql', 'archived/old query.sql')
        show('Make_Installable.bat DB', self.approve(dev))
        release = self.next_release(dev)
        qa = self.established(self.next_release(self.dev(name='bare')))
        self.last = release
        self.put(qa, 'mine.sql', 'a file already there\n')
        show('Install_Release.bat: a first install of the facility', self.install(release, qa, '--older'))
        prod = self.a_prod(dev)
        self.put(dev, 'system/db_build.py', '# a later one\r\n')
        (dev / 'DB' / PROJECT_LIST).write_bytes(listed)
        self.his_list(dev, 'mine.sql', 'passing.sql')
        show('Install_Release.bat: DB not approved, and a path passed to the owner', self.install(self.next_release(dev), qa))
        (prod / 'DB/mine.sql').unlink()
        self.put(prod, 'system/db_build.py', 'edited in PROD\n')
        show('Copy_From_Backup.bat ... software: a backup that is no whole clone',
             self.copied(self.zipped(prod), qa, 'software', '--older'))


if __name__ == '__main__':
    done = unittest.TextTestRunner(verbosity=0).run(Walk())
    print('\nWHAT THE OWNER SEES - END - ' + ('printed' if done.wasSuccessful() else 'FAILED'))
