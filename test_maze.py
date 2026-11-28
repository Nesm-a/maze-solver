import unittest
from maze import parse, bfs, astar

OPEN = "S  \n###\n  E"
SIMPLE = "#####\n#S E#\n#####"

class T(unittest.TestCase):
    def test_simple(self):
        g, s, e = parse(SIMPLE)
        self.assertEqual(len(bfs(g, s, e)), 3)
        self.assertEqual(len(astar(g, s, e)), 3)
    def test_blocked(self):
        g, s, e = parse(OPEN)
        self.assertIsNone(bfs(g, s, e))
    def test_same_length(self):
        g, s, e = parse(open("sample.txt").read())
        self.assertEqual(len(bfs(g, s, e)), len(astar(g, s, e)))
if __name__ == "__main__": unittest.main()
