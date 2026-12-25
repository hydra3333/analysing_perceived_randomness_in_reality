import sys, json, unittest
sys.argv=['x']
import test_research_db_build as t
orig=t.build
def b(tree,*w):
    r=orig(tree,*w); print('BUILD', r[0], [l for l in r[1].split('\n') if 'TOY_LONG' in l or 'not accepted' in l or 'missing or unclear' in l][:3], file=sys.stderr); return r
t.build=b
unittest.main(module=t, argv=['x','ABuild.test_a_list_file_with_no_complete_line_is_never_passed_over_as_not_due_yet'])
