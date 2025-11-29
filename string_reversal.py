import unittest

test_data = {
  "samuel": "leumas",
  "": "",
  None: None,
  "malayalam": "malayalam"
}

class TestSolution(unittest.TestCase):
  def setUp(self):
    self.test_data = test_data
    pass
  
  def test_reverse_cases(self):
    solution = Solution()
    for key in self.test_data.keys():
      self.assertEqual(solution.reverse_string((list(key) if key else key)), self.test_data[key])

  def tearDown(self):
    pass


class Solution():
  def reverse_string(self, arr: list):
    if not arr:
      return arr

    len_arr = len(arr)
    for i in range(len_arr//2):
      arr[i], arr[len_arr-i-1] = arr[len_arr-i-1], arr[i]

    return ''.join(arr)


