import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOL = ROOT / "solutions"


def load(rel: str, class_name: str = "Solution"):
    path = SOL / rel
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[path.stem] = mod
    spec.loader.exec_module(mod)
    return getattr(mod, class_name)()


def test_two_sum():
    s = load("01-arrays-hashing/0001-two-sum.py")
    assert s.twoSum([2, 7, 11, 15], 9) == [0, 1]


def test_contains_duplicate():
    s = load("01-arrays-hashing/0217-contains-duplicate.py")
    assert s.containsDuplicate([1, 2, 3, 1]) is True
    assert s.containsDuplicate([1, 2, 3, 4]) is False


def test_valid_palindrome():
    s = load("02-two-pointers/0125-valid-palindrome.py")
    assert s.isPalindrome("A man, a plan, a canal: Panama") is True


def test_max_area():
    s = load("02-two-pointers/0011-container-with-most-water.py")
    assert s.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49


def test_stock():
    s = load("03-sliding-window/0121-best-time-to-buy-and-sell-stock.py")
    assert s.maxProfit([7, 1, 5, 3, 6, 4]) == 5


def test_longest_substring():
    s = load("03-sliding-window/0003-longest-substring-without-repeating-characters.py")
    assert s.lengthOfLongestSubstring("abcabcbb") == 3


def test_parentheses():
    s = load("04-stack/0020-valid-parentheses.py")
    assert s.isValid("()[]{}") is True
    assert s.isValid("(]") is False


def test_binary_search():
    s = load("05-binary-search/0704-binary-search.py")
    assert s.search([-1, 0, 3, 5, 9, 12], 9) == 4


def test_climb():
    s = load("11-dp-1d/0070-climbing-stairs.py")
    assert s.climbStairs(3) == 3


def test_rob():
    s = load("11-dp-1d/0198-house-robber.py")
    assert s.rob([1, 2, 3, 1]) == 4


def test_coin_change():
    s = load("11-dp-1d/0322-coin-change.py")
    assert s.coinChange([1, 2, 5], 11) == 3


def test_unique_paths():
    s = load("12-dp-2d/0062-unique-paths.py")
    assert s.uniquePaths(3, 7) == 28


def test_lcs():
    s = load("12-dp-2d/1143-longest-common-subsequence.py")
    assert s.longestCommonSubsequence("abcde", "ace") == 3


def test_course_schedule():
    s = load("10-graphs/0207-course-schedule.py")
    assert s.canFinish(2, [[1, 0]]) is True
    assert s.canFinish(2, [[1, 0], [0, 1]]) is False


def test_kth_largest():
    s = load("08-heap-priority-queue/0215-kth-largest-element-in-an-array.py")
    assert s.findKthLargest([3, 2, 1, 5, 6, 4], 2) == 5
