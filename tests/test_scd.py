import unittest
from datetime import date
from src.scd import build_versions,version_for

class SCDTest(unittest.TestCase):
    def test_boundary_and_noop(self):
        people=[dict(person_id=1,name="test",branch="A",plan="standart")]
        changes=[dict(person_id=1,branch="B",plan="premium",day=date(2026,6,1)),
                 dict(person_id=1,branch="B",plan="premium",day=date(2026,7,1))]
        rows,index,stats=build_versions(people,changes,{"A":1,"B":2},date(2026,1,1))
        self.assertEqual(len(rows),2)
        self.assertEqual(stats["unchanged_skipped"],1)
        self.assertEqual(version_for(index,1,date(2026,5,31)),1)
        self.assertEqual(version_for(index,1,date(2026,6,1)),2)

if __name__=="__main__": unittest.main()
