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


def test_first_missing_positive():
    s = load("01-arrays-hashing/0041-first-missing-positive.py")
    assert s.firstMissingPositive([1, 2, 0]) == 3
    assert s.firstMissingPositive([3, 4, -1, 1]) == 2
    assert s.firstMissingPositive([7, 8, 9, 11, 12]) == 1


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


def test_remove_duplicates_sorted_array():
    s = load("02-two-pointers/0026-remove-duplicates-from-sorted-array.py")
    a = [1, 1, 2]
    assert s.removeDuplicates(a) == 2
    assert a[:2] == [1, 2]
    b = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    assert s.removeDuplicates(b) == 5
    assert b[:5] == [0, 1, 2, 3, 4]


def test_merge_sorted_array():
    s = load("02-two-pointers/0088-merge-sorted-array.py")
    a = [1, 2, 3, 0, 0, 0]
    s.merge(a, 3, [2, 5, 6], 3)
    assert a == [1, 2, 2, 3, 5, 6]
    b = [1]
    s.merge(b, 1, [], 0)
    assert b == [1]
    c = [0]
    s.merge(c, 0, [1], 1)
    assert c == [1]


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


# --- 13-contests (session + WC532) ---


def test_number_of_pairs_after_increment():
    s = load("13-contests/3943-number-of-pairs-after-increment.py")
    assert s.numberOfPairs([1, 2], [3, 4], [[2, 5], [1, 0, 0, 2], [2, 5]]) == [
        2,
        1,
    ]
    assert s.numberOfPairs(
        [1, 1], [2, 2, 3], [[2, 4], [1, 0, 1, 1], [2, 4]]
    ) == [2, 6]
    assert s.numberOfPairs(
        [2, 5, 8, 4], [1, 3, 8], [[2, 9], [1, 1, 2, 1], [2, 10]]
    ) == [1, 0]


def test_maximum_number_of_items_from_sale_i():
    s = load("13-contests/3946-maximum-number-of-items-from-sale-i.py")
    assert s.maximumSaleItems([[6, 2], [2, 6], [3, 4]], 9) == 4
    assert s.maximumSaleItems([[2, 4], [3, 2], [4, 1], [6, 4], [12, 4]], 8) == 10


def test_maximum_number_of_items_from_sale_ii():
    s = load("13-contests/3947-maximum-number-of-items-from-sale-ii.py")
    assert s.maximumSaleItems([[1, 6], [2, 4], [3, 5]], 19) == 5
    assert s.maximumSaleItems([[2, 8], [1, 10], [6, 6], [4, 12], [5, 20], [5, 17]], 35) == 7


def test_lexicographically_maximum_mex_array():
    s = load("13-contests/3948-lexicographically-maximum-mex-array.py")
    assert s.maximumMEX([0, 1, 0]) == [2, 1]
    assert s.maximumMEX([1, 0, 2]) == [3]
    assert s.maximumMEX([3, 1]) == [0, 0]


def test_exactly_one_consecutive_set_bits_pair():
    s = load("13-contests/3950-exactly-one-consecutive-set-bits-pair.py")
    assert s.consecutiveSetBits(6) is True
    assert s.consecutiveSetBits(5) is False
    assert s.consecutiveSetBits(7) is False
    assert s.consecutiveSetBits(12) is True


def test_minimum_energy_to_maintain_brightness():
    s = load("13-contests/3951-minimum-energy-to-maintain-brightness.py")
    assert s.minEnergy(5, 5, [[6, 12]]) == 14
    assert s.minEnergy(2, 1, [[0, 0], [2, 2]]) == 2
    assert s.minEnergy(4, 2, [[1, 3], [2, 4]]) == 4


def test_maximum_total_value_of_covered_indices():
    s = load("13-contests/3952-maximum-total-value-of-covered-indices.py")
    assert s.maxTotal([9, 2, 6, 1], "0101") == 15
    assert s.maxTotal([5, 1, 4], "001") == 4
    assert s.maxTotal([9, 3, 5], "011") == 14


def test_total_appeal_of_a_string():
    s = load("13-contests/2262-total-appeal-of-a-string.py")
    assert s.appealSum("abbca") == 28
    assert s.appealSum("code") == 20


def test_minimum_operations_to_make_character_frequencies_equal():
    s = load("13-contests/3389-minimum-operations-to-make-character-frequencies-equal.py")
    assert s.makeStringGood("acab") == 1
    assert s.makeStringGood("wddw") == 0
    assert s.makeStringGood("aaabc") == 2


def test_subsequences_with_a_unique_middle_mode_i():
    s = load("13-contests/3395-subsequences-with-a-unique-middle-mode-i.py")
    assert s.subsequencesWithMiddleMode([1, 1, 1, 1, 1, 1]) == 6
    assert s.subsequencesWithMiddleMode([1, 2, 2, 3, 3, 4]) == 4
    assert s.subsequencesWithMiddleMode([0, 1, 2, 3, 4, 5, 6, 7, 8]) == 0


def test_smallest_substring_with_identical_characters_i():
    s = load("13-contests/3398-smallest-substring-with-identical-characters-i.py")
    assert s.minLength("000001", 1) == 2
    assert s.minLength("0000", 2) == 1
    assert s.minLength("0101", 0) == 1


def test_smallest_substring_with_identical_characters_ii():
    s = load("13-contests/3399-smallest-substring-with-identical-characters-ii.py")
    assert s.minLength("000001", 1) == 2
    assert s.minLength("0000", 2) == 1
    assert s.minLength("0101", 0) == 1


def test_count_the_number_of_arrays_with_k_matching_adjacent_elements():
    s = load(
        "13-contests/3405-count-the-number-of-arrays-with-k-matching-adjacent-elements.py"
    )
    assert s.countGoodArrays(3, 2, 1) == 4
    assert s.countGoodArrays(4, 2, 2) == 6
    assert s.countGoodArrays(5, 2, 0) == 2


def test_maximize_subarray_sum_after_removing_all_occurrences_of_one_element():
    s = load(
        "13-contests/3410-maximize-subarray-sum-after-removing-all-occurrences-of-one-element.py"
    )
    assert s.maxSubarraySum([-3, 2, -2, -1, 3, -2, 3]) == 7
    assert s.maxSubarraySum([1, 2, 3, 4]) == 10
    assert s.maxSubarraySum([-4, -2, -3]) == -2


def test_maximum_score_of_non_overlapping_intervals():
    s = load("13-contests/3414-maximum-score-of-non-overlapping-intervals.py")
    assert s.maximumWeight(
        [[1, 3, 2], [4, 5, 2], [1, 5, 5], [6, 9, 3], [6, 7, 1], [8, 9, 1]]
    ) == [2, 3]
    assert s.maximumWeight(
        [[5, 8, 1], [6, 7, 7], [4, 7, 3], [9, 10, 6], [7, 8, 2], [11, 14, 3], [3, 5, 5]]
    ) == [1, 3, 5, 6]


def test_count_non_decreasing_subarrays_after_k_operations():
    s = load("13-contests/3420-count-non-decreasing-subarrays-after-k-operations.py")
    assert s.countNonDecreasingSubarrays([6, 3, 1, 2, 4, 4], 7) == 17
    assert s.countNonDecreasingSubarrays([6, 3, 1, 3, 6], 4) == 12


def test_longest_special_path():
    s = load("13-contests/3425-longest-special-path.py")
    assert s.longestSpecialPath(
        [[0, 1, 2], [1, 2, 3], [1, 3, 5], [1, 4, 4], [2, 5, 6]],
        [2, 1, 2, 1, 3, 1],
    ) == [6, 2]
    assert s.longestSpecialPath([[1, 0, 8]], [2, 2]) == [0, 1]


def test_manhattan_distances_of_all_arrangements_of_pieces():
    s = load("13-contests/3426-manhattan-distances-of-all-arrangements-of-pieces.py")
    assert s.distanceSum(2, 2, 2) == 8
    assert s.distanceSum(1, 4, 3) == 20


def test_maximum_and_minimum_sums_of_at_most_size_k_subarrays():
    s = load("13-contests/3430-maximum-and-minimum-sums-of-at-most-size-k-subarrays.py")
    assert s.minMaxSubarraySum([1, 2, 3], 2) == 20
    assert s.minMaxSubarraySum([1, -3, 1], 2) == -6


def test_frequencies_of_shortest_supersequences():
    s = load("13-contests/3435-frequencies-of-shortest-supersequences.py")
    got = sorted(tuple(row) for row in s.supersequences(["ab", "ba"]))
    assert got == [
        (1, 2) + (0,) * 24,
        (2, 1) + (0,) * 24,
    ]
    assert s.supersequences(["aa", "ac"]) == [[2, 0, 1] + [0] * 23]
    assert s.supersequences(["aa", "bb", "cc"]) == [[2, 2, 2] + [0] * 23]


def test_minimum_cost_good_caption():
    s = load("13-contests/3441-minimum-cost-good-caption.py")
    assert s.minCostGoodCaption("cdcd") == "cccc"
    assert s.minCostGoodCaption("aca") == "aaa"
    assert s.minCostGoodCaption("bc") == ""


def test_minimum_increments_for_target_multiples_in_an_array():
    s = load("13-contests/3444-minimum-increments-for-target-multiples-in-an-array.py")
    assert s.minimumIncrements([1, 2, 3], [4]) == 1
    assert s.minimumIncrements([8, 4], [10, 5]) == 2
    assert s.minimumIncrements([7, 9, 10], [7]) == 0


def test_maximum_difference_between_even_and_odd_frequency_ii():
    s = load("13-contests/3445-maximum-difference-between-even-and-odd-frequency-ii.py")
    assert s.maxDifference("12233", 4) == -1
    assert s.maxDifference("1122211", 3) == 1
    assert s.maxDifference("110", 3) == -1


def test_count_substrings_divisible_by_last_digit():
    s = load("13-contests/3448-count-substrings-divisible-by-last-digit.py")
    assert s.countSubstrings("12936") == 11
    assert s.countSubstrings("5701283") == 18
    assert s.countSubstrings("1010101010") == 25


def test_maximize_the_minimum_game_score():
    s = load("13-contests/3449-maximize-the-minimum-game-score.py")
    assert s.maxScore([2, 4], 3) == 4
    assert s.maxScore([1, 2, 3], 5) == 2


def test_separate_squares_ii():
    s = load("13-contests/3454-separate-squares-ii.py")
    assert abs(s.separateSquares([[0, 0, 1], [2, 2, 1]]) - 1.0) < 1e-5
    assert abs(s.separateSquares([[0, 0, 2], [1, 1, 1]]) - 1.0) < 1e-5


def test_shortest_matching_substring():
    s = load("13-contests/3455-shortest-matching-substring.py")
    assert s.shortestMatchingSubstring("abaacbaecebce", "ba*c*ce") == 8
    assert s.shortestMatchingSubstring("baccbaadbc", "cc*baa*adb") == -1
    assert s.shortestMatchingSubstring("a", "**") == 0
    assert s.shortestMatchingSubstring("madlogic", "*adlogi*") == 6


def test_length_of_longest_v_shaped_diagonal_segment():
    s = load("13-contests/3459-length-of-longest-v-shaped-diagonal-segment.py")
    assert s.lenOfVDiagonal(
        [[2, 2, 1, 2, 2], [2, 0, 2, 2, 0], [2, 0, 1, 1, 0], [1, 0, 2, 2, 2], [2, 0, 0, 2, 2]]
    ) == 5
    assert s.lenOfVDiagonal(
        [[2, 2, 2, 2, 2], [2, 0, 2, 2, 0], [2, 0, 1, 1, 0], [1, 0, 2, 2, 2], [2, 0, 0, 2, 2]]
    ) == 4
    assert s.lenOfVDiagonal(
        [[1, 2, 2, 2, 2], [2, 2, 2, 2, 0], [2, 0, 0, 0, 0], [0, 0, 2, 2, 2], [2, 0, 0, 2, 0]]
    ) == 5
    assert s.lenOfVDiagonal([[1]]) == 1


def test_check_if_digits_are_equal_in_string_after_operations_ii():
    s = load(
        "13-contests/3463-check-if-digits-are-equal-in-string-after-operations-ii.py"
    )
    assert s.hasSameDigits("3902") is True
    assert s.hasSameDigits("34789") is False


def test_maximize_the_distance_between_points_on_a_square():
    s = load(
        "13-contests/3464-maximize-the-distance-between-points-on-a-square.py"
    )
    assert s.maxDistance(2, [[0, 2], [2, 0], [2, 2], [0, 0]], 4) == 2
    assert s.maxDistance(2, [[0, 0], [1, 2], [2, 0], [2, 2], [2, 1]], 4) == 1
    assert (
        s.maxDistance(
            2, [[0, 0], [0, 1], [0, 2], [1, 2], [2, 0], [2, 2], [2, 1]], 5
        )
        == 1
    )


def test_permutations_iv():
    s = load("13-contests/3470-permutations-iv.py")
    assert s.permute(4, 6) == [3, 4, 1, 2]
    assert s.permute(3, 2) == [3, 2, 1]
    assert s.permute(2, 3) == []


def test_find_the_largest_almost_missing_integer():
    s = load("13-contests/3471-find-the-largest-almost-missing-integer.py")
    assert s.largestInteger([3, 9, 2, 1, 7], 3) == 7
    assert s.largestInteger([3, 9, 7, 2, 1, 7], 4) == 3
    assert s.largestInteger([0, 0], 1) == -1


def test_lexicographically_smallest_generated_string():
    s = load("13-contests/3474-lexicographically-smallest-generated-string.py")
    assert s.generateString("TFTF", "ab") == "ababa"
    assert s.generateString("TFTF", "abc") == ""
    assert s.generateString("F", "d") == "a"


def test_fruits_into_baskets_ii():
    s = load("13-contests/3477-fruits-into-baskets-ii.py")
    assert s.numOfUnplacedFruits([4, 2, 5], [3, 5, 4]) == 1
    assert s.numOfUnplacedFruits([3, 6, 1], [6, 4, 7]) == 0


def test_maximize_subarrays_after_removing_one_conflicting_pair():
    s = load(
        "13-contests/3480-maximize-subarrays-after-removing-one-conflicting-pair.py"
    )
    assert s.maxSubarrays(4, [[2, 3], [1, 4]]) == 9
    assert s.maxSubarrays(5, [[1, 2], [2, 5], [3, 5]]) == 12


def test_unique_3_digit_even_numbers():
    s = load("13-contests/3483-unique-3-digit-even-numbers.py")
    assert s.totalNumbers([1, 2, 3, 4]) == 12
    assert s.totalNumbers([0, 2, 2]) == 2
    assert s.totalNumbers([6, 6, 6]) == 1
    assert s.totalNumbers([1, 3, 5]) == 0


def test_longest_common_prefix_of_k_strings_after_removal():
    s = load(
        "13-contests/3485-longest-common-prefix-of-k-strings-after-removal.py"
    )
    assert s.longestCommonPrefix(["jump", "run", "run", "jump", "run"], 2) == [
        3,
        4,
        4,
        3,
        4,
    ]
    assert s.longestCommonPrefix(["dog", "racer", "car"], 2) == [0, 0, 0]


def test_longest_special_path_ii():
    s = load("13-contests/3486-longest-special-path-ii.py")
    assert s.longestSpecialPath(
        [[0, 1, 1], [1, 2, 3], [1, 3, 1], [2, 4, 6], [4, 7, 2], [3, 5, 2], [3, 6, 5], [6, 8, 3]],
        [1, 1, 0, 3, 1, 2, 1, 1, 0],
    ) == [9, 3]
    assert s.longestSpecialPath([[1, 0, 3], [0, 2, 4], [0, 3, 5]], [1, 1, 0, 2]) == [5, 2]


def test_maximum_unique_subarray_sum_after_deletion():
    s = load("13-contests/3487-maximum-unique-subarray-sum-after-deletion.py")
    assert s.maxSum([1, 2, 3, 4, 5]) == 15
    assert s.maxSum([1, 1, 0, 1, 1]) == 1
    assert s.maxSum([1, 2, -1, -2, 1, 0, -1]) == 3
    assert s.maxSum([-3, -1, -2]) == -1


def test_count_beautiful_numbers():
    s = load("13-contests/3490-count-beautiful-numbers.py")
    assert s.beautifulNumbers(10, 20) == 2
    assert s.beautifulNumbers(1, 15) == 10


def test_maximum_containers_on_a_ship():
    s = load("13-contests/3492-maximum-containers-on-a-ship.py")
    assert s.maxContainers(2, 3, 15) == 4
    assert s.maxContainers(3, 5, 20) == 4


def test_minimum_operations_to_make_array_elements_zero():
    s = load("13-contests/3495-minimum-operations-to-make-array-elements-zero.py")
    assert s.minOperations([[1, 2], [2, 4]]) == 3
    assert s.minOperations([[2, 6]]) == 4


def test_maximize_active_section_with_trade_ii():
    s = load("13-contests/3501-maximize-active-section-with-trade-ii.py")
    assert s.maxActiveSectionsAfterTrade("01", [[0, 1]]) == [1]
    assert s.maxActiveSectionsAfterTrade("0100", [[0, 3], [0, 2], [1, 3], [2, 3]]) == [4, 3, 1, 1]
    assert s.maxActiveSectionsAfterTrade("1000100", [[1, 5], [0, 6], [0, 4]]) == [6, 7, 2]
    assert s.maxActiveSectionsAfterTrade("01010", [[0, 3], [1, 4], [1, 3]]) == [4, 4, 2]


def test_minimum_operations_to_make_elements_within_k_subarrays_equal():
    s = load("13-contests/3505-minimum-operations-to-make-elements-within-k-subarrays-equal.py")
    assert s.minOperations([5, -2, 1, 3, 7, 3, 6, 4, -1], 3, 2) == 8
    assert s.minOperations([9, -2, -2, -2, 1, 5], 2, 2) == 3


def test_minimum_pair_removal_to_sort_array_i():
    s = load("13-contests/3507-minimum-pair-removal-to-sort-array-i.py")
    assert s.minimumPairRemoval([5, 2, 3, 1]) == 2
    assert s.minimumPairRemoval([1, 2, 2]) == 0


def test_longest_palindrome_after_substring_concatenation_ii():
    s = load("13-contests/3504-longest-palindrome-after-substring-concatenation-ii.py")
    assert s.longestPalindrome("a", "a") == 2
    assert s.longestPalindrome("abc", "def") == 1
    assert s.longestPalindrome("b", "aaaa") == 4
    assert s.longestPalindrome("abcde", "ecdba") == 5


def test_maximum_product_of_subsequences_with_an_alternating_sum_equal_to_k():
    s = load("13-contests/3509-maximum-product-of-subsequences-with-an-alternating-sum-equal-to-k.py")
    assert s.maxProduct([1, 2, 3], 2, 10) == 6
    assert s.maxProduct([0, 2, 3], -5, 12) == -1
    assert s.maxProduct([2, 2, 3, 3], 0, 9) == 9


def test_minimum_pair_removal_to_sort_array_ii():
    s = load("13-contests/3510-minimum-pair-removal-to-sort-array-ii.py")
    assert s.minimumPairRemoval([5, 2, 3, 1]) == 2
    assert s.minimumPairRemoval([1, 2, 2]) == 0


def test_shortest_path_in_a_weighted_tree():
    s = load("13-contests/3515-shortest-path-in-a-weighted-tree.py")
    assert s.treeQueries(2, [[1, 2, 7]], [[2, 2], [1, 1, 2, 4], [2, 2]]) == [7, 4]
    assert s.treeQueries(3, [[1, 2, 2], [1, 3, 4]], [[2, 1], [2, 3], [1, 1, 3, 7], [2, 2], [2, 3]]) == [0, 4, 2, 7]
    assert s.treeQueries(4, [[1, 2, 2], [2, 3, 1], [3, 4, 5]], [[2, 4], [2, 3], [1, 2, 3, 3], [2, 2], [2, 3]]) == [8, 3, 2, 5]


def test_smallest_palindromic_rearrangement_ii():
    s = load("13-contests/3518-smallest-palindromic-rearrangement-ii.py")
    assert s.smallestPalindrome("abba", 2) == "baab"
    assert s.smallestPalindrome("aa", 2) == ""
    assert s.smallestPalindrome("bacab", 1) == "abcba"


def test_count_numbers_with_non_decreasing_digits():
    s = load("13-contests/3519-count-numbers-with-non-decreasing-digits.py")
    assert s.countNumbers("23", "28", 8) == 3
    assert s.countNumbers("2", "7", 2) == 2


def test_find_x_value_of_array_ii():
    s = load("13-contests/3525-find-x-value-of-array-ii.py")
    assert s.resultArray([1, 2, 3, 4, 5], 3, [[2, 2, 0, 2], [3, 3, 3, 0], [0, 1, 0, 1]]) == [2, 2, 2]
    assert s.resultArray([1, 2, 4, 8, 16, 32], 4, [[0, 2, 0, 2], [0, 2, 0, 1]]) == [1, 0]
    assert s.resultArray([1, 1, 2, 1, 1], 2, [[2, 1, 0, 1]]) == [5]


def test_maximum_profit_from_valid_topological_order_in_dag():
    s = load("13-contests/3530-maximum-profit-from-valid-topological-order-in-dag.py")
    assert s.maxProfit(2, [[0, 1]], [2, 3]) == 8
    assert s.maxProfit(3, [[0, 1], [0, 2]], [1, 6, 3]) == 25


def test_concatenated_divisibility():
    s = load("13-contests/3533-concatenated-divisibility.py")
    assert s.concatenatedDivisibility([3, 12, 45], 5) == [3, 12, 45]
    assert s.concatenatedDivisibility([10, 5], 10) == [5, 10]
    assert s.concatenatedDivisibility([1, 2, 3], 5) == []


def test_path_existence_queries_in_a_graph_ii():
    s = load("13-contests/3534-path-existence-queries-in-a-graph-ii.py")
    assert s.pathExistenceQueries(5, [1, 8, 3, 4, 2], 3, [[0, 3], [2, 4]]) == [1, 1]
    assert s.pathExistenceQueries(5, [5, 3, 1, 9, 10], 2, [[0, 1], [0, 2], [2, 3], [4, 3]]) == [1, 2, -1, 1]
    assert s.pathExistenceQueries(3, [3, 6, 1], 1, [[0, 0], [0, 1], [1, 2]]) == [0, -1, -1]


def test_maximum_product_of_two_digits():
    s = load("13-contests/3536-maximum-product-of-two-digits.py")
    assert s.maxProduct(31) == 3
    assert s.maxProduct(22) == 4
    assert s.maxProduct(124) == 8


def test_merge_operations_for_minimum_travel_time():
    s = load("13-contests/3538-merge-operations-for-minimum-travel-time.py")
    assert s.minTravelTime(10, 4, 1, [0, 3, 8, 10], [5, 8, 3, 6]) == 62
    assert s.minTravelTime(5, 5, 1, [0, 1, 2, 3, 5], [8, 3, 9, 3, 3]) == 34


def test_find_sum_of_array_product_of_magical_sequences():
    s = load("13-contests/3539-find-sum-of-array-product-of-magical-sequences.py")
    assert s.magicalSum(5, 5, [1, 10, 100, 10000, 1000000]) == 991600007
    assert s.magicalSum(2, 2, [5, 4, 3, 2, 1]) == 170
    assert s.magicalSum(1, 1, [28]) == 28


def test_subtree_inversion_sum():
    s = load("13-contests/3544-subtree-inversion-sum.py")
    assert s.subtreeInversionSum(
        [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]],
        [4, -8, -6, 3, 7, -2, 5],
        2,
    ) == 27
    assert s.subtreeInversionSum([[0, 1], [1, 2], [2, 3], [3, 4]], [-1, 3, -2, 4, -5], 2) == 9
    assert s.subtreeInversionSum([[0, 1], [0, 2]], [0, -1, -2], 3) == 3


def test_minimum_deletions_for_at_most_k_distinct_characters():
    s = load(
        "13-contests/3545-minimum-deletions-for-at-most-k-distinct-characters.py"
    )
    assert s.minDeletion("abc", 2) == 1
    assert s.minDeletion("aabb", 2) == 0
    assert s.minDeletion("yyyzz", 1) == 2


def test_maximum_sum_of_edge_values_in_a_graph():
    s = load("13-contests/3547-maximum-sum-of-edge-values-in-a-graph.py")
    assert s.maxScore(4, [[0, 1], [1, 2], [2, 3]]) == 23
    assert s.maxScore(6, [[0, 3], [4, 5], [2, 0], [1, 3], [2, 4], [1, 5]]) == 82


def test_equal_sum_grid_partition_ii():
    s = load("13-contests/3548-equal-sum-grid-partition-ii.py")
    assert s.canPartitionGrid([[1, 4], [2, 3]]) is True
    assert s.canPartitionGrid([[1, 2], [3, 4]]) is True
    assert s.canPartitionGrid([[1, 2, 4], [2, 3, 5]]) is False
    assert s.canPartitionGrid([[4, 1, 8], [3, 2, 6]]) is False


def test_minimum_weighted_subgraph_with_the_required_paths_ii():
    s = load(
        "13-contests/3553-minimum-weighted-subgraph-with-the-required-paths-ii.py"
    )
    assert s.minimumWeight(
        [[0, 1, 2], [1, 2, 3], [1, 3, 5], [1, 4, 4], [2, 5, 6]],
        [[2, 3, 4], [0, 2, 5]],
    ) == [12, 11]
    assert s.minimumWeight([[1, 0, 8], [0, 2, 7]], [[0, 1, 2]]) == [15]


def test_number_of_ways_to_assign_edge_weights_ii():
    s = load("13-contests/3559-number-of-ways-to-assign-edge-weights-ii.py")
    assert s.assignEdgeWeights([[1, 2]], [[1, 1], [1, 2]]) == [0, 1]
    assert s.assignEdgeWeights([[1, 2], [1, 3], [3, 4], [3, 5]], [[1, 4], [3, 4], [2, 5]]) == [2, 1, 4]


def test_find_minimum_log_transportation_cost():
    s = load("13-contests/3560-find-minimum-log-transportation-cost.py")
    assert s.minCuttingCost(6, 5, 5) == 5
    assert s.minCuttingCost(4, 4, 6) == 0


def test_maximum_profit_from_trading_stocks_with_discounts():
    s = load(
        "13-contests/3562-maximum-profit-from-trading-stocks-with-discounts.py"
    )
    assert s.maxProfit(2, [1, 2], [4, 3], [[1, 2]], 3) == 5
    assert s.maxProfit(2, [3, 4], [5, 8], [[1, 2]], 4) == 4
    assert s.maxProfit(3, [4, 6, 8], [7, 9, 11], [[1, 2], [1, 3]], 10) == 10
    assert s.maxProfit(3, [5, 2, 3], [8, 5, 6], [[1, 2], [2, 3]], 7) == 12


def test_lexicographically_smallest_string_after_adjacent_removals():
    s = load(
        "13-contests/3563-lexicographically-smallest-string-after-adjacent-removals.py"
    )
    assert s.lexicographicallySmallestString("abc") == "a"
    assert s.lexicographicallySmallestString("bcda") == ""
    assert s.lexicographicallySmallestString("zdce") == "zdce"


def test_maximize_count_of_distinct_primes_after_split():
    s = load("13-contests/3569-maximize-count-of-distinct-primes-after-split.py")
    assert s.maximumCount([2, 1, 3, 1, 2], [[1, 2], [3, 3]]) == [3, 4]
    assert s.maximumCount([2, 1, 4], [[0, 1]]) == [0]


def test_maximize_subarray_gcd_score():
    s = load("13-contests/3574-maximize-subarray-gcd-score.py")
    assert s.maxGCDScore([2, 4], 1) == 8
    assert s.maxGCDScore([3, 5, 7], 2) == 14
    assert s.maxGCDScore([5, 5, 5], 1) == 15


def test_maximum_good_subtree_score():
    s = load("13-contests/3575-maximum-good-subtree-score.py")
    assert s.goodSubtreeSum([2, 3], [-1, 0]) == 8
    assert s.goodSubtreeSum([1, 5, 2], [-1, 0, 0]) == 15
    assert s.goodSubtreeSum([34, 1, 2], [-1, 0, 1]) == 42
    assert s.goodSubtreeSum([3, 22, 5], [-1, 0, 1]) == 18


def test_minimum_steps_to_convert_string_with_operations():
    s = load("13-contests/3579-minimum-steps-to-convert-string-with-operations.py")
    assert s.minOperations("abcdf", "dacbe") == 4
    assert s.minOperations("abceded", "baecfef") == 4
    assert s.minOperations("abcdef", "fedabc") == 2


def test_generate_tag_for_video_caption():
    s = load("13-contests/3582-generate-tag-for-video-caption.py")
    assert s.generateTag("Leetcode daily streak achieved") == "#leetcodeDailyStreakAchieved"
    assert s.generateTag("can I Go There") == "#canIGoThere"
    assert s.generateTag("h" * 101) == "#" + "h" * 99


def test_find_weighted_median_node_in_tree():
    s = load("13-contests/3585-find-weighted-median-node-in-tree.py")
    assert s.findMedian(2, [[0, 1, 7]], [[1, 0], [0, 1]]) == [0, 1]
    assert s.findMedian(3, [[0, 1, 2], [2, 0, 4]], [[0, 1], [2, 0], [1, 2]]) == [1, 0, 2]
    assert s.findMedian(
        5, [[0, 1, 2], [0, 2, 5], [1, 3, 1], [2, 4, 3]], [[3, 4], [1, 2]]
    ) == [2, 2]


def test_kth_smallest_path_xor_sum():
    s = load("13-contests/3590-kth-smallest-path-xor-sum.py")
    assert s.kthSmallest([-1, 0, 0], [1, 1, 1], [[0, 1], [0, 2], [0, 3]]) == [0, 1, -1]
    assert s.kthSmallest([-1, 0, 1], [5, 2, 7], [[0, 1], [1, 2], [1, 3], [2, 1]]) == [0, 7, -1, 0]


def test_check_if_any_element_has_prime_frequency():
    s = load("13-contests/3591-check-if-any-element-has-prime-frequency.py")
    assert s.checkPrimeFrequency([1, 2, 3, 4, 5, 4]) is True
    assert s.checkPrimeFrequency([1, 2, 3, 4, 5]) is False
    assert s.checkPrimeFrequency([2, 2, 2, 4, 4]) is True


def test_minimum_time_to_transport_all_individuals():
    s = load("13-contests/3594-minimum-time-to-transport-all-individuals.py")
    assert abs(s.minTime(1, 1, 2, [5], [1.0, 1.3]) - 5.0) < 1e-5
    assert abs(s.minTime(3, 2, 3, [2, 5, 8], [1.0, 1.5, 0.75]) - 14.5) < 1e-5
    assert abs(s.minTime(2, 1, 2, [10, 10], [2.0, 2.0]) - (-1.0)) < 1e-5


def test_coupon_code_validator():
    s = load("13-contests/3606-coupon-code-validator.py")
    assert s.validateCoupons(
        ["SAVE20", "", "PHARMA5", "SAVE@20"],
        ["restaurant", "grocery", "pharmacy", "restaurant"],
        [True, True, True, True],
    ) == ["PHARMA5", "SAVE20"]
    assert s.validateCoupons(
        ["GROCERY15", "ELECTRONICS_50", "DISCOUNT10"],
        ["grocery", "electronics", "invalid"],
        [False, True, True],
    ) == ["ELECTRONICS_50"]


def test_maximize_spanning_tree_stability_with_upgrades():
    s = load("13-contests/3600-maximize-spanning-tree-stability-with-upgrades.py")
    assert s.maxStability(3, [[0, 1, 2, 1], [1, 2, 3, 0]], 1) == 2
    assert s.maxStability(3, [[0, 1, 4, 0], [1, 2, 3, 0], [0, 2, 1, 0]], 2) == 6
    assert s.maxStability(3, [[0, 1, 1, 1], [1, 2, 1, 1], [2, 0, 1, 1]], 0) == -1


def test_hexadecimal_and_hexatrigesimal_conversion():
    s = load("13-contests/3602-hexadecimal-and-hexatrigesimal-conversion.py")
    assert s.concatHex36(13) == "A91P1"
    assert s.concatHex36(36) == "5101000"


def test_minimum_stability_factor_of_array():
    s = load("13-contests/3605-minimum-stability-factor-of-array.py")
    assert s.minStable([3, 5, 10], 1) == 1
    assert s.minStable([2, 6, 8], 2) == 1
    assert s.minStable([2, 4, 9, 6], 1) == 2


def test_minimum_moves_to_reach_target_in_grid():
    s = load("13-contests/3609-minimum-moves-to-reach-target-in-grid.py")
    assert s.minMoves(1, 2, 5, 4) == 2
    assert s.minMoves(0, 1, 2, 3) == 3
    assert s.minMoves(1, 1, 2, 2) == -1


def test_process_string_with_special_operations_ii():
    s = load("13-contests/3614-process-string-with-special-operations-ii.py")
    assert s.processStr("a#b%*", 1) == "a"
    assert s.processStr("cd%#*#", 3) == "d"
    assert s.processStr("z*#", 0) == "."


def test_network_recovery_pathways():
    s = load("13-contests/3620-network-recovery-pathways.py")
    assert s.findMaxPathScore([[0, 1, 5], [1, 3, 10], [0, 2, 3], [2, 3, 4]], [True, True, True, True], 10) == 3
    assert s.findMaxPathScore(
        [[0, 1, 7], [1, 4, 5], [0, 2, 6], [2, 3, 6], [3, 4, 2], [2, 4, 6]],
        [True, True, True, False, True],
        12,
    ) == 6


def test_longest_palindromic_path_in_graph():
    s = load("13-contests/3615-longest-palindromic-path-in-graph.py")
    assert s.maxLen(3, [[0, 1], [1, 2]], "aba") == 3
    assert s.maxLen(3, [[0, 1], [0, 2]], "abc") == 1
    assert s.maxLen(4, [[0, 2], [0, 3], [3, 1]], "bbac") == 3


def test_number_of_integers_with_popcount_depth_equal_to_k_i():
    s = load("13-contests/3621-number-of-integers-with-popcount-depth-equal-to-k-i.py")
    assert s.popcountDepth(4, 1) == 2
    assert s.popcountDepth(7, 2) == 3


def test_check_divisibility_by_digit_sum_and_product():
    s = load("13-contests/3622-check-divisibility-by-digit-sum-and-product.py")
    assert s.checkDivisibility(99) is True
    assert s.checkDivisibility(23) is False


def test_number_of_integers_with_popcount_depth_equal_to_k_ii():
    s = load("13-contests/3624-number-of-integers-with-popcount-depth-equal-to-k-ii.py")
    assert s.popcountDepth([2, 4], [[1, 0, 1, 1], [2, 1, 1], [1, 0, 1, 0]]) == [2, 1]
    assert s.popcountDepth([3, 5, 6], [[1, 0, 2, 2], [2, 1, 4], [1, 1, 2, 1], [1, 0, 1, 0]]) == [3, 1, 0]
    assert s.popcountDepth([1, 2], [[1, 0, 1, 1], [2, 0, 3], [1, 0, 0, 1], [1, 0, 0, 2]]) == [1, 0, 1]


def test_count_number_of_trapezoids_ii():
    s = load("13-contests/3625-count-number-of-trapezoids-ii.py")
    assert s.countTrapezoids([[-3, 2], [3, 0], [2, 3], [3, 2], [2, -3]]) == 2
    assert s.countTrapezoids([[0, 0], [1, 0], [0, 1], [2, 1]]) == 1


def test_partition_array_for_maximum_xor_and_and():
    s = load("13-contests/3630-partition-array-for-maximum-xor-and-and.py")
    assert s.maximizeXorAndXor([2, 3]) == 5
    assert s.maximizeXorAndXor([1, 3, 2]) == 6
    assert s.maximizeXorAndXor([2, 3, 6, 7]) == 15


def test_threshold_majority_queries():
    s = load("13-contests/3636-threshold-majority-queries.py")
    assert s.subarrayMajority([1, 1, 2, 2, 1, 1], [[0, 5, 4], [0, 3, 3], [2, 3, 2]]) == [1, -1, 2]
    assert s.subarrayMajority([3, 2, 3, 2, 3, 2, 3], [[0, 6, 4], [1, 5, 2], [2, 4, 1], [3, 3, 1]]) == [3, 2, 3, 2]


def test_earliest_finish_time_for_land_and_water_rides_i():
    s = load("13-contests/3633-earliest-finish-time-for-land-and-water-rides-i.py")
    assert s.earliestFinishTime([2, 8], [4, 1], [6], [3]) == 9
    assert s.earliestFinishTime([5], [3], [1], [10]) == 14


def test_trionic_array_i():
    s = load("13-contests/3637-trionic-array-i.py")
    assert s.isTrionic([1, 3, 5, 4, 2, 6]) is True
    assert s.isTrionic([2, 1, 3]) is False


def test_trionic_array_ii():
    s = load("13-contests/3640-trionic-array-ii.py")
    assert s.maxSumTrionic([0, -2, -1, -3, 0, 2, -1]) == -4
    assert s.maxSumTrionic([1, 4, 2, 7]) == 14


def test_flip_square_submatrix_vertically():
    s = load("13-contests/3643-flip-square-submatrix-vertically.py")
    assert s.reverseSubmatrix(
        [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], 1, 0, 3
    ) == [[1, 2, 3, 4], [13, 14, 15, 8], [9, 10, 11, 12], [5, 6, 7, 16]]
    assert s.reverseSubmatrix([[3, 4, 2, 3], [2, 3, 4, 2]], 0, 2, 2) == [
        [3, 4, 4, 2],
        [2, 3, 2, 3],
    ]


def test_next_special_palindrome_number():
    s = load("13-contests/3646-next-special-palindrome-number.py")
    assert s.specialPalindrome(2) == 22
    assert s.specialPalindrome(33) == 212
    assert s.specialPalindrome(0) == 1


def test_minimum_cost_path_with_teleportations():
    s = load("13-contests/3651-minimum-cost-path-with-teleportations.py")
    assert s.minCost([[1, 3, 3], [2, 5, 4], [4, 3, 5]], 2) == 7
    assert s.minCost([[1, 2], [2, 3], [3, 4]], 1) == 9


def test_xor_after_range_multiplication_queries_ii():
    s = load("13-contests/3655-xor-after-range-multiplication-queries-ii.py")
    assert s.xorAfterQueries([1, 1, 1], [[0, 2, 1, 4]]) == 4
    assert s.xorAfterQueries([2, 3, 1, 5, 4], [[1, 4, 2, 3], [0, 2, 1, 2]]) == 31


def test_maximum_walls_destroyed_by_robots():
    s = load("13-contests/3661-maximum-walls-destroyed-by-robots.py")
    assert s.maxWalls([4], [3], [1, 10]) == 1
    assert s.maxWalls([10, 2], [5, 1], [5, 2, 7]) == 3
    assert s.maxWalls([1, 2], [100, 1], [10]) == 0


def test_find_the_least_frequent_digit():
    s = load("13-contests/3663-find-the-least-frequent-digit.py")
    assert s.getLeastFrequentDigit(1553322) == 1
    assert s.getLeastFrequentDigit(723344511) == 2


def test_minimum_operations_to_equalize_binary_string():
    s = load("13-contests/3666-minimum-operations-to-equalize-binary-string.py")
    assert s.minOperations("110", 1) == 1
    assert s.minOperations("0101", 3) == 2
    assert s.minOperations("101", 2) == -1
    assert s.minOperations("111", 2) == 0


def test_sum_of_beautiful_subsequences():
    s = load("13-contests/3671-sum-of-beautiful-subsequences.py")
    assert s.totalBeauty([1, 2, 3]) == 10
    assert s.totalBeauty([4, 6]) == 12


def test_minimum_operations_to_equalize_array():
    s = load("13-contests/3674-minimum-operations-to-equalize-array.py")
    assert s.minOperations([1, 2]) == 1
    assert s.minOperations([5, 5, 5]) == 0


def test_count_binary_palindromic_numbers():
    s = load("13-contests/3677-count-binary-palindromic-numbers.py")
    assert s.countBinaryPalindromes(9) == 6
    assert s.countBinaryPalindromes(0) == 1
    assert s.countBinaryPalindromes(1) == 2


def test_smallest_absent_positive_greater_than_average():
    s = load("13-contests/3678-smallest-absent-positive-greater-than-average.py")
    assert s.smallestAbsent([3, 5]) == 6
    assert s.smallestAbsent([-1, 1, 2]) == 3
    assert s.smallestAbsent([4, -1]) == 2


def test_maximize_sum_of_at_most_k_distinct_elements():
    s = load("13-contests/3684-maximize-sum-of-at-most-k-distinct-elements.py")
    assert s.maxKDistinct([84, 93, 100, 77, 90], 3) == [100, 93, 90]
    assert s.maxKDistinct([84, 93, 100, 77, 93], 3) == [100, 93, 84]
    assert s.maxKDistinct([1, 1, 1, 2, 2, 2], 6) == [2, 1]


def test_number_of_stable_subsequences():
    s = load("13-contests/3686-number-of-stable-subsequences.py")
    assert s.countStableSubsequences([1, 3, 5]) == 6
    assert s.countStableSubsequences([2, 3, 4, 2]) == 14


def test_maximum_xor_of_subsequences():
    s = load("13-contests/3681-maximum-xor-of-subsequences.py")
    assert s.maxXorSubsequences([1, 2, 3]) == 3
    assert s.maxXorSubsequences([5, 2]) == 7


def test_maximum_total_subarray_value_ii():
    s = load("13-contests/3691-maximum-total-subarray-value-ii.py")
    assert s.maxTotalValue([1, 3, 2], 2) == 4
    assert s.maxTotalValue([4, 2, 5, 1], 3) == 12


def test_majority_frequency_characters():
    s = load("13-contests/3692-majority-frequency-characters.py")
    assert sorted(s.majorityFrequencyGroup("aaabbbccdddde")) == ["a", "b"]
    assert sorted(s.majorityFrequencyGroup("abcd")) == ["a", "b", "c", "d"]
    assert sorted(s.majorityFrequencyGroup("pfpfgi")) == ["f", "p"]


def test_maximize_alternating_sum_using_swaps():
    s = load("13-contests/3695-maximize-alternating-sum-using-swaps.py")
    assert s.maxAlternatingSum([1, 2, 3], [[0, 2], [1, 2]]) == 4
    assert s.maxAlternatingSum([1, 2, 3], [[1, 2]]) == 2
    assert s.maxAlternatingSum([1, 1000000000, 1, 1000000000, 1, 1000000000], []) == -2999999997


def test_compute_decimal_representation():
    s = load("13-contests/3697-compute-decimal-representation.py")
    assert s.decimalRepresentation(537) == [500, 30, 7]
    assert s.decimalRepresentation(102) == [100, 2]
    assert s.decimalRepresentation(6) == [6]


def test_number_of_zigzag_arrays_i():
    s = load("13-contests/3699-number-of-zigzag-arrays-i.py")
    assert s.zigZagArrays(3, 4, 5) == 2
    assert s.zigZagArrays(3, 1, 3) == 10


def test_number_of_zigzag_arrays_ii():
    s = load("13-contests/3700-number-of-zigzag-arrays-ii.py")
    assert s.zigZagArrays(3, 4, 5) == 2
    assert s.zigZagArrays(3, 1, 3) == 10


def test_count_no_zero_pairs_that_sum_to_n():
    s = load("13-contests/3704-count-no-zero-pairs-that-sum-to-n.py")
    assert s.countNoZeroPairs(2) == 1
    assert s.countNoZeroPairs(3) == 2
    assert s.countNoZeroPairs(11) == 8


def test_equal_score_substrings():
    s = load("13-contests/3707-equal-score-substrings.py")
    assert s.scoreBalance("adcb") is True
    assert s.scoreBalance("bace") is False


def test_maximum_partition_factor():
    s = load("13-contests/3710-maximum-partition-factor.py")
    assert s.maxPartitionFactor([[0, 0], [0, 2], [2, 0], [2, 2]]) == 4
    assert s.maxPartitionFactor([[0, 0], [0, 1], [10, 0]]) == 11
    assert s.maxPartitionFactor([[0, 0], [1, 1]]) == 0


def test_sum_of_elements_with_frequency_divisible_by_k():
    s = load("13-contests/3712-sum-of-elements-with-frequency-divisible-by-k.py")
    assert s.sumDivisibleByK([1, 2, 2, 3, 3, 3, 3, 4], 2) == 16
    assert s.sumDivisibleByK([1, 2, 3, 4, 5], 2) == 0
    assert s.sumDivisibleByK([4, 4, 4, 1, 2, 3], 3) == 12


def test_sum_of_perfect_square_ancestors():
    s = load("13-contests/3715-sum-of-perfect-square-ancestors.py")
    assert s.sumOfAncestors(3, [[0, 1], [1, 2]], [2, 8, 2]) == 3
    assert s.sumOfAncestors(3, [[0, 1], [0, 2]], [1, 2, 4]) == 1
    assert s.sumOfAncestors(4, [[0, 1], [0, 2], [1, 3]], [1, 2, 9, 4]) == 2


def test_smallest_missing_multiple_of_k():
    s = load("13-contests/3718-smallest-missing-multiple-of-k.py")
    assert s.missingMultiple([8, 2, 3, 4, 6], 2) == 10
    assert s.missingMultiple([1, 4, 7, 10, 15], 5) == 5


def test_lexicographically_smallest_permutation_greater_than_target():
    s = load("13-contests/3720-lexicographically-smallest-permutation-greater-than-target.py")
    assert s.lexGreaterPermutation("abc", "bba") == "bca"
    assert s.lexGreaterPermutation("leet", "code") == "eelt"
    assert s.lexGreaterPermutation("baba", "bbaa") == ""


def test_longest_balanced_subarray_i():
    s = load("13-contests/3719-longest-balanced-subarray-i.py")
    assert s.longestBalanced([2, 5, 4, 3]) == 4
    assert s.longestBalanced([3, 2, 2, 5, 4]) == 5
    assert s.longestBalanced([1, 2, 3, 2]) == 3


def test_longest_balanced_subarray_ii():
    s = load("13-contests/3721-longest-balanced-subarray-ii.py")
    assert s.longestBalanced([2, 5, 4, 3]) == 4
    assert s.longestBalanced([3, 2, 2, 5, 4]) == 5
    assert s.longestBalanced([1, 2, 3, 2]) == 3


def test_lexicographically_smallest_string_after_reverse():
    s = load("13-contests/3722-lexicographically-smallest-string-after-reverse.py")
    assert s.lexSmallest("dcab") == "acdb"
    assert s.lexSmallest("abba") == "aabb"
    assert s.lexSmallest("zxy") == "xzy"


def test_maximize_sum_of_squares_of_digits():
    s = load("13-contests/3723-maximize-sum-of-squares-of-digits.py")
    assert s.maxSumOfSquares(2, 3) == "30"
    assert s.maxSumOfSquares(2, 17) == "98"
    assert s.maxSumOfSquares(1, 10) == ""


def test_minimum_operations_to_transform_array():
    s = load("13-contests/3724-minimum-operations-to-transform-array.py")
    assert s.minOperations([2, 8], [1, 7, 3]) == 4
    assert s.minOperations([1, 3, 6], [2, 4, 5, 3]) == 4
    assert s.minOperations([2], [3, 4]) == 3


def test_count_ways_to_choose_coprime_integers_from_rows():
    s = load("13-contests/3725-count-ways-to-choose-coprime-integers-from-rows.py")
    assert s.countCoprime([[1, 2], [3, 4]]) == 3
    assert s.countCoprime([[2, 2], [2, 2]]) == 0


def test_remove_zeros_in_decimal_representation():
    s = load("13-contests/3726-remove-zeros-in-decimal-representation.py")
    assert s.removeZeros(1020030) == 123
    assert s.removeZeros(1) == 1


def test_stable_subarrays_with_equal_boundary_and_interior_sum():
    s = load("13-contests/3728-stable-subarrays-with-equal-boundary-and-interior-sum.py")
    assert s.countStableSubarrays([9, 3, 3, 3, 9]) == 2
    assert s.countStableSubarrays([1, 2, 3, 4, 5]) == 0
    assert s.countStableSubarrays([-4, 4, 0, 0, -8, -4]) == 1


def test_count_distinct_subarrays_divisible_by_k_in_sorted_array():
    s = load(
        "13-contests/3729-count-distinct-subarrays-divisible-by-k-in-sorted-array.py"
    )
    assert s.numGoodSubarrays([1, 2, 3], 3) == 3
    assert s.numGoodSubarrays([2, 2, 2, 2, 2, 2], 6) == 2


def test_maximum_product_of_three_elements_after_one_replacement():
    s = load(
        "13-contests/3732-maximum-product-of-three-elements-after-one-replacement.py"
    )
    assert s.maxProduct([-5, 7, 0]) == 3500000
    assert s.maxProduct([-4, -2, -1, -3]) == 1200000
    assert s.maxProduct([0, 10, 0]) == 0


def test_minimum_time_to_complete_all_deliveries():
    s = load("13-contests/3733-minimum-time-to-complete-all-deliveries.py")
    assert s.minimumTime([3, 1], [2, 3]) == 5
    assert s.minimumTime([1, 3], [2, 2]) == 7
    assert s.minimumTime([2, 1], [3, 4]) == 3


def test_lexicographically_smallest_palindromic_permutation_greater_than_target():
    s = load(
        "13-contests/3734-lexicographically-smallest-palindromic-permutation-greater-than-target.py"
    )
    assert s.lexPalindromicPermutation("baba", "abba") == "baab"
    assert s.lexPalindromicPermutation("baba", "bbaa") == ""
    assert s.lexPalindromicPermutation("abc", "abb") == ""
    assert s.lexPalindromicPermutation("aac", "abb") == "aca"


def test_longest_non_decreasing_subarray_after_replacing_at_most_one_element():
    s = load(
        "13-contests/3738-longest-non-decreasing-subarray-after-replacing-at-most-one-element.py"
    )
    assert s.longestSubarray([1, 2, 3, 1, 2]) == 4
    assert s.longestSubarray([2, 2, 2, 2, 2]) == 5


def test_count_subarrays_with_majority_element_ii():
    s = load("13-contests/3739-count-subarrays-with-majority-element-ii.py")
    assert s.countMajoritySubarrays([1, 2, 2, 3], 2) == 5
    assert s.countMajoritySubarrays([1, 1, 1, 1], 1) == 10
    assert s.countMajoritySubarrays([1, 2, 3], 4) == 0


def test_minimum_distance_between_three_equal_elements_i():
    s = load("13-contests/3740-minimum-distance-between-three-equal-elements-i.py")
    assert s.minimumDistance([1, 2, 1, 1, 3]) == 6
    assert s.minimumDistance([1, 1, 2, 3, 2, 1, 2]) == 8
    assert s.minimumDistance([1]) == -1


def test_minimum_distance_between_three_equal_elements_ii():
    s = load("13-contests/3741-minimum-distance-between-three-equal-elements-ii.py")
    assert s.minimumDistance([1, 2, 1, 1, 3]) == 6
    assert s.minimumDistance([1, 1, 2, 3, 2, 1, 2]) == 8
    assert s.minimumDistance([1]) == -1


def test_maximum_path_score_in_a_grid():
    s = load("13-contests/3742-maximum-path-score-in-a-grid.py")
    assert s.maxPathScore([[0, 1], [2, 0]], 1) == 2
    assert s.maxPathScore([[0, 1], [1, 2]], 1) == -1


def test_maximize_cyclic_partition_score():
    s = load("13-contests/3743-maximize-cyclic-partition-score.py")
    assert s.maximumScore([1, 2, 3, 3], 2) == 3
    assert s.maximumScore([1, 2, 3, 3], 1) == 2
    assert s.maximumScore([1, 2, 3, 3], 4) == 3


def test_maximize_expression_of_three_elements():
    s = load("13-contests/3745-maximize-expression-of-three-elements.py")
    assert s.maximizeExpressionOfThree([1, 4, 2, 5]) == 8
    assert s.maximizeExpressionOfThree([-2, 0, 5, -2, 4]) == 11


def test_count_distinct_integers_after_removing_zeros():
    s = load("13-contests/3747-count-distinct-integers-after-removing-zeros.py")
    assert s.countDistinct(10) == 9
    assert s.countDistinct(3) == 3


def test_count_stable_subarrays():
    s = load("13-contests/3748-count-stable-subarrays.py")
    assert s.countStableSubarrays([3, 1, 2], [[0, 1], [1, 2], [0, 2]]) == [2, 3, 4]
    assert s.countStableSubarrays([2, 2], [[0, 1], [0, 0]]) == [3, 1]


def test_minimum_number_of_flips_to_reverse_binary_string():
    s = load("13-contests/3750-minimum-number-of-flips-to-reverse-binary-string.py")
    assert s.minimumFlips(7) == 0
    assert s.minimumFlips(10) == 4


def test_lexicographically_smallest_negated_permutation_that_sums_to_target():
    s = load("13-contests/3752-lexicographically-smallest-negated-permutation-that-sums-to-target.py")
    assert s.lexSmallestNegatedPerm(3, 0) == [-3, 1, 2]
    assert s.lexSmallestNegatedPerm(1, 10000000000) == []


def test_total_waviness_of_numbers_in_range_ii():
    s = load("13-contests/3753-total-waviness-of-numbers-in-range-ii.py")
    assert s.totalWaviness(120, 130) == 3
    assert s.totalWaviness(198, 202) == 3
    assert s.totalWaviness(4848, 4848) == 2


def test_concatenate_non_zero_digits_and_multiply_by_sum_i():
    s = load("13-contests/3754-concatenate-non-zero-digits-and-multiply-by-sum-i.py")
    assert s.sumAndMultiply(10203004) == 12340
    assert s.sumAndMultiply(1000) == 1
    assert s.sumAndMultiply(0) == 0


def test_find_maximum_balanced_xor_subarray_length():
    s = load("13-contests/3755-find-maximum-balanced-xor-subarray-length.py")
    assert s.maxBalancedSubarray([3, 1, 3, 2, 0]) == 4
    assert s.maxBalancedSubarray([3, 2, 8, 5, 4, 14, 9, 15]) == 8
    assert s.maxBalancedSubarray([0]) == 0


def test_concatenate_non_zero_digits_and_multiply_by_sum_ii():
    s = load("13-contests/3756-concatenate-non-zero-digits-and-multiply-by-sum-ii.py")
    assert s.sumAndMultiply("10203004", [[0, 7], [1, 3], [4, 6]]) == [12340, 4, 9]
    assert s.sumAndMultiply("1000", [[0, 3], [1, 1]]) == [1, 0]
    assert s.sumAndMultiply("9876543210", [[0, 9]]) == [444444137]


def test_number_of_effective_subsequences():
    s = load("13-contests/3757-number-of-effective-subsequences.py")
    assert s.countEffective([1, 2, 3]) == 3
    assert s.countEffective([7, 4, 6]) == 4
    assert s.countEffective([8, 8]) == 1
    assert s.countEffective([2, 2, 1]) == 5


def test_count_elements_with_at_least_k_greater_values():
    s = load("13-contests/3759-count-elements-with-at-least-k-greater-values.py")
    assert s.countElements([3, 1, 2], 1) == 2
    assert s.countElements([5, 5, 5], 2) == 0


def test_minimum_absolute_distance_between_mirror_pairs():
    s = load("13-contests/3761-minimum-absolute-distance-between-mirror-pairs.py")
    assert s.minMirrorPairDistance([12, 21, 45, 33, 54]) == 1
    assert s.minMirrorPairDistance([120, 21]) == 1
    assert s.minMirrorPairDistance([21, 120]) == -1


def test_minimum_operations_to_equalize_subarrays():
    s = load("13-contests/3762-minimum-operations-to-equalize-subarrays.py")
    assert s.minOperations([1, 4, 7], 3, [[0, 1], [0, 2]]) == [1, 2]
    assert s.minOperations([1, 2, 4], 2, [[0, 2], [0, 0], [1, 2]]) == [-1, 0, 1]


def test_complete_prime_number():
    s = load("13-contests/3765-complete-prime-number.py")
    assert s.completePrime(23) is True
    assert s.completePrime(39) is False
    assert s.completePrime(7) is True


def test_minimum_operations_to_make_binary_palindrome():
    s = load(
        "13-contests/3766-minimum-operations-to-make-binary-palindrome.py"
    )
    assert s.minOperations([1, 2, 4]) == [0, 1, 1]
    assert s.minOperations([6, 7, 12]) == [1, 0, 3]


def test_maximize_points_after_choosing_k_tasks():
    s = load("13-contests/3767-maximize-points-after-choosing-k-tasks.py")
    assert s.maxPoints([5, 2, 10], [10, 3, 8], 2) == 22
    assert s.maxPoints([10, 20, 30], [5, 15, 25], 2) == 60
    assert s.maxPoints([1, 2, 3], [4, 5, 6], 0) == 15


def test_minimum_inversion_count_in_subarrays_of_fixed_length():
    s = load(
        "13-contests/3768-minimum-inversion-count-in-subarrays-of-fixed-length.py"
    )
    assert s.minInversionCount([3, 1, 2, 5, 4], 3) == 0
    assert s.minInversionCount([5, 3, 2, 1], 4) == 6
    assert s.minInversionCount([2, 1], 1) == 0


def test_sort_integers_by_binary_reflection():
    s = load("13-contests/3769-sort-integers-by-binary-reflection.py")
    assert s.sortByReflection([4, 5, 4]) == [4, 4, 5]
    assert s.sortByReflection([3, 6, 5, 8]) == [8, 3, 6, 5]


def test_largest_prime_from_consecutive_prime_sum():
    s = load("13-contests/3770-largest-prime-from-consecutive-prime-sum.py")
    assert s.largestPrime(20) == 17
    assert s.largestPrime(2) == 2


def test_total_score_of_dungeon_runs():
    s = load("13-contests/3771-total-score-of-dungeon-runs.py")
    assert s.totalScore(11, [3, 6, 7], [4, 2, 5]) == 3
    assert s.totalScore(2, [10000, 1], [1, 1]) == 1


def test_maximum_subgraph_score_in_a_tree():
    s = load("13-contests/3772-maximum-subgraph-score-in-a-tree.py")
    assert s.maxSubgraphScore(3, [[0, 1], [1, 2]], [1, 0, 1]) == [1, 1, 1]
    assert s.maxSubgraphScore(5, [[1, 0], [1, 2], [1, 3], [3, 4]], [0, 1, 0, 1, 1]) == [
        2,
        3,
        2,
        3,
        3,
    ]
    assert s.maxSubgraphScore(2, [[0, 1]], [0, 0]) == [-1, -1]


def test_absolute_difference_between_maximum_and_minimum_k_elements():
    s = load("13-contests/3774-absolute-difference-between-maximum-and-minimum-k-elements.py")
    assert s.absDifference([5, 2, 2, 4], 2) == 5
    assert s.absDifference([100], 1) == 0


def test_reverse_words_with_same_vowel_count():
    s = load("13-contests/3775-reverse-words-with-same-vowel-count.py")
    assert s.reverseWords("cat and mice") == "cat dna mice"
    assert s.reverseWords("book is nice") == "book is ecin"
    assert s.reverseWords("banana healthy") == "banana healthy"


def test_minimum_moves_to_balance_circular_array():
    s = load("13-contests/3776-minimum-moves-to-balance-circular-array.py")
    assert s.minMoves([5, 1, -4]) == 4
    assert s.minMoves([1, 2, -5, 2]) == 6
    assert s.minMoves([-3, 2]) == -1


def test_minimum_deletions_to_make_alternating_substring():
    s = load(
        "13-contests/3777-minimum-deletions-to-make-alternating-substring.py"
    )
    assert s.minDeletions("ABA", [[2, 1, 2], [1, 1], [2, 0, 2]]) == [0, 2]
    assert s.minDeletions("ABB", [[2, 0, 2], [1, 2], [2, 0, 2]]) == [1, 0]
    assert s.minDeletions("BABA", [[2, 0, 3], [1, 1], [2, 1, 3]]) == [0, 1]


def test_minimum_number_of_operations_to_have_distinct_elements():
    s = load(
        "13-contests/3779-minimum-number-of-operations-to-have-distinct-elements.py"
    )
    assert s.minOperations([3, 8, 3, 6, 5, 8]) == 1
    assert s.minOperations([2, 2]) == 1
    assert s.minOperations([4, 3, 5, 1, 2]) == 0


def test_maximum_sum_of_three_numbers_divisible_by_three():
    s = load("13-contests/3780-maximum-sum-of-three-numbers-divisible-by-three.py")
    assert s.maximumSum([4, 2, 3, 1]) == 9
    assert s.maximumSum([2, 1, 5]) == 0


def test_maximum_score_after_binary_swaps():
    s = load("13-contests/3781-maximum-score-after-binary-swaps.py")
    assert s.maximumScore([2, 1, 5, 2, 3], "01010") == 7
    assert s.maximumScore([4, 7, 2, 9], "0000") == 0


def test_last_remaining_integer_after_alternating_deletion_operations():
    s = load(
        "13-contests/3782-last-remaining-integer-after-alternating-deletion-operations.py"
    )
    assert s.lastInteger(8) == 3
    assert s.lastInteger(5) == 1
    assert s.lastInteger(1) == 1


def test_minimum_deletion_cost_to_make_all_characters_equal():
    s = load("13-contests/3784-minimum-deletion-cost-to-make-all-characters-equal.py")
    assert s.minCost("aabaac", [1, 2, 3, 4, 1, 10]) == 11
    assert s.minCost("abc", [10, 5, 8]) == 13
    assert s.minCost("zzzzz", [67, 67, 67, 67, 67]) == 0


def test_minimum_swaps_to_avoid_forbidden_values():
    s = load("13-contests/3785-minimum-swaps-to-avoid-forbidden-values.py")
    assert s.minSwaps([1, 2, 3], [3, 2, 1]) == 1
    assert s.minSwaps([4, 6, 6, 5], [4, 6, 5, 5]) == 2
    assert s.minSwaps([7, 7], [8, 7]) == -1
    assert s.minSwaps([1, 2], [2, 1]) == 0


def test_total_sum_of_interaction_cost_in_tree_groups():
    s = load("13-contests/3786-total-sum-of-interaction-cost-in-tree-groups.py")
    assert s.interactionCosts(3, [[0, 1], [1, 2]], [1, 1, 1]) == 4
    assert s.interactionCosts(3, [[0, 1], [1, 2]], [3, 2, 3]) == 2
    assert s.interactionCosts(4, [[0, 1], [0, 2], [0, 3]], [1, 1, 4, 4]) == 3
    assert s.interactionCosts(2, [[0, 1]], [9, 8]) == 0


def test_maximum_score_of_a_split():
    s = load("13-contests/3788-maximum-score-of-a-split.py")
    assert s.maximumScore([10, -1, 3, -4, -5]) == 17
    assert s.maximumScore([-7, -5, 3]) == -2
    assert s.maximumScore([1, 1]) == 0


def test_minimum_cost_to_acquire_required_items():
    s = load("13-contests/3789-minimum-cost-to-acquire-required-items.py")
    assert s.minimumCost(3, 2, 1, 3, 2) == 3
    assert s.minimumCost(5, 4, 15, 2, 3) == 22
    assert s.minimumCost(5, 4, 15, 0, 0) == 0


def test_smallest_all_ones_multiple():
    s = load("13-contests/3790-smallest-all-ones-multiple.py")
    assert s.minAllOneMultiple(3) == 3
    assert s.minAllOneMultiple(7) == 6
    assert s.minAllOneMultiple(2) == -1


def test_number_of_balanced_integers_in_a_range():
    s = load("13-contests/3791-number-of-balanced-integers-in-a-range.py")
    assert s.countBalanced(1, 100) == 9
    assert s.countBalanced(120, 129) == 1
    assert s.countBalanced(1234, 1234) == 0


def test_minimum_subarray_length_with_distinct_sum_at_least_k():
    s = load("13-contests/3795-minimum-subarray-length-with-distinct-sum-at-least-k.py")
    assert s.minLength([2, 2, 3, 1], 4) == 2
    assert s.minLength([3, 2, 3, 4], 5) == 2
    assert s.minLength([5, 5, 4], 5) == 1


def test_find_maximum_value_in_a_constrained_sequence():
    s = load("13-contests/3796-find-maximum-value-in-a-constrained-sequence.py")
    assert s.findMaxVal(10, [[3, 1], [8, 1]], [2, 2, 3, 1, 4, 5, 1, 1, 2]) == 6
    assert s.findMaxVal(8, [[3, 2]], [3, 5, 2, 4, 2, 3, 1]) == 12


def test_count_routes_to_climb_a_rectangular_grid():
    s = load("13-contests/3797-count-routes-to-climb-a-rectangular-grid.py")
    assert s.numberOfRoutes(["..", "#."], 1) == 2
    assert s.numberOfRoutes(["..", "#."], 2) == 4
    assert s.numberOfRoutes(["#"], 750) == 0
    assert s.numberOfRoutes([".."], 1) == 4


def test_largest_even_number():
    s = load("13-contests/3798-largest-even-number.py")
    assert s.largestEven("1112") == "1112"
    assert s.largestEven("221") == "22"
    assert s.largestEven("1") == ""


def test_word_squares_ii():
    s = load("13-contests/3799-word-squares-ii.py")
    assert s.wordSquares(["able", "area", "echo", "also"]) == [
        ["able", "area", "echo", "also"],
        ["area", "able", "also", "echo"],
    ]
    assert s.wordSquares(["code", "cafe", "eden", "edge"]) == []


def test_minimum_cost_to_make_two_binary_strings_equal():
    s = load("13-contests/3800-minimum-cost-to-make-two-binary-strings-equal.py")
    assert s.minimumCost("01000", "10111", 10, 2, 2) == 16
    assert s.minimumCost("001", "110", 2, 100, 100) == 6
    assert s.minimumCost("1010", "1010", 5, 5, 5) == 0


def test_minimum_cost_to_merge_sorted_lists():
    s = load("13-contests/3801-minimum-cost-to-merge-sorted-lists.py")

    assert s.minMergeCost([[1, 3, 5], [2, 4], [6, 7, 8]]) == 18
    assert s.minMergeCost([[1, 1, 5], [1, 4, 7, 8]]) == 10
    assert s.minMergeCost([[1], [3]]) == 4
    assert s.minMergeCost([[1], [1]]) == 2


def test_count_residue_prefixes():
    s = load("13-contests/3803-count-residue-prefixes.py")
    assert s.residuePrefixes("abc") == 2
    assert s.residuePrefixes("dd") == 1
    assert s.residuePrefixes("bob") == 2


def test_number_of_centered_subarrays():
    s = load("13-contests/3804-number-of-centered-subarrays.py")
    assert s.centeredSubarrays([-1, 1, 0]) == 5
    assert s.centeredSubarrays([2, -3]) == 2


def test_count_caesar_cipher_pairs():
    s = load("13-contests/3805-count-caesar-cipher-pairs.py")
    assert s.countPairs(["fusion", "layout"]) == 1
    assert s.countPairs(["ab", "aa", "za", "aa"]) == 2


def test_maximum_bitwise_and_after_increment_operations():
    s = load("13-contests/3806-maximum-bitwise-and-after-increment-operations.py")
    assert s.maximumAND([3, 1, 2], 8, 2) == 6
    assert s.maximumAND([1, 2, 8, 4], 7, 3) == 4
    assert s.maximumAND([1, 1], 3, 2) == 2


def test_best_reachable_tower():
    s = load("13-contests/3809-best-reachable-tower.py")
    assert s.bestTower([[1, 2, 5], [2, 1, 7], [3, 1, 9]], [1, 1], 2) == [3, 1]
    assert s.bestTower([[1, 3, 4], [2, 2, 4], [4, 4, 7]], [0, 0], 5) == [1, 3]
    assert s.bestTower([[5, 6, 8], [0, 3, 5]], [1, 2], 1) == [-1, -1]


def test_minimum_operations_to_reach_target_array():
    s = load("13-contests/3810-minimum-operations-to-reach-target-array.py")
    assert s.minOperations([1, 2, 3], [2, 1, 3]) == 2
    assert s.minOperations([4, 1, 4], [5, 1, 4]) == 1
    assert s.minOperations([7, 3, 7], [5, 5, 9]) == 2


def test_number_of_alternating_xor_partitions():
    s = load("13-contests/3811-number-of-alternating-xor-partitions.py")
    assert s.alternatingXOR([2, 3, 1, 4], 1, 5) == 1
    assert s.alternatingXOR([1, 0, 0], 1, 0) == 3
    assert s.alternatingXOR([7], 1, 7) == 0


def test_minimum_edge_toggles_on_a_tree():
    s = load("13-contests/3812-minimum-edge-toggles-on-a-tree.py")
    assert s.minimumFlips(3, [[0, 1], [1, 2]], "010", "100") == [0]
    assert s.minimumFlips(7, [[0, 1], [1, 2], [2, 3], [3, 4], [3, 5], [1, 6]], "0011000", "0010001") == [1, 2, 5]
    assert s.minimumFlips(2, [[0, 1]], "00", "01") == [-1]


def test_vowel_consonant_score():
    s = load("13-contests/3813-vowel-consonant-score.py")
    assert s.vowelConsonantScore("cooear") == 2
    assert s.vowelConsonantScore("axeyizou") == 1
    assert s.vowelConsonantScore("au 123") == 0


def test_maximum_capacity_within_budget():
    s = load("13-contests/3814-maximum-capacity-within-budget.py")
    assert s.maxCapacity([4, 8, 5, 3], [1, 5, 2, 7], 8) == 8
    assert s.maxCapacity([3, 5, 7, 4], [2, 4, 3, 6], 7) == 6
    assert s.maxCapacity([2, 2, 2], [3, 5, 4], 5) == 9


def test_minimum_prefix_removal_to_make_array_strictly_increasing():
    s = load(
        "13-contests/3818-minimum-prefix-removal-to-make-array-strictly-increasing.py"
    )
    assert s.minimumPrefixLength([1, -1, 2, 3, 3, 4, 5]) == 4
    assert s.minimumPrefixLength([4, 3, -2, -5]) == 3
    assert s.minimumPrefixLength([1, 2, 3, 4]) == 0


def test_rotate_non_negative_elements():
    s = load("13-contests/3819-rotate-non-negative-elements.py")
    assert s.rotateElements([1, -2, 3, -4], 3) == [3, -2, 1, -4]
    assert s.rotateElements([-3, -2, 7], 1) == [-3, -2, 7]
    assert s.rotateElements([5, 4, -9, 6], 2) == [6, 5, -9, 4]


def test_pythagorean_distance_nodes_in_a_tree():
    s = load("13-contests/3820-pythagorean-distance-nodes-in-a-tree.py")
    assert s.specialNodes(4, [[0, 1], [0, 2], [0, 3]], 1, 2, 3) == 3
    assert s.specialNodes(4, [[0, 1], [1, 2], [2, 3]], 0, 3, 2) == 0
    assert s.specialNodes(4, [[0, 1], [1, 2], [1, 3]], 1, 3, 0) == 1


def test_lexicographically_smallest_string_after_deleting_duplicate_characters():
    s = load(
        "13-contests/3816-lexicographically-smallest-string-after-deleting-duplicate-characters.py"
    )
    assert s.lexSmallestAfterDeletion("aaccb") == "aacb"
    assert s.lexSmallestAfterDeletion("z") == "z"


def test_find_nth_smallest_integer_with_k_one_bits():
    s = load("13-contests/3821-find-nth-smallest-integer-with-k-one-bits.py")
    assert s.nthSmallest(4, 2) == 9
    assert s.nthSmallest(3, 1) == 4


def test_minimum_k_to_reduce_array_within_limit():
    s = load("13-contests/3824-minimum-k-to-reduce-array-within-limit.py")
    assert s.minimumK([3, 7, 5]) == 3
    assert s.minimumK([1]) == 1


def test_longest_strictly_increasing_subsequence_with_non_zero_bitwise_and():
    s = load(
        "13-contests/3825-longest-strictly-increasing-subsequence-with-non-zero-bitwise-and.py"
    )
    assert s.longestSubsequence([5, 4, 7]) == 2
    assert s.longestSubsequence([2, 3, 6]) == 3
    assert s.longestSubsequence([0, 1]) == 1


def test_minimum_partition_score():
    s = load("13-contests/3826-minimum-partition-score.py")
    assert s.minPartitionScore([5, 1, 2, 1], 2) == 25
    assert s.minPartitionScore([1, 2, 3, 4], 1) == 55
    assert s.minPartitionScore([1, 1, 1], 3) == 3


def test_count_monobit_integers():
    s = load("13-contests/3827-count-monobit-integers.py")
    assert s.countMonobit(1) == 2
    assert s.countMonobit(4) == 3
    assert s.countMonobit(0) == 1


def test_final_element_after_subarray_deletions():
    s = load("13-contests/3828-final-element-after-subarray-deletions.py")
    assert s.finalElement([1, 5, 2]) == 2
    assert s.finalElement([3, 7]) == 7


def test_longest_alternating_subarray_after_removing_at_most_one_element():
    s = load(
        "13-contests/3830-longest-alternating-subarray-after-removing-at-most-one-element.py"
    )
    assert s.longestAlternating([2, 1, 3, 2]) == 4
    assert s.longestAlternating([3, 2, 1, 2, 3, 2, 1]) == 4
    assert s.longestAlternating([100000, 100000]) == 1


def test_count_dominant_indices():
    s = load("13-contests/3833-count-dominant-indices.py")
    assert s.dominantIndices([5, 4, 3]) == 2
    assert s.dominantIndices([4, 1, 2]) == 1
    assert s.dominantIndices([4, 3, 5, 4]) == 1


def test_merge_adjacent_equal_elements():
    s = load("13-contests/3834-merge-adjacent-equal-elements.py")
    assert s.mergeAdjacent([3, 1, 1, 2]) == [3, 4]
    assert s.mergeAdjacent([2, 2, 4]) == [8]
    assert s.mergeAdjacent([3, 7, 5]) == [3, 7, 5]


def test_count_subarrays_with_cost_less_than_or_equal_to_k():
    s = load("13-contests/3835-count-subarrays-with-cost-less-than-or-equal-to-k.py")
    assert s.countSubarrays([1, 3, 2], 4) == 5
    assert s.countSubarrays([5, 5, 5, 5], 0) == 10
    assert s.countSubarrays([1, 2, 3], 0) == 3


def test_maximum_score_using_exactly_k_pairs():
    s = load("13-contests/3836-maximum-score-using-exactly-k-pairs.py")
    assert s.maxScore([1, 3, 2], [4, 5, 1], 2) == 22
    assert s.maxScore([-2, 0, 5], [-3, 4, -1, 2], 2) == 26
    assert s.maxScore([-3, -2], [1, 2], 2) == -7


def test_number_of_prefix_connected_groups():
    s = load("13-contests/3839-number-of-prefix-connected-groups.py")
    assert s.prefixConnected(["apple", "apply", "banana", "bandit"], 2) == 2
    assert s.prefixConnected(["car", "cat", "cartoon"], 3) == 1
    assert s.prefixConnected(["bat", "dog", "dog", "doggy", "bat"], 3) == 2


def test_house_robber_v():
    s = load("13-contests/3840-house-robber-v.py")
    assert s.rob([1, 4, 3, 5], [1, 1, 2, 2]) == 9
    assert s.rob([3, 1, 2, 4], [2, 3, 2, 2]) == 8
    assert s.rob([10, 1, 3, 9], [1, 1, 1, 2]) == 22


def test_palindromic_path_queries_in_a_tree():
    s = load("13-contests/3841-palindromic-path-queries-in-a-tree.py")
    assert s.palindromePath(3, [[0, 1], [1, 2]], "aac", ["query 0 2", "update 1 b", "query 0 2"]) == [True, False]
    assert s.palindromePath(
        4,
        [[0, 1], [0, 2], [0, 3]],
        "abca",
        ["query 1 2", "update 0 b", "query 2 3", "update 3 a", "query 1 3"],
    ) == [False, False, True]


def test_toggle_light_bulbs():
    s = load("13-contests/3842-toggle-light-bulbs.py")
    assert s.toggleLightBulbs([10, 30, 20, 10]) == [20, 30]
    assert s.toggleLightBulbs([100, 100]) == []


def test_first_element_with_unique_frequency():
    s = load("13-contests/3843-first-element-with-unique-frequency.py")
    assert s.firstUniqueFreq([20, 10, 30, 30]) == 30
    assert s.firstUniqueFreq([20, 20, 10, 30, 30, 30]) == 20
    assert s.firstUniqueFreq([10, 10, 20, 20]) == -1


def test_longest_almost_palindromic_substring():
    s = load("13-contests/3844-longest-almost-palindromic-substring.py")
    assert s.almostPalindromic("abca") == 4
    assert s.almostPalindromic("abba") == 4
    assert s.almostPalindromic("zzabba") == 5


def test_maximum_subarray_xor_with_bounded_range():
    s = load("13-contests/3845-maximum-subarray-xor-with-bounded-range.py")
    assert s.maxXor([5, 4, 5, 6], 2) == 7
    assert s.maxXor([5, 4, 5, 6], 1) == 6


def test_find_the_score_difference_in_a_game():
    s = load("13-contests/3847-find-the-score-difference-in-a-game.py")
    assert s.scoreDifference([1, 2, 3]) == 0
    assert s.scoreDifference([2, 4, 2, 1, 2, 1]) == 4
    assert s.scoreDifference([1]) == -1


def test_check_digitorial_permutation():
    s = load("13-contests/3848-check-digitorial-permutation.py")
    assert s.isDigitorialPermutation(145) is True
    assert s.isDigitorialPermutation(10) is False


def test_maximum_bitwise_xor_after_rearrangement():
    s = load("13-contests/3849-maximum-bitwise-xor-after-rearrangement.py")
    assert s.maximumXor("101", "011") == "110"
    assert s.maximumXor("0110", "1110") == "1101"
    assert s.maximumXor("0101", "1001") == "1111"


def test_first_unique_even_element():
    s = load("13-contests/3866-first-unique-even-element.py")
    assert s.firstUniqueEven([3, 4, 2, 5, 4, 6]) == 2
    assert s.firstUniqueEven([4, 4]) == -1


def test_minimum_cost_to_equalize_arrays_using_swaps():
    s = load("13-contests/3868-minimum-cost-to-equalize-arrays-using-swaps.py")
    assert s.minCost([10, 20], [20, 10]) == 0
    assert s.minCost([10, 10], [20, 20]) == 1
    assert s.minCost([10, 20], [30, 40]) == -1


def test_count_fancy_numbers_in_a_range():
    s = load("13-contests/3869-count-fancy-numbers-in-a-range.py")
    assert s.countFancy(8, 10) == 3
    assert s.countFancy(12340, 12341) == 1
    assert s.countFancy(123456788, 123456788) == 0


def test_count_commas_in_range():
    s = load("13-contests/3870-count-commas-in-range.py")
    assert s.countCommas(1002) == 3
    assert s.countCommas(998) == 0


def test_count_commas_in_range_ii():
    s = load("13-contests/3871-count-commas-in-range-ii.py")
    assert s.countCommas(1002) == 3
    assert s.countCommas(998) == 0
    assert s.countCommas(1000) == 1


def test_longest_arithmetic_sequence_after_changing_at_most_one_element():
    s = load("13-contests/3872-longest-arithmetic-sequence-after-changing-at-most-one-element.py")
    assert s.longestArithmetic([9, 7, 5, 10, 1]) == 5
    assert s.longestArithmetic([1, 2, 6, 7]) == 3


def test_minimum_capacity_box():
    s = load("13-contests/3861-minimum-capacity-box.py")
    assert s.minimumIndex([1, 5, 3, 7], 3) == 2
    assert s.minimumIndex([3, 5, 4, 3], 2) == 0
    assert s.minimumIndex([4], 5) == -1


def test_find_the_smallest_balanced_index():
    s = load("13-contests/3862-find-the-smallest-balanced-index.py")
    assert s.smallestBalancedIndex([2, 1, 2]) == 1
    assert s.smallestBalancedIndex([2, 8, 2, 2, 5]) == 2
    assert s.smallestBalancedIndex([1]) == -1


def test_minimum_operations_to_sort_a_string():
    s = load("13-contests/3863-minimum-operations-to-sort-a-string.py")
    assert s.minOperations("dog") == 1
    assert s.minOperations("card") == 2
    assert s.minOperations("gf") == -1


def test_minimum_cost_to_partition_a_binary_string():
    s = load("13-contests/3864-minimum-cost-to-partition-a-binary-string.py")
    assert s.minCost("1010", 2, 1) == 6
    assert s.minCost("1010", 3, 10) == 12
    assert s.minCost("00", 1, 2) == 2


def test_maximum_points_activated_with_one_addition():
    s = load("13-contests/3873-maximum-points-activated-with-one-addition.py")
    assert s.maxActivated([[1, 1], [1, 2], [2, 2]]) == 4
    assert s.maxActivated([[2, 2], [1, 1], [3, 3]]) == 3
    assert s.maxActivated([[2, 3], [2, 2], [1, 1], [4, 5]]) == 4
    assert s.maxActivated([[0, 0]]) == 2


def test_smallest_pair_with_different_frequencies():
    s = load("13-contests/3852-smallest-pair-with-different-frequencies.py")
    assert s.minDistinctFreqPair([1, 1, 2, 2, 3, 4]) == [1, 3]
    assert s.minDistinctFreqPair([1, 5]) == [-1, -1]
    assert s.minDistinctFreqPair([7]) == [-1, -1]


def test_merge_close_characters():
    s = load("13-contests/3853-merge-close-characters.py")
    assert s.mergeCharacters("abca", 3) == "abc"
    assert s.mergeCharacters("aabca", 2) == "abca"
    assert s.mergeCharacters("yybyzybz", 2) == "ybzybz"


def test_minimum_operations_to_make_array_parity_alternating():
    s = load("13-contests/3854-minimum-operations-to-make-array-parity-alternating.py")
    assert s.makeParityAlternating([-2, -3, 1, 4]) == [2, 6]
    assert s.makeParityAlternating([0, 2, -2]) == [1, 3]
    assert s.makeParityAlternating([7]) == [0, 0]


def test_count_sequences_to_k():
    s = load("13-contests/3850-count-sequences-to-k.py")
    assert s.countSequences([2, 3, 2], 6) == 2
    assert s.countSequences([4, 6, 3], 2) == 2
    assert s.countSequences([1, 5], 1) == 3


def test_sum_of_k_digit_numbers_in_a_range():
    s = load("13-contests/3855-sum-of-k-digit-numbers-in-a-range.py")
    assert s.sumOfNumbers(1, 2, 2) == 66
    assert s.sumOfNumbers(0, 1, 3) == 444
    assert s.sumOfNumbers(5, 5, 10) == 555555520


def test_trim_trailing_vowels():
    s = load("13-contests/3856-trim-trailing-vowels.py")
    assert s.trimTrailingVowels("idea") == "id"
    assert s.trimTrailingVowels("day") == "day"
    assert s.trimTrailingVowels("aeiou") == ""


def test_minimum_bitwise_or_from_grid():
    s = load("13-contests/3858-minimum-bitwise-or-from-grid.py")
    assert s.minimumOR([[1, 5], [2, 4]]) == 3
    assert s.minimumOR([[3, 5], [6, 4]]) == 5
    assert s.minimumOR([[7, 9, 8]]) == 7


def test_count_subarrays_with_k_distinct_integers():
    s = load("13-contests/3859-count-subarrays-with-k-distinct-integers.py")
    assert s.countSubarrays([1, 2, 1, 2, 2], 2, 2) == 2
    assert s.countSubarrays([3, 1, 2, 4], 2, 1) == 3


def test_construct_uniform_parity_array_ii():
    s = load("13-contests/3876-construct-uniform-parity-array-ii.py")
    assert s.uniformArray([1, 4, 7]) is True
    assert s.uniformArray([2, 3]) is False
    assert s.uniformArray([4, 6]) is True


def test_minimum_removals_to_achieve_target_xor():
    s = load("13-contests/3877-minimum-removals-to-achieve-target-xor.py")
    assert s.minRemovals([1, 2, 3], 2) == 1
    assert s.minRemovals([2, 4], 1) == -1
    assert s.minRemovals([7], 7) == 0


def test_count_good_subarrays():
    s = load("13-contests/3878-count-good-subarrays.py")
    assert s.countGoodSubarrays([4, 2, 3]) == 4
    assert s.countGoodSubarrays([1, 3, 1]) == 6


def test_minimum_absolute_difference_between_two_values():
    s = load(
        "13-contests/3880-minimum-absolute-difference-between-two-values.py"
    )
    assert s.minAbsoluteDifference([1, 0, 0, 2, 0, 1]) == 2
    assert s.minAbsoluteDifference([1, 0, 1, 0]) == -1


def test_direction_assignments_with_exactly_k_visible_people():
    s = load("13-contests/3881-direction-assignments-with-exactly-k-visible-people.py")
    assert s.countVisiblePeople(3, 1, 0) == 2
    assert s.countVisiblePeople(3, 2, 1) == 4
    assert s.countVisiblePeople(1, 0, 0) == 2


def test_minimum_xor_path_in_a_grid():
    s = load("13-contests/3882-minimum-xor-path-in-a-grid.py")
    assert s.minCost([[1, 2], [3, 4]]) == 6
    assert s.minCost([[6, 7], [5, 8]]) == 9
    assert s.minCost([[2, 7, 5]]) == 0


def test_count_non_decreasing_arrays_with_given_digit_sums():
    s = load(
        "13-contests/3883-count-non-decreasing-arrays-with-given-digit-sums.py"
    )
    assert s.countArrays([25, 1]) == 6
    assert s.countArrays([1]) == 4
    assert s.countArrays([2, 49, 23]) == 0


def test_sum_of_sortable_integers():
    s = load("13-contests/3886-sum-of-sortable-integers.py")
    assert s.sortableIntegers([3, 1, 2]) == 3
    assert s.sortableIntegers([7, 6, 5]) == 0
    assert s.sortableIntegers([5, 8]) == 3


def test_incremental_even_weighted_cycle_queries():
    s = load("13-contests/3887-incremental-even-weighted-cycle-queries.py")
    assert s.numberOfEdgesAdded(3, [[0, 1, 1], [1, 2, 1], [0, 2, 1]]) == 2
    assert s.numberOfEdgesAdded(3, [[0, 1, 1], [1, 2, 1], [0, 2, 0]]) == 3


def test_mirror_frequency_distance():
    s = load("13-contests/3889-mirror-frequency-distance.py")
    assert s.mirrorFrequency("ab1z9") == 3
    assert s.mirrorFrequency("4m7n") == 2
    assert s.mirrorFrequency("byby") == 0


def test_integers_with_multiple_sum_of_two_cubes():
    s = load("13-contests/3890-integers-with-multiple-sum-of-two-cubes.py")
    assert s.findGoodIntegers(4104) == [1729, 4104]
    assert s.findGoodIntegers(578) == []


def test_minimum_increase_to_maximize_special_indices():
    s = load("13-contests/3891-minimum-increase-to-maximize-special-indices.py")
    assert s.minIncrease([1, 2, 2]) == 1
    assert s.minIncrease([2, 1, 1, 3]) == 2
    assert s.minIncrease([5, 2, 1, 4, 3]) == 4


def test_minimum_operations_to_achieve_at_least_k_peaks():
    s = load("13-contests/3892-minimum-operations-to-achieve-at-least-k-peaks.py")
    assert s.minOperations([2, 1, 2], 1) == 1
    assert s.minOperations([4, 5, 3, 6], 2) == 0
    assert s.minOperations([3, 7, 3], 2) == -1


def test_minimum_operations_to_transform_array_into_alternating_prime():
    s = load(
        "13-contests/3896-minimum-operations-to-transform-array-into-alternating-prime.py"
    )
    assert s.minOperations([1, 2, 3, 4]) == 3
    assert s.minOperations([5, 6, 7, 8]) == 0
    assert s.minOperations([4, 4]) == 1


def test_maximum_value_of_concatenated_binary_segments():
    s = load("13-contests/3897-maximum-value-of-concatenated-binary-segments.py")
    assert s.maxValue([1, 2], [1, 0]) == 14
    assert s.maxValue([3, 1], [0, 3]) == 120


def test_angles_of_a_triangle():
    s = load("13-contests/3899-angles-of-a-triangle.py")
    got = s.internalAngles([3, 4, 5])
    exp = [36.86990, 53.13010, 90.00000]
    assert len(got) == 3
    assert all(abs(a - b) < 1e-5 for a, b in zip(got, exp))
    assert s.internalAngles([2, 4, 2]) == []


def test_longest_balanced_substring_after_one_swap():
    s = load("13-contests/3900-longest-balanced-substring-after-one-swap.py")
    assert s.longestBalanced("100001") == 4
    assert s.longestBalanced("111") == 0


def test_good_subsequence_queries():
    s = load("13-contests/3901-good-subsequence-queries.py")
    assert s.countGoodSubseq([4, 8, 12, 16], 2, [[0, 3], [2, 6]]) == 1
    assert s.countGoodSubseq([4, 5, 7, 8], 3, [[0, 6], [1, 9], [2, 3]]) == 2
    assert s.countGoodSubseq([5, 7, 9], 2, [[1, 4], [2, 8]]) == 0


def test_smallest_stable_index_i():
    s = load("13-contests/3903-smallest-stable-index-i.py")
    assert s.firstStableIndex([5, 0, 1, 4], 3) == 3
    assert s.firstStableIndex([3, 2, 1], 1) == -1
    assert s.firstStableIndex([0], 0) == 0


def test_multi_source_flood_fill():
    s = load("13-contests/3905-multi-source-flood-fill.py")
    assert s.colorGrid(3, 3, [[0, 0, 1], [2, 2, 2]]) == [[1, 1, 2], [1, 2, 2], [2, 2, 2]]
    assert s.colorGrid(3, 3, [[0, 1, 3], [1, 1, 5]]) == [[3, 3, 3], [5, 5, 5], [5, 5, 5]]
    assert s.colorGrid(2, 2, [[1, 1, 5]]) == [[5, 5], [5, 5]]


def test_count_connected_subgraphs_with_even_node_sum():
    s = load("13-contests/3910-count-connected-subgraphs-with-even-node-sum.py")
    assert s.evenSumSubgraphs([1, 0, 1], [[0, 1], [1, 2]]) == 2
    assert s.evenSumSubgraphs([1], []) == 0


def test_compare_sums_of_bitonic_parts():
    s = load("13-contests/3909-compare-sums-of-bitonic-parts.py")
    assert s.compareBitonicSums([1, 3, 2, 1]) == 1
    assert s.compareBitonicSums([2, 4, 5, 2]) == 0
    assert s.compareBitonicSums([1, 2, 4, 3]) == -1


def test_valid_digit_number():
    s = load("13-contests/3908-valid-digit-number.py")
    assert s.validDigit(101, 0) is True
    assert s.validDigit(232, 2) is False
    assert s.validDigit(5, 1) is False


def test_count_good_integers_on_a_grid_path():
    s = load("13-contests/3906-count-good-integers-on-a-grid-path.py")
    assert s.countGoodIntegersOnPath(8, 10, "DDDRRR") == 2
    assert s.countGoodIntegersOnPath(123456789, 123456790, "DDRRDR") == 1
    assert (
        s.countGoodIntegersOnPath(1288561398769758, 1288561398769758, "RRRDDD")
        == 0
    )


def test_maximum_sum_of_alternating_subsequence_distance_k():
    s = load(
        "13-contests/3915-maximum-sum-of-alternating-subsequence-with-distance-at-least-k.py"
    )
    assert s.maxAlternatingSum([5, 4, 2], 2) == 7
    assert s.maxAlternatingSum([3, 5, 4, 2, 4], 1) == 14
    assert s.maxAlternatingSum([5], 1) == 5


def test_kth_smallest_remaining_even_integer_subarray_queries():
    s = load(
        "13-contests/3911-k-th-smallest-remaining-even-integer-in-subarray-queries.py"
    )
    assert s.kthRemainingInteger(
        [1, 4, 7], [[0, 2, 1], [1, 1, 2], [0, 0, 3]]
    ) == [2, 6, 6]
    assert s.kthRemainingInteger(
        [2, 5, 8], [[0, 1, 2], [1, 2, 1], [0, 2, 4]]
    ) == [6, 2, 12]
    assert s.kthRemainingInteger([3, 6], [[0, 1, 1], [1, 1, 3]]) == [2, 8]


def test_minimum_operations_to_make_array_non_decreasing():
    s = load(
        "13-contests/3914-minimum-operations-to-make-array-non-decreasing.py"
    )
    assert s.minOperations([3, 3, 2, 1]) == 2
    assert s.minOperations([5, 1, 2, 3]) == 4
    assert s.minOperations([1, 2, 3]) == 0


def test_sort_vowels_by_frequency():
    s = load("13-contests/3913-sort-vowels-by-frequency.py")
    assert s.sortVowels("leetcode") == "leetcedo"
    assert s.sortVowels("aeiaaioooa") == "aaaaoooiie"
    assert s.sortVowels("baeiou") == "baeiou"


def test_valid_elements_in_an_array():
    s = load("13-contests/3912-valid-elements-in-an-array.py")
    assert s.findValidElements([1, 2, 4, 2, 3, 2]) == [1, 2, 4, 3, 2]
    assert s.findValidElements([5, 5, 5, 5]) == [5, 5]
    assert s.findValidElements([1]) == [1]


def test_minimum_flips_to_make_binary_string_coherent():
    s = load("13-contests/3922-minimum-flips-to-make-binary-string-coherent.py")
    assert s.minFlips("1010") == 1
    assert s.minFlips("0110") == 1
    assert s.minFlips("1000") == 0


def test_count_indices_with_opposite_parity():
    s = load("13-contests/3917-count-indices-with-opposite-parity.py")
    assert s.countOppositeParity([1, 2, 3, 4]) == [2, 1, 1, 0]
    assert s.countOppositeParity([1]) == [0]


def test_minimum_cost_to_move_between_indices():
    s = load("13-contests/3919-minimum-cost-to-move-between-indices.py")
    assert s.minCost([-5, -2, 3], [[0, 2], [2, 0], [1, 2]]) == [6, 2, 5]
    assert s.minCost([0, 2, 3, 9], [[3, 0], [1, 2], [2, 0]]) == [4, 1, 3]


def test_maximize_fixed_points_after_deletions():
    s = load("13-contests/3920-maximize-fixed-points-after-deletions.py")
    assert s.maxFixedPoints([0, 2, 1]) == 2
    assert s.maxFixedPoints([3, 1, 2]) == 2
    assert s.maxFixedPoints([1, 0, 1, 2]) == 3


def test_score_validator():
    s = load("13-contests/3921-score-validator.py")
    assert s.scoreValidator(["1", "4", "W", "6", "WD"]) == [12, 1]
    assert s.scoreValidator(["WD", "NB", "0", "4", "4"]) == [10, 0]
    assert s.scoreValidator(["W"] * 11) == [0, 10]


def test_minimum_generations_to_target_point():
    s = load("13-contests/3923-minimum-generations-to-target-point.py")
    assert s.minGenerations([[0, 0, 0], [6, 6, 6]], [3, 3, 3]) == 1
    assert s.minGenerations([[0, 0, 0], [5, 5, 5]], [1, 1, 1]) == 2
    assert s.minGenerations([[0, 0, 0], [2, 2, 2], [3, 3, 3]], [2, 2, 2]) == 0
    assert s.minGenerations([[1, 2, 3]], [5, 5, 5]) == -1


def test_minimum_threshold_path_with_limited_heavy_edges():
    s = load(
        "13-contests/3924-minimum-threshold-path-with-limited-heavy-edges.py"
    )
    assert (
        s.minimumThreshold(
            6,
            [[0, 1, 5], [1, 2, 3], [3, 4, 4], [4, 5, 1], [1, 4, 2]],
            0,
            3,
            1,
        )
        == 4
    )
    assert (
        s.minimumThreshold(
            6, [[0, 1, 3], [1, 2, 4], [3, 4, 5], [4, 5, 6]], 0, 4, 1
        )
        == -1
    )
    assert (
        s.minimumThreshold(
            4, [[0, 1, 2], [1, 2, 2], [2, 3, 2], [3, 0, 2]], 0, 0, 0
        )
        == 0
    )


def test_count_valid_word_occurrences():
    s = load("13-contests/3926-count-valid-word-occurrences.py")
    assert s.countWordOccurrences(
        ["hello wor", "ld hello"], ["hello", "world", "wor"]
    ) == [2, 1, 0]
    assert s.countWordOccurrences(
        ["a-b a--b ", "a-", "b"], ["a-b", "a", "b"]
    ) == [2, 1, 1]
    assert s.countWordOccurrences(
        ["-cat dog- mouse"], ["cat", "dog", "mouse", "cat-dog"]
    ) == [1, 1, 1, 0]


def test_minimize_array_sum_using_divisible_replacements():
    s = load(
        "13-contests/3927-minimize-array-sum-using-divisible-replacements.py"
    )
    assert s.minArraySum([3, 6, 2]) == 7
    assert s.minArraySum([4, 2, 8, 3]) == 9
    assert s.minArraySum([7, 5, 9]) == 21


def test_minimum_cost_to_buy_apples_ii():
    s = load("13-contests/3928-minimum-cost-to-buy-apples-ii.py")

    assert s.minCost(2, [8, 3], [[0, 1, 1, 2]]) == [6, 3]
    assert s.minCost(3, [9, 4, 6], [[0, 1, 1, 3], [1, 2, 4, 2]]) == [8, 4, 6]
    assert s.minCost(
        3, [10, 11, 1], [[0, 2, 1, 3], [1, 2, 3, 4], [0, 1, 5, 2]]
    ) == [5, 11, 1]


def test_minimum_swaps_to_move_zeros_to_end():
    s = load("13-contests/3936-minimum-swaps-to-move-zeros-to-end.py")
    assert s.minimumSwaps([0, 1, 0, 3, 12]) == 2
    assert s.minimumSwaps([0, 1, 0, 2]) == 1
    assert s.minimumSwaps([1, 2, 0]) == 0


def test_check_adjacent_digit_differences():
    s = load("13-contests/3931-check-adjacent-digit-differences.py")
    assert s.isAdjacentDiffAtMostTwo("132") is True
    assert s.isAdjacentDiffAtMostTwo("129") is False


def test_count_k_th_roots_in_a_range():
    s = load("13-contests/3932-count-k-th-roots-in-a-range.py")
    assert s.countKthRoots(1, 9, 3) == 2
    assert s.countKthRoots(8, 30, 2) == 3


def test_largest_local_values_in_a_matrix_ii():
    s = load("13-contests/3933-largest-local-values-in-a-matrix-ii.py")
    assert (
        s.countLocalMaximums(
            [
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 2, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
            ]
        )
        == 1
    )
    assert s.countLocalMaximums([[1, 2], [3, 4]]) == 1
    assert s.countLocalMaximums([[1, 0, 1], [0, 1, 0], [1, 0, 1]]) == 5
    assert s.countLocalMaximums([[1, 1], [1, 1]]) == 4


def test_smallest_unique_subarray():
    s = load("13-contests/3934-smallest-unique-subarray.py")
    assert s.smallestUniqueSubarray([3, 3, 3]) == 3
    assert s.smallestUniqueSubarray([2, 1, 2, 3, 3]) == 1
    assert s.smallestUniqueSubarray([1, 1, 2, 2, 1]) == 2


def test_count_non_adjacent_subsets_in_a_rooted_tree():
    s = load("13-contests/3939-count-non-adjacent-subsets-in-a-rooted-tree.py")
    assert s.countValidSubsets([-1, 0, 1], [1, 2, 3], 3) == 1
    assert s.countValidSubsets([-1, 0, 0, 0], [2, 1, 2, 1], 3) == 2


def test_limit_occurrences_in_sorted_array():
    s = load("13-contests/3940-limit-occurrences-in-sorted-array.py")
    assert s.limitOccurrences([1, 1, 1, 2, 2, 3], 2) == [1, 1, 2, 2, 3]
    assert s.limitOccurrences([1, 2, 3], 1) == [1, 2, 3]


def test_password_strength():
    s = load("13-contests/3941-password-strength.py")
    assert s.passwordStrength("aA1!") == 11
    assert s.passwordStrength("bbB11#") == 11


def test_minimum_operations_to_sort_a_permutation():
    s = load("13-contests/3942-minimum-operations-to-sort-a-permutation.py")
    assert s.minOperations([0, 2, 1]) == 2
    assert s.minOperations([1, 0, 2]) == 2
    assert s.minOperations([2, 0, 1, 3]) == -1
    assert s.minOperations([0, 1, 2]) == 0


def test_minimum_operations_to_make_array_modulo_alternating_i():
    s = load(
        "13-contests/3937-minimum-operations-to-make-array-modulo-alternating-i.py"
    )
    assert s.minOperations([1, 4, 2, 8], 3) == 2
    assert s.minOperations([1, 1, 1], 3) == 1


def test_maximum_path_intersection_sum_in_a_grid():
    s = load("13-contests/3938-maximum-path-intersection-sum-in-a-grid.py")
    assert (
        s.maxScore(
            [
                [1, 2, 0, -3],
                [1, -2, 1, 0],
                [-4, 2, -1, 3],
                [3, -3, 3, -2],
                [-1, -5, 0, 1],
            ]
        )
        == 4
    )
    assert s.maxScore([[4, -2, -3], [-1, -3, -1], [-4, 2, -1]]) == 3


def test_maximum_score_with_co_prime_element():
    s = load("13-contests/3953-maximum-score-with-co-prime-element.py")
    assert s.maxScore([3, 4, 6], 5) == 4
    assert s.maxScore([1, 2, 3], 4) == 3
    assert s.maxScore([2, 2], 1) == 1


def test_sum_of_compatible_numbers_in_range_i():
    s = load("13-contests/3954-sum-of-compatible-numbers-in-range-i.py")
    assert s.sumOfGoodIntegers(2, 3) == 10
    assert s.sumOfGoodIntegers(5, 1) == 0


def test_valid_binary_strings_with_cost_limit():
    s = load("13-contests/3955-valid-binary-strings-with-cost-limit.py")
    assert sorted(s.generateValidStrings(3, 1)) == ["000", "010", "100"]
    assert sorted(s.generateValidStrings(1, 0)) == ["0", "1"]


def test_maximum_total_value():
    s = load("13-contests/3971-maximum-total-value.py")
    assert s.maxTotalValue([6, 5, 4], [2, 1, 1], 4) == 19
    assert s.maxTotalValue([7, 2, 2], [3, 2, 1], 2) == 11
    assert s.maxTotalValue([4, 3], [5, 4], 5) == 7


def test_maximum_total_sum_of_k_selected_elements():
    s = load("13-contests/3974-maximum-total-sum-of-k-selected-elements.py")
    assert s.maxSum([6, 1, 2, 9], 3, 2) == 26
    assert s.maxSum([3, 7, 5, 2], 2, 4) == 43
    assert s.maxSum([4, 4], 1, 1) == 4


def test_filter_occupied_intervals():
    s = load("13-contests/3975-filter-occupied-intervals.py")
    assert s.filterOccupiedIntervals(
        [[2, 6], [4, 8], [10, 10], [10, 12], [14, 16]], 7, 11
    ) == [[2, 6], [12, 12], [14, 16]]
    assert s.filterOccupiedIntervals([[1, 5], [2, 3]], 3, 8) == [[1, 2]]


def test_unique_middle_element():
    s = load("13-contests/3978-unique-middle-element.py")
    assert s.isMiddleElementUnique([1, 2, 3]) is True
    assert s.isMiddleElementUnique([1, 2, 2]) is False


def test_maximum_valid_pair_sum():
    s = load("13-contests/3979-maximum-valid-pair-sum.py")
    assert s.maxValidPairSum([1, 3, 5, 2, 8], 2) == 13
    assert s.maxValidPairSum([5, 1, 9], 1) == 14


def test_maximum_subarray_sum_after_multiplier():
    s = load("13-contests/3976-maximum-subarray-sum-after-multiplier.py")
    assert s.maxSubarraySum([1, -2, 3, 4, -5], 2) == 14
    assert s.maxSubarraySum([-5, -4, -3], 2) == -1


def test_minimum_time_to_reach_target_with_limited_power():
    s = load(
        "13-contests/3977-minimum-time-to-reach-target-with-limited-power.py"
    )
    assert s.minTimeMaxPower(
        5,
        [[0, 1, 1], [1, 4, 1], [0, 2, 1], [2, 3, 1], [3, 4, 1]],
        4,
        [2, 3, 1, 1, 1],
        0,
        4,
    ) == [3, 0]
    assert s.minTimeMaxPower(
        3, [[0, 1, 2], [1, 2, 2], [2, 0, 2]], 3, [1, 1, 1], 1, 1
    ) == [0, 3]
    assert s.minTimeMaxPower(
        4, [[0, 1, 3], [2, 3, 4]], 3, [1, 1, 1, 1], 0, 3
    ) == [-1, -1]


def test_minimum_operations_to_transform_binary_string():
    s = load("13-contests/3980-minimum-operations-to-transform-binary-string.py")
    assert s.minOperations("11", "00") == 1
    assert s.minOperations("01", "10") == 3
    assert s.minOperations("1", "0") == -1


def test_count_distinct_ways_to_form_target_from_two_strings():
    s = load(
        "13-contests/3981-count-distinct-ways-to-form-target-from-two-strings.py"
    )
    assert s.interleaveCharacters("abc", "bac", "abc") == 5
    assert s.interleaveCharacters("cd", "cd", "ccd") == 4
    assert s.interleaveCharacters("xy", "xy", "xyxy") == 2
    assert s.interleaveCharacters("ab", "cde", "ace") == 1


def test_sum_of_integers_with_maximum_digit_range():
    s = load("13-contests/3982-sum-of-integers-with-maximum-digit-range.py")
    assert s.maxDigitRange([5724, 111, 350]) == 6074
    assert s.maxDigitRange([90, 900]) == 990


def test_subsequence_after_one_replacement():
    s = load("13-contests/3983-subsequence-after-one-replacement.py")
    assert s.canMakeSubsequence("cat", "chat") is True
    assert s.canMakeSubsequence("plane", "apple") is False
    assert s.canMakeSubsequence("a", "b") is True


def test_divisible_game():
    s = load("13-contests/3984-divisible-game.py")
    assert s.divisibleGame([1, 4, 6, 8]) == 36
    assert s.divisibleGame([2, 1, 2]) == 6
    assert s.divisibleGame([1]) == 1000000005


def test_palindromic_subarray_sum():
    s = load("13-contests/3985-palindromic-subarray-sum.py")
    assert s.getSum([10, 10]) == 20
    assert s.getSum([1, 2, 3, 2, 1, 5, 6]) == 9
    assert s.getSum([7, 1, 2, 1, 7, 3, 4, 3, 4]) == 18
    assert s.getSum([1, 2, 3, 4, 5]) == 5
    assert s.getSum([1000]) == 1000


def test_number_of_elapsed_seconds_between_two_times():
    s = load("13-contests/3986-number-of-elapsed-seconds-between-two-times.py")
    assert s.secondsBetweenTimes("01:00:00", "01:00:25") == 25
    assert s.secondsBetweenTimes("12:34:56", "13:00:00") == 1504


def test_minimum_total_cost_to_process_all_elements():
    s = load("13-contests/3987-minimum-total-cost-to-process-all-elements.py")
    assert s.minimumCost([1, 2, 3, 4], 4) == 3
    assert s.minimumCost([1, 1, 7, 14], 4) == 15
    assert s.minimumCost([1, 2, 3, 4], 10) == 0


def test_count_valid_sequences():
    s = load("13-contests/4002-count-valid-sequences.py")
    assert s.countValidSequences(5, 3) == 3
    assert s.countValidSequences(3, 2) == 2
    assert s.countValidSequences(5, 5) == 0


def test_minimum_cost_path_with_alternating_directions_iii():
    s = load("13-contests/4003-minimum-cost-path-with-alternating-directions-iii.py")
    assert s.minCost(2, 2, [[5, 3], [1, 4]]) == 8
    assert s.minCost(2, 2, [[0, 7], [3, 2]]) == 7
    assert s.minCost(2, 3, [[8, 0, 9], [7, 4, 1]]) == 12


def test_check_ascii_palindromic():
    s = load("13-contests/4030-check-ascii-palindromic.py")
    assert s.isPalindromic("ff") is True
    assert s.isPalindromic("leet") is False


def test_find_all_numbers_disappeared_in_an_array_ii():
    s = load("13-contests/4031-find-all-numbers-disappeared-in-an-array-ii.py")
    assert s.findDisappearedNumbers([3, 9, 7], 1, 12) == [
        [1, 2],
        [4, 6],
        [8, 8],
        [10, 12],
    ]
    assert s.findDisappearedNumbers([1, 1], 5, 7) == [[5, 7]]
    assert s.findDisappearedNumbers([2, 3, 5], 2, 3) == []


def test_longest_subarray_with_at_most_k_distinct_prime_factors():
    s = load(
        "13-contests/4032-longest-subarray-with-at-most-k-distinct-prime-factors.py"
    )
    assert s.longestSubarray([7, 6, 10, 12, 11], 3) == 3
    assert s.longestSubarray([4, 6, 9, 18], 4) == 4
    assert s.longestSubarray([6, 10, 15], 2) == 1


def test_valid_k_unique_subarrays_i():
    s = load("13-contests/4033-valid-k-unique-subarrays-i.py")
    assert s.validSubarrays([1, 2, 2, 1], 2, [[0, 1], [0, 3], [1, 2]]) == [
        False,
        True,
        False,
    ]
    assert s.validSubarrays([3, 3, 3], 1, [[1, 2], [0, 2]]) == [True, False]


def test_lexicographically_largest_string_after_pair_transformations():
    s = load(
        "13-contests/4036-lexicographically-largest-string-after-pair-transformations.py"
    )
    assert s.largestString([2, 5, 7]) == ["b", "ca", "cba"]
    assert s.largestString([3, 9, 1]) == ["ba", "da", "a"]


def test_minimum_bishop_moves_to_reach_target():
    s = load("13-contests/4034-minimum-bishop-moves-to-reach-target.py")
    assert s.minBishopMoves([8, 1], [1, 8]) == 1
    assert s.minBishopMoves([4, 2], [1, 3]) == 2
    assert s.minBishopMoves([1, 1], [3, 4]) == -1


def test_maximum_valid_split_positions_i():
    s = load("13-contests/4035-maximum-valid-split-positions-i.py")
    assert s.maxValidSplits([10, 30, 15, 10]) == 2
    assert s.maxValidSplits([2, 10, 14]) == 1
    assert s.maxValidSplits([2, 4]) == 0


def test_maximum_valid_split_positions_ii():
    s = load("13-contests/4037-maximum-valid-split-positions-ii.py")
    assert s.maxValidSplits([10, 30, 15, 10]) == 2
    assert s.maxValidSplits([2, 10, 14]) == 1
    assert s.maxValidSplits([2, 4]) == 0


def test_create_grid_with_exactly_k_paths_i():
    s = load("13-contests/3988-create-grid-with-exactly-k-paths-i.py")

    def count_paths(g):
        if not g:
            return None
        m, n = len(g), len(g[0])
        if g[0][0] == "#" or g[m - 1][n - 1] == "#":
            return 0
        dp = [[0] * n for _ in range(m)]
        dp[0][0] = 1
        for i in range(m):
            for j in range(n):
                if g[i][j] == "#" or (i == 0 and j == 0):
                    continue
                dp[i][j] = (dp[i - 1][j] if i else 0) + (
                    dp[i][j - 1] if j else 0
                )
        return dp[m - 1][n - 1]

    g1 = s.createGrid(2, 3, 2)
    assert count_paths(g1) == 2
    g2 = s.createGrid(3, 3, 4)
    assert count_paths(g2) == 4
    assert s.createGrid(1, 4, 2) == []


def test_maximum_consistent_columns_in_a_grid():
    s = load("13-contests/3989-maximum-consistent-columns-in-a-grid.py")
    assert s.maxConsistentColumns([[-2, 0, 3]], 2) == 2
    assert s.maxConsistentColumns([[1, -1, 1], [2, 2, 2]], 1) == 2
    assert s.maxConsistentColumns([[-5, 5]], 9) == 1


def test_rearrange_string_to_avoid_character_pair():
    from collections import Counter

    s = load("13-contests/3992-rearrange-string-to-avoid-character-pair.py")

    def valid(src, x, y):
        out = s.rearrangeString(src, x, y)
        if Counter(out) != Counter(src):
            return False
        last_y = max((i for i, ch in enumerate(out) if ch == y), default=-1)
        first_x = min((i for i, ch in enumerate(out) if ch == x), default=len(out))
        return last_y < first_x

    assert valid("aabc", "a", "c")
    assert valid("dcab", "d", "b")
    assert valid("axe", "o", "x")


def test_maximum_value_of_an_alternating_sequence():
    s = load("13-contests/3993-maximum-value-of-an-alternating-sequence.py")
    assert s.maximumValue(4, 3, 5) == 12
    assert s.maximumValue(2, 4, 3) == 7
    assert s.maximumValue(1, 9, 5) == 9


def test_minimum_adjacent_swaps_to_partition_array():
    s = load("13-contests/3994-minimum-adjacent-swaps-to-partition-array.py")
    assert s.minAdjacentSwaps([1, 3, 2, 4, 5, 6], 3, 4) == 1
    assert s.minAdjacentSwaps([9, 7, 5, 3], 4, 8) == 5
    assert s.minAdjacentSwaps([3, 7, 5, 9], 4, 8) == 0


def test_minimum_cost_to_convert_string_iii():
    s = load("13-contests/3995-minimum-cost-to-convert-string-iii.py")
    assert s.minCost("hello", "world", [["he", "wo"], ["llo", "rld"]], [3, 4]) == 7
    assert s.minCost("cat", "dog", [["c*t", "dog"]], [2]) == 3
    assert s.minCost("test", "next", [["*e*t", "next"]], [4]) == 6
    assert s.minCost("ab", "bc", [["a*", "bd"]], [9]) == -1


def test_largest_integer_with_given_digit_sum():
    s = load("13-contests/4000-largest-integer-with-given-digit-sum.py")
    assert s.largestInteger(2, 9) == 90
    assert s.largestInteger(2, 19) == -1
    assert s.largestInteger(5, 0) == 0


def test_aggregate_two_time_series():
    s = load("13-contests/4001-aggregate-two-time-series.py")
    assert s.aggregateTimeSeries([[1, 3], [4, 1]], [[2, 2], [5, 2]]) == [[1, 5], [2, 3], [4, 3], [5, 2]]
    assert s.aggregateTimeSeries([[1, 5], [3, 1]], [[2, 2]]) == [[1, 7], [2, 3], [3, 1]]
    assert s.aggregateTimeSeries([[1, 5]], [[1000000000, 2]]) == [[1, 7], [1000000000, 2]]


def test_even_number_of_knight_moves():
    s = load("13-contests/3996-even-number-of-knight-moves.py")
    assert s.canReach([1, 1], [2, 2]) is True
    assert s.canReach([4, 5], [6, 6]) is False


def test_count_dominant_nodes_in_a_binary_tree():
    path = SOL / "13-contests/3997-count-dominant-nodes-in-a-binary-tree.py"
    spec = importlib.util.spec_from_file_location("dominant_nodes", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)

    def build(values):
        nodes = [None if v is None else mod.TreeNode(v) for v in values]
        kids = nodes[::-1]
        root = kids.pop()
        for node in nodes:
            if node:
                if kids:
                    node.left = kids.pop()
                if kids:
                    node.right = kids.pop()
        return root

    s = mod.Solution()
    assert s.countDominantNodes(build([5, 3, 8, 2, 4, 7, 1])) == 5
    assert s.countDominantNodes(build([1, 2, 3, 1, 2])) == 4


def test_transform_binary_string_using_subsequence_sort():
    s = load("13-contests/3998-transform-binary-string-using-subsequence-sort.py")
    assert s.transformStr("101", ["1?1", "0?1", "0?0"]) == [True, True, False]
    assert s.transformStr("1100", ["0011", "11?1", "1?1?"]) == [
        True,
        False,
        True,
    ]
    assert s.transformStr("1010", ["0011"]) == [True]


def test_minimum_number_of_string_groups_through_transformations():
    s = load(
        "13-contests/3999-minimum-number-of-string-groups-through-transformations.py"
    )
    assert s.minimumGroups(["ntgwz", "zwntg"]) == 1
    assert s.minimumGroups(["abc", "cab", "bac", "acb", "bca", "cba"]) == 3
    assert s.minimumGroups(
        ["leet", "abb", "bab", "deed", "edde", "code", "bba"]
    ) == 5


def test_max_sum_m_non_overlapping_subarrays_i():
    s = load("13-contests/3956-maximum-sum-of-m-non-overlapping-subarrays-i.py")
    assert s.maximumSum([4, 1, -5, 2], 2, 1, 3) == 7
    assert s.maximumSum([1, 0, 3, 4], 2, 1, 2) == 8
    assert s.maximumSum([-1, 7, -4], 1, 2, 3) == 6
    assert s.maximumSum([-3, -4, -1], 2, 1, 2) == -1


def test_max_sum_m_non_overlapping_subarrays_ii():
    s = load("13-contests/3957-maximum-sum-of-m-non-overlapping-subarrays-ii.py")
    assert s.maximumSum([4, 1, -5, 2], 2, 1, 3) == 7
    assert s.maximumSum([1, 0, 3, 4], 2, 1, 2) == 8
    assert s.maximumSum([-1, 7, -4], 1, 2, 3) == 6
    assert s.maximumSum([-3, -4, -1], 2, 1, 2) == -1


def test_frequency_balance_subarray():
    s = load("13-contests/3960-frequency-balance-subarray.py")
    assert s.getLength([1, 2, 2, 1, 2, 3, 3, 3]) == 5
    assert s.getLength([5, 5, 5, 5]) == 4
    assert s.getLength([1, 2, 3, 4]) == 1


def test_maximize_sum_of_device_ratings():
    s = load("13-contests/3961-maximize-sum-of-device-ratings.py")
    assert s.maxRatings([[1, 3], [2, 2]]) == 4
    assert s.maxRatings([[1, 2, 3], [4, 5, 6]]) == 6
    assert s.maxRatings([[5, 5, 5], [1, 1, 1]]) == 6


def test_maximum_subarray_sum_after_at_most_k_swaps():
    s = load("13-contests/3962-maximum-subarray-sum-after-at-most-k-swaps.py")
    assert s.maxSum([1, -1, 0, 2], 1) == 3
    assert s.maxSum([4, 3, 2, 4], 2) == 13
    assert s.maxSum([-1, -2], 0) == -1


def test_minimum_lights_to_illuminate_a_road():
    s = load("13-contests/3964-minimum-lights-to-illuminate-a-road.py")
    assert s.minLights([0, 0, 0, 0]) == 2
    assert s.minLights([0, 0, 0, 2, 0]) == 1


def test_finish_time_of_tasks_i():
    s = load("13-contests/3965-finish-time-of-tasks-i.py")
    assert s.finishTime(3, [[0, 1], [1, 2]], [9, 5, 3]) == 17
    assert s.finishTime(3, [[0, 1], [0, 2]], [4, 7, 6]) == 12
    assert s.finishTime(4, [[0, 1], [0, 2], [2, 3]], [5, 8, 2, 1]) == 18


def test_count_good_integers_in_a_range():
    s = load("13-contests/3966-count-good-integers-in-a-range.py")
    assert s.goodIntegers(10, 15, 1) == 3
    assert s.goodIntegers(201, 204, 2) == 2


def test_maximum_manhattan_distance_after_all_moves():
    s = load("13-contests/3968-maximum-manhattan-distance-after-all-moves.py")
    assert s.maxDistance("L_D_") == 4
    assert s.maxDistance("U_R") == 3


def test_valid_subarrays_with_matching_sum_digits_i():
    s = load("13-contests/3969-valid-subarrays-with-matching-sum-digits-i.py")
    assert s.countValidSubarrays([1, 100, 1], 1) == 4
    assert s.countValidSubarrays([1], 2) == 0


def test_shortest_path_with_at_most_k_consecutive_identical_characters():
    s = load("13-contests/3970-shortest-path-with-at-most-k-consecutive-identical-characters.py")
    assert s.shortestPath(3, [[0, 1, 1], [1, 2, 1], [0, 2, 3]], "aab", 1) == 3
    assert s.shortestPath(3, [[0, 1, 1], [1, 2, 1], [0, 2, 3]], "aab", 2) == 2
    assert s.shortestPath(3, [[0, 1, 1], [1, 2, 1]], "aaa", 2) == -1


def test_count_valid_prefixes():
    s = load("13-contests/4006-count-valid-prefixes.py")
    assert s.countValidPrefixes("00101") == 3
    assert s.countValidPrefixes("101") == 3


def test_widest_possible_fence():
    s = load("13-contests/4007-widest-possible-fence.py")
    assert s.maximumWidth([1, 3, 2, 5, 7, 5, 4, 2, 1]) == 4
    assert s.maximumWidth([2, 3, 7]) == 1


def test_minimum_initial_strength_to_defeat_all_monsters():
    s = load("13-contests/4008-minimum-initial-strength-to-defeat-all-monsters.py")
    assert s.minInitialStrength([5, 10, 15], [[1, 1, 10]]) == 30
    assert s.minInitialStrength([5, 10, 15], [[1, 2, 10], [1, 2, 5]]) == 5


def test_minimum_possible_maximum_waiting_time():
    s = load("13-contests/4009-minimum-possible-maximum-waiting-time.py")
    assert s.minMaxWaitingTime([6, 8, 4, 6, 5], [16, 13]) == 6
    assert s.minMaxWaitingTime([10, 15], [12, 17]) == 0
    assert s.minMaxWaitingTime([10, 5], [8, 8]) == -1


def test_count_of_unfinished_tasks_after_each_shift():
    s = load("13-contests/4012-count-of-unfinished-tasks-after-each-shift.py")
    assert s.countTasks([1, 4, 4], [9, 1, 4]) == [0, 2, 1]
    assert s.countTasks([2, 3, 4], [20, 4, 5]) == [0, 2, 0]
    assert s.countTasks([4, 2], [3, 6, 1]) == [2, 0, 2]


def test_count_subarrays_with_even_odd_ratio_i():
    s = load("13-contests/4011-count-subarrays-with-even-odd-ratio-i.py")
    assert s.countRatioSubarrays([1, 2, 1, 2], 3, 2) == 7
    assert s.countRatioSubarrays([2, 2, 1], 2, 1) == 3
    assert s.countRatioSubarrays([2, 2, 2], 1, 1) == 0


def test_count_subarrays_with_even_odd_ratio_ii():
    s = load("13-contests/4013-count-subarrays-with-even-odd-ratio-ii.py")
    assert s.countRatioSubarrays([1, 2, 1, 2], 3, 2) == 7
    assert s.countRatioSubarrays([2, 2, 1], 2, 1) == 3
    assert s.countRatioSubarrays([2, 2, 2], 1, 1) == 0


def test_minimum_total_price_after_applying_discounts():
    s = load("13-contests/4014-minimum-total-price-after-applying-discounts.py")
    assert abs(s.minPrice([10, 30, 21], [50, 60]) - 32.5) < 1e-5
    assert abs(s.minPrice([100, 70], [10, 40, 50]) - 92.0) < 1e-5
    assert abs(s.minPrice([7, 3, 9], [100, 100]) - 3.0) < 1e-5


def test_weighted_sum_of_a_tree():
    s = load("13-contests/4015-weighted-sum-of-a-tree.py")
    assert s.weightedSum([-1, 0, 0, 0, 2, 2], [5, 2, 3, 1, 4, 6]) == 37
    assert s.weightedSum([-1, 0, 1, 2], [1, 2, 3, 4]) == 20


def test_maximize_pair_strength_using_gcd():
    s = load("13-contests/4010-maximize-pair-strength-using-gcd.py")
    assert s.maxPairStrength([2, 3, 5]) == 15
    assert s.maxPairStrength([4, 6, 8]) == 12
    assert s.maxPairStrength([3, 3]) == 1


def test_maximum_area_two_non_overlapping_square_submatrices():
    s = load(
        "13-contests/4016-maximum-area-of-two-non-overlapping-square-submatrices.py"
    )
    assert s.maxArea([[1, 1, 1, 0], [1, 1, 1, 1], [0, 0, 1, 1]]) == 4
    assert s.maxArea([[0, 1], [1, 0]]) == 1
    assert s.maxArea([[0, 0], [0, 1]]) == 0


def test_peaks_in_array_ii():
    s = load("13-contests/4017-peaks-in-array-ii.py")
    assert s.countOfPeaks([1, 3, 2, 4], [[1, 0, 3], [2, 1, 1], [1, 0, 3]]) == [
        2,
        0,
    ]
    assert s.countOfPeaks([9, 8, 9, 8], [[1, 1, 3], [2, 2, 1], [1, 0, 2]]) == [
        1,
        0,
    ]
    assert s.countOfPeaks(
        [3, 6, 2, 7, 1], [[1, 1, 3], [2, 3, 0], [1, 0, 4]]
    ) == [0, 3]


def test_minimum_operations_to_make_a_rotated_palindrome_i():
    s = load(
        "13-contests/4021-minimum-operations-to-make-a-rotated-palindrome-i.py"
    )
    assert s.minOperations("abc") == 2
    assert s.minOperations("yb") == 3


def test_kth_digit_in_infinite_string():
    s = load("13-contests/4022-k-th-digit-in-infinite-string.py")
    assert s.kthDigit(4) == 4
    assert s.kthDigit(15) == 7
    assert s.kthDigit(11) == 9


def test_elevator_requests_ii():
    s = load("13-contests/4023-elevator-requests-ii.py")
    assert s.elevatorRequests(6, 4, [1, 5]) == 6
    assert s.elevatorRequests(8, 3, [3, 7, 1]) == 10
    assert s.elevatorRequests(10, 5, [0, 2, 9]) == 22


def test_elevator_requests_iii():
    s = load("13-contests/4027-elevator-requests-iii.py")
    assert s.elevatorRequests(9, 0, [[0, 8], [6, 5]]) == 9
    assert s.elevatorRequests(8, 5, [[1, 7], [7, 3]]) == 7
    assert s.elevatorRequests(7, 3, [[0, 5], [0, 1], [6, 3]]) == 8


def test_nearest_available_drone():
    s = load("13-contests/4024-nearest-available-drone.py")
    assert s.nearestDrone([[0, 0, 8], [2, 2, 9]], [3, 4]) == 1
    assert s.nearestDrone([[2, 1, 5], [4, 4, 5], [6, 6, 8]], [5, 5]) == 1
    assert s.nearestDrone([[4, 4, 5]], [8, 6]) == -1


def test_minimize_the_maximum_waiting_time_at_synchronized_traffic_lights():
    s = load("13-contests/4025-minimize-the-maximum-waiting-time-at-synchronized-traffic-lights.py")
    assert s.minPenalty(8, [2, 3], [2, 5, 8, 11]) == 5
    assert s.minPenalty(10, [3, 6, 8], [4, 9, 15]) == 1
    assert s.minPenalty(5, [2], [2, 3, 4, 5, 6]) == 3


def test_maximum_gap_between_stations():
    s = load("13-contests/4026-maximum-gap-between-stations.py")
    assert s.maximumGap("aa", "aaaa") == 3
    assert s.maximumGap("xyz", "xyzz") == 2
    assert s.maximumGap("cbc", "cbcdbc") == 4


def test_count_integers_single_block():
    s = load("13-contests/4038-count-integers-appearing-in-a-single-block.py")
    assert s.countSpecialIntegers([1, 2, 2, 1]) == 1
    assert s.countSpecialIntegers([3, 3, 1, 2, 2, 1]) == 2


def test_sum_of_decoded_numbers():
    s = load("13-contests/4039-sum-of-decoded-numbers.py")
    assert s.sumDecoded([231]) == 8
    assert s.sumDecoded([2522, 2101]) == 1649
    assert s.sumDecoded([2301]) == 73741817


def test_minimum_days_to_score_exactly_n_points():
    s = load("13-contests/4050-minimum-days-to-score-exactly-n-points.py")
    assert s.minDays(2) == 3
    assert s.minDays(9) == 6
    assert s.minDays(12) == 7


def test_minimum_operations_to_form_subset_sum_i():
    s = load("13-contests/4040-minimum-operations-to-form-subset-sum-i.py")
    assert s.minOperations([5, 6, 10], 4) == 3
    assert s.minOperations([10, 2], 13) == 3
    assert s.minOperations([6, 3], 8) == -1


def test_minimum_operations_to_form_subset_sum_ii():
    s = load("13-contests/4041-minimum-operations-to-form-subset-sum-ii.py")
    assert s.minOperations([10, 2], 13) == 3
    assert s.minOperations([6, 3], 8) == 2
    assert s.minOperations([2, 2], 7) == -1


def test_count_rotations_with_exactly_k_equal_adjacent_pairs():
    s = load("13-contests/4043-count-rotations-with-exactly-k-equal-adjacent-pairs.py")
    assert s.countRotations("aab", 1) == 2
    assert s.countRotations("abca", 0) == 1


def test_count_good_cyclic_rotations():
    s = load("13-contests/4044-count-good-cyclic-rotations.py")
    assert s.countGoodRotations([1, 2, 3, 4, 5, 6]) == 3
    assert s.countGoodRotations([1, 2, 1, 2]) == 0


def test_count_values_with_equally_spaced_occurrences_i():
    s = load("13-contests/4048-count-values-with-equally-spaced-occurrences-i.py")
    assert s.countSpecialIntegers([1, 8, 1, 5, 1, 5, 8, 5]) == 2
    assert s.countSpecialIntegers([8, 8, 8, 8]) == 0
    assert s.countSpecialIntegers([8, 6, 6, 8, 8]) == 0


def test_count_values_with_equally_spaced_occurrences_ii():
    s = load(
        "13-contests/4049-count-values-with-equally-spaced-occurrences-ii.py"
    )
    assert s.countSpecialIntegers([1, 8, 1, 5, 1, 5, 8, 5]) == 2
    assert s.countSpecialIntegers([8, 8, 8, 8]) == 1
    assert s.countSpecialIntegers([8, 6, 6, 8, 8]) == 0


def test_minimum_cost_path_with_at_most_k_turns():
    s = load("13-contests/4046-minimum-cost-path-with-at-most-k-turns.py")
    assert s.minCost([[2, 7, 3], [1, 4, 5]], 1) == 12
    assert s.minCost([[4, 1, 9], [3, 2, 5], [4, 8, 6]], 2) == 20
    assert s.minCost([[1, 9], [3, 4]], 0) == -1
    assert s.minCost([[7]], 0) == 7


def test_count_robot_groups():
    s = load("13-contests/4045-count-robot-groups.py")
    assert s.countGroups([1, 5, 6, 20], [4, 3, 2, 3], 1) == 2
    assert s.countGroups([1, 5, 9], [3, 2, 2], 2) == 2
    assert s.countGroups([9], [8], 5) == 1


def test_min_ops_every_element_palindromic():
    s = load(
        "13-contests/4053-minimum-operations-to-make-every-element-palindromic.py"
    )
    assert s.minOperations([10, 12, 14, 16]) == 9
    assert s.minOperations([9, 10, 11, 10]) == 2
    assert s.minOperations([125]) == 2


def test_count_shadow_pairs_i():
    s = load("13-contests/4054-count-shadow-pairs-i.py")
    assert s.shadowPairs([3, 1, 4, 1, 5]) == 3
    assert s.shadowPairs([6, 7, 6, 6, 7]) == 4
    assert s.shadowPairs([1, 2, 3, 4]) == 6


def test_count_shadow_pairs_ii():
    s = load("13-contests/4055-count-shadow-pairs-ii.py")
    assert s.shadowPairs([3, 1, 4, 2, 5]) == 5
    assert s.shadowPairs([6, 7, 8, 9]) == 3


def test_number_of_intersecting_interval_pairs_i():
    s = load("13-contests/4056-number-of-intersecting-interval-pairs-i.py")
    assert s.countIntersectingIntervals([[1, 2], [2, 3], [3, 4]]) == 2
    assert s.countIntersectingIntervals([[1, 5], [2, 4], [3, 6]]) == 3
    assert s.countIntersectingIntervals([[1, 2], [3, 4], [5, 6]]) == 0


def test_number_of_intersecting_interval_pairs_ii():
    s = load("13-contests/4057-number-of-intersecting-interval-pairs-ii.py")
    assert s.countIntersectingIntervals([[1, 2], [2, 3], [3, 4]]) == 2
    assert s.countIntersectingIntervals([[1, 5], [2, 4], [3, 6]]) == 3
    assert s.countIntersectingIntervals([[1, 2], [3, 4], [5, 6]]) == 0


def test_lex_largest_power_array():
    s = load("13-contests/4059-lexicographically-largest-power-array.py")
    assert s.largestPower([7, 5]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 2]
    assert s.largestPower([3, 1, 7]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3]


def test_transform_array_using_pair_operations():
    s = load("13-contests/4062-transform-array-using-pair-operations.py")
    assert s.canTransform([1, 2, 3], [0, 2, 4]) is True
    assert s.canTransform([-5, -5], [-15, 5]) is True
    assert s.canTransform([1, 2, 1], [0, 2, 5]) is False


def test_longest_subarray_one_negation_i():
    s = load(
        "13-contests/4063-longest-subarray-divisible-by-k-with-at-most-one-negation-i.py"
    )
    assert s.longestSubarray([4, 1, 2], 3) == 3
    assert s.longestSubarray([5, 3, 4], 7) == 2
    assert s.longestSubarray([2, 2, 5], 6) == 2


def test_longest_subarray_one_negation_ii():
    s = load(
        "13-contests/4064-longest-subarray-divisible-by-k-with-at-most-one-negation-ii.py"
    )
    assert s.longestSubarray([4, 1, 2], 3) == 3
    assert s.longestSubarray([5, 3, 4], 7) == 2
    assert s.longestSubarray([2, 2, 5], 6) == 2


def test_rearrange_array_by_removing_distinct_values():
    s = load("13-contests/4065-rearrange-array-by-removing-distinct-values.py")
    assert s.rearrangeArray([3, 1, 3, 2, 1, 3]) == [1, 2, 3, 1, 3, 3]
    assert s.rearrangeArray([7, 7, 4, 4, 4]) == [4, 7, 4, 7, 4]


def test_maximum_equal_adjacent_pairs_after_at_most_one_replacement():
    s = load(
        "13-contests/4066-maximum-equal-adjacent-pairs-after-at-most-one-replacement.py"
    )
    assert s.maxEqualAdjacentPairs([1, 2, 3, 2]) == 2
    assert s.maxEqualAdjacentPairs([1, 2, 1, 2, 1]) == 4
    assert s.maxEqualAdjacentPairs([1, 1, 1]) == 2


def test_minimum_rotations_to_dial_a_number_i():
    s = load("13-contests/4070-minimum-rotations-to-dial-a-number-i.py")
    assert s.minRotations("0192837465") == 25
    assert s.minRotations("1200210200") == 12


def test_minimum_rotations_to_dial_a_number_ii():
    s = load("13-contests/4071-minimum-rotations-to-dial-a-number-ii.py")
    assert s.minRotations(4, "1502") == 9
    assert s.minRotations(4, "2916") == 12
    assert s.minRotations(4, "4219") == 6


def test_max_alternating_sum_one_deletion():
    s = load(
        "13-contests/4072-maximum-alternating-subarray-sum-with-one-deletion.py"
    )
    assert s.maxAlternatingSum([5, -5, 1]) == 11
    assert s.maxAlternatingSum([10, -5, -100]) == 110
    assert s.maxAlternatingSum([4, 7]) == 7


def test_count_good_strings():
    s = load("13-contests/4073-count-good-strings.py")
    assert s.countGoodStrings(4) == 6
    assert s.countGoodStrings(3) == 4
    assert s.countGoodStrings(2) == 2


def test_max_product_pair_with_target_sum():
    s = load("13-contests/4074-maximum-product-pair-with-target-sum.py")
    assert s.maxProductPair([1, 2, 3, 4], 5) == [2, 1]
    assert s.maxProductPair([-3, -1, 4, 2], 1) == [3, 1]
    assert s.maxProductPair([3, 3, 5], 6) == [-1, -1]


def test_longest_subarray_with_restricted_pair_sums():
    s = load("13-contests/4067-longest-subarray-with-restricted-pair-sums.py")
    assert s.maxSubarray([2, 3, 5, 3, 2, 1]) == 3
    assert s.maxSubarray([3, 4, 5, 6]) == 4
    assert s.maxSubarray([3, 1, 2]) == 2


def test_maximize_meeting_earnings_with_idle_gaps():
    s = load("13-contests/4068-maximize-meeting-earnings-with-idle-gaps.py")
    assert s.maxEarnings([[2, 5, 4], [6, 8, 3]]) == 8
    assert s.maxEarnings([[3, 5, 4], [4, 7, 8], [8, 10, 3]]) == 12
    assert s.maxEarnings([[1, 2, 2], [4, 5, 2], [7, 9, 3]]) == 11


def test_count_subarrays_with_distant_sums():
    s = load("13-contests/4051-count-subarrays-with-distant-sums.py")
    assert s.distantSubarrays([1, 2, 1], 4, 1) == 5
    assert s.distantSubarrays([2, -1, 3], 2, 2) == 2
    assert s.distantSubarrays([-3, 1, 2], 0, 3) == 2


def test_cyclically_shift_rows_and_columns():
    s = load("13-contests/4052-cyclically-shift-rows-and-columns.py")
    assert s.cyclicShift(2, [[1, 2], [3, 4]], [1, 0], [0, 1]) == [[2, 4], [3, 1]]
    assert s.cyclicShift(
        3, [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 2, 0], [2, 2, 1]
    ) == [[7, 8, 5], [2, 3, 9], [6, 4, 1]]


def test_minimum_queen_moves_to_reach_target():
    s = load("13-contests/4061-minimum-queen-moves-to-reach-target.py")
    assert s.minQueenMoves([8, 1], [1, 8]) == 1
    assert s.minQueenMoves([4, 2], [1, 3]) == 2
    assert s.minQueenMoves([1, 1], [1, 1]) == 0


def test_maximum_pulse_value_after_one_subarray_rotation():
    s = load(
        "13-contests/4058-maximum-pulse-value-after-one-subarray-rotation.py"
    )
    assert s.maxValue([1, 5, 2]) == 6
    assert s.maxValue([6, 4, 3]) == 7
    assert s.maxValue([9, 7]) == 2


def test_longest_resilient_subarray_i():
    s = load("13-contests/4075-longest-resilient-subarray-i.py")
    assert s.resilientSubarray([2, 4, 6, 3], 2) == 3
    assert s.resilientSubarray([1, 4, 7, 1], 3) == 4
    assert s.resilientSubarray([5, 5, 4, 8], 4) == 2


def test_longest_resilient_subarray_ii():
    s = load("13-contests/4076-longest-resilient-subarray-ii.py")
    assert s.resilientSubarray([2, 4, 6, 3], 2) == 3
    assert s.resilientSubarray([1, 4, 7, 1], 3) == 4
    assert s.resilientSubarray([5, 5, 4, 8], 4) == 2


def test_minimize_inversions_in_a_prefix_tree():
    s = load("13-contests/4077-minimize-inversions-in-a-prefix-tree.py")
    assert s.minInversions(["bad", "bag", "fig", "fed"], [3, 1, 0, 2]) == 2
    assert s.minInversions(["ab", "ac", "ba", "bc"], [0, 3, 1, 2]) == 1


def test_three_fibonacci_sum():
    s = load("13-contests/4078-three-fibonacci-sum.py")
    assert s.threeFibonacciSum(16) is True
    assert s.threeFibonacciSum(8) is False
    assert s.threeFibonacciSum(2) is True


def test_prime_subset_selection_i():
    s = load("13-contests/4079-prime-subset-selection-i.py")
    assert s.maxPrimes(7, 20) == [2, 3, 5, 7]
    out = s.maxPrimes(15, 15)
    assert len(out) == 3 and sum(out) <= 15 and out == sorted(out)
    assert s.maxPrimes(5, 1) == []


def test_minimum_deletions_to_make_array_sharp():
    s = load("13-contests/4083-minimum-deletions-to-make-array-sharp.py")
    assert s.minDeletions([1, 1, 2, 2, 2, 3]) == 3
    assert s.minDeletions([4, 4, 9, 4]) == 1
    assert s.minDeletions([4, 9, 4]) == 0


def test_last_visited_cell_in_a_directional_grid():
    s = load("13-contests/4084-last-visited-cell-in-a-directional-grid.py")
    assert s.lastVisitedCell([["R", "D"], ["U", "L"]]) == [1, 0]
    assert s.lastVisitedCell([["R", "R", "R"]]) == [0, 2]


def test_prime_subset_selection_ii():
    s = load("13-contests/4081-prime-subset-selection-ii.py")
    assert s.maxPrimeSubset(7, 20) == [2, 3, 5, 7]
    assert s.maxPrimeSubset(15, 18) == [5, 13]
    assert s.maxPrimeSubset(5, 1) == []


def test_find_root_of_a_colored_tree():
    s = load("13-contests/4085-find-root-of-a-colored-tree.py")
    assert s.findColoredRoot([[3, 1], [3, 2], [1, 4], [2, 0]], "BRRWB") == 3
    assert s.findColoredRoot([[0, 1], [1, 2], [2, 3]], "RBRB") == -1


def test_min_interval_selection_cover_targets():
    s = load(
        "13-contests/4086-minimum-interval-selection-to-cover-target-intervals.py"
    )
    assert (
        s.minSelection(
            [[1, 4], [1, 7], [3, 9], [5, 10], [10, 15]],
            [[1, 3], [2, 5], [7, 8], [10, 13], [11, 15], [12, 13]],
        )
        == 3
    )
    assert s.minSelection([[5, 5]], [[5, 5]]) == 1


def test_difference_between_peaks_and_valleys():
    s = load("13-contests/4088-difference-between-peaks-and-valleys.py")
    assert s.peakValleyDifference([1, 5, 2, 4, 1, 3, 0]) == 9
    assert s.peakValleyDifference([-5, -6, -1, -2, 5, 3, 2]) == 12
    assert s.peakValleyDifference([6, 5, 2, 5, 5, 3, 6]) == -5


def test_count_subarrays_with_loose_bounds():
    s = load("13-contests/4089-count-subarrays-with-loose-bounds.py")
    assert s.countSubarrays([1, 4, 7, 3], 1, 5) == 4
    assert s.countSubarrays([1, 1], 1, 1) == 3


def test_minimize_max_gcd_connected_array():
    s = load("13-contests/4098-minimize-the-maximum-value-of-gcd-connected-array.py")
    assert s.minimumMaxValue(4, 2, 8) == 10
    assert s.minimumMaxValue(2, 1, 3) == -1
    assert s.minimumMaxValue(2, 0, 3) == 6


def test_count_valid_substrings_i():
    s = load("13-contests/4102-count-valid-substrings-i.py")
    assert s.countValidSubstrings("abac") == 10
    assert s.countValidSubstrings("abc") == 5
    assert s.countValidSubstrings("ac") == 3


def test_remove_elements_by_type_and_color():
    s = load("13-contests/4103-remove-elements-by-type-and-color.py")
    assert s.canRemoveAll([0, 1, 1, 0], [5, 3, 3, 5], [2, 2]) is True
    assert s.canRemoveAll([0, 1, 0], [9, 9, 9], [3, 2]) is False
    assert s.canRemoveAll([2, 0, 1, 2], [7, 5, 4, 7], [3, 1, 2]) is False


def test_count_valid_substrings_ii():
    s = load("13-contests/4104-count-valid-substrings-ii.py")
    assert s.countValidSubstrings("abac") == 9
    assert s.countValidSubstrings("abc") == 5
    assert s.countValidSubstrings("ac") == 3


def test_repeated_string_match_ii():
    s = load("13-contests/4105-repeated-string-match-ii.py")
    assert s.repeatedStringMatch("ab", "abab", 2, 1) is True
    assert s.repeatedStringMatch("abc", "bc", 2, 3) is False
    assert s.repeatedStringMatch("abcd", "cdab", 2, 1) is True


def test_find_mismatched_segments_between_two_strings():
    s = load("13-contests/4106-find-mismatched-segments-between-two-strings.py")
    assert s.findMismatchedSegments("earth", "empty") == [["ar", "mp"], ["h", "y"]]
    assert s.findMismatchedSegments("action", "nation") == [["ac", "na"]]
    assert s.findMismatchedSegments("hot", "hot") == []


def test_count_valid_suffix_sorts_i():
    s = load("13-contests/4107-count-valid-suffix-sorts-i.py")
    assert s.countSuffix([1, 2, 3], [3, 2, 1]) == 1
    assert s.countSuffix([1, 5, 6, 4, 6], [1, 5, 6, 6, 4]) == 2
    assert s.countSuffix([7, 6, 8], [8, 6, 7]) == 0


def test_minimum_cost_to_make_red_nodes_connected():
    s = load("13-contests/4108-minimum-cost-to-make-red-nodes-connected.py")
    assert s.minCost(3, "RBR", [[0, 1], [1, 2]]) == 1
    assert s.minCost(3, "RBR", [[0, 1], [0, 2]]) == 0
    assert s.minCost(4, "BRRR", [[0, 1], [0, 2], [0, 3]]) == 2
    assert s.minCost(3, "BBB", [[0, 1], [1, 2]]) == 0


def test_count_valid_suffix_sorts_ii():
    s = load("13-contests/4109-count-valid-suffix-sorts-ii.py")
    assert s.countSuffix([2, 2, 3], [2, 2, 3, 2, 1, 3, 2, 2]) == [1, 1, 0, 0, 0, 1]
    assert s.countSuffix([5, 6, 5], [5, 6, 5, 5, 6, 5]) == [2, 1, 0, 2]


def test_count_consistent_subarrays_i():
    s = load("13-contests/4111-count-consistent-subarrays-i.py")
    assert s.countConsistent([5, 3, 1, 2]) == 6
    assert s.countConsistent([1, 1, 1]) == 6
    assert s.countConsistent([0]) == 1


def test_maximize_score_after_zeroing_subtrees():
    s = load("13-contests/4112-maximize-score-after-zeroing-subtrees.py")
    assert s.maxScore([-1, 0, 0, 0, 1, 2, 3, 3], [1, 1, 0, 0, 1, 1, 0, 1], [5, 6, 1, 2, 3, 2, 3, -3]) == 16
    assert s.maxScore([-1, 0, 0], [0, 0, 0], [1, 2, 3]) == 6
    assert s.maxScore([-1], [1], [-10]) == -10


def test_game_of_divisible_sums():
    s = load("13-contests/4113-game-of-divisible-sums.py")
    assert s.maxDifference([3, 6, 4]) == 5
    assert s.maxDifference([6, 1, 2, 1, 2]) == 12
    assert s.maxDifference([3, 3, 4, 5]) == -3


def test_min_ops_mountain_array_i():
    s = load("13-contests/4118-minimum-operations-to-make-mountain-array-i.py")
    assert s.minOperations([2, 2, 3]) == 2
    assert s.minOperations([9, 4, 9]) == 6
    assert s.minOperations([5, 7, 7, 4]) == 1
    assert s.minOperations([1, 2]) == -1


def test_count_consistent_subarrays_ii():
    s = load("13-contests/4114-count-consistent-subarrays-ii.py")
    assert s.countConsistent([5, 3, 1, 2]) == 6
    assert s.countConsistent([1, 1, 1]) == 6
    assert s.countConsistent([0]) == 1


def test_assign_umbrella_on_rainy_days():
    s = load("13-contests/4116-assign-umbrella-on-rainy-days.py")
    assert s.assignUmbrella([1, 1, 0, 1, 1]) == [
        "Alice",
        "Bob",
        "None",
        "Alice",
        "Bob",
    ]
    assert s.assignUmbrella([0, 1, 0, 1]) == ["None", "Bob", "None", "Bob"]


def test_min_steps_to_target_cell():
    s = load("13-contests/4135-minimum-steps-to-target-cell.py")
    assert s.minStepsToTarget([[3, 12, 0], [0, 3, 8]], [1, 2]) == 4
    assert s.minStepsToTarget([[6, 12], [3, 9]], [1, 1]) == -1
    assert s.minStepsToTarget([[1]], [0, 0]) == 1


def test_decrypt_the_message():
    s = load("13-contests/4131-decrypt-the-message.py")
    assert s.decryptMessage("abc#1") == "zab"
    assert s.decryptMessage("az#2 bcd#27") == "yx abc"


def test_min_set_bits_valid_integer():
    s = load("13-contests/4119-minimum-set-bits-in-a-valid-integer.py")
    assert s.minSetBits([6, 7, 3], 2) == 1
    assert s.minSetBits([3, 5, 12], 1) == 2
    assert s.minSetBits([2, 1], 2) == -1


def test_k_step_array_simulation():
    s = load("13-contests/4134-k-step-array-simulation.py")
    assert s.simulateArray([3, 1, 2, 4, 2], 1) == [3, 0, 2, 5, 2]
    assert s.simulateArray([1, 1, 2, 2], 2) == [-1, -1, 2, 2]


def test_count_magical_substring_pairs_i():
    s = load("13-contests/4090-count-magical-substring-pairs-i.py")
    assert s.countMagicalPairs("aba") == 2
    assert s.countMagicalPairs("kkk") == 4
    assert s.countMagicalPairs("abcac") == 7


def test_count_magical_substring_pairs_ii():
    s = load("13-contests/4091-count-magical-substring-pairs-ii.py")
    assert s.countMagicalPairs("aba") == 2
    assert s.countMagicalPairs("kkk") == 4
    assert s.countMagicalPairs("abcac") == 7


def test_binary_digit_score():
    s = load("13-contests/4092-binary-digit-score.py")
    assert s.calculateScore(14, 6) == 6
    assert s.calculateScore(5, 15) == 2
    assert s.calculateScore(10, 12) == 4


def test_maximize_sum_after_at_most_k_digit_rearrangements():
    s = load(
        "13-contests/4093-maximize-sum-after-at-most-k-digit-rearrangements.py"
    )
    assert s.maximizeSum([123, 45], 1) == 366
    assert s.maximizeSum([102, 90, 14], 2) == 341


def test_count_frequency_staircase_subarrays_i():
    s = load("13-contests/4094-count-frequency-staircase-subarrays-i.py")
    assert s.countStaircase([5, 8, 8, 2, 2, 2]) == 9
    assert s.countStaircase([6, 6, 9, 9]) == 5
    assert s.countStaircase([2, 3, 4, 4, 3, 4]) == 8


def test_count_frequency_staircase_ii():
    s = load("13-contests/4095-count-frequency-staircase-subarrays-ii.py")
    assert s.countStaircase([5, 8, 8, 2, 2, 2]) == 9
    assert s.countStaircase([6, 6, 9, 9]) == 5
    assert s.countStaircase([2, 3, 4, 4, 3, 4]) == 8


def test_minimum_value_of_merged_integers():
    s = load("13-contests/4097-minimum-value-of-merged-integers.py")
    assert s.minMergedInteger([23, 55, 42, 21]) == 2355
    assert s.minMergedInteger([34, 7, 11, 11]) == 347
    assert s.minMergedInteger([9, 20]) == 920


def test_minimum_operations_to_sort_with_locked_indices():
    s = load("13-contests/4099-minimum-operations-to-sort-with-locked-indices.py")
    assert s.minOperations([2, 1, 3, 4], [0, 1, 0, 1], 1) == 2
    assert s.minOperations([3, 1, 2], [1, 0, 1], 2) == 4
    assert s.minOperations([2, 3, 1], [1, 0, 0], 0) == -1


def test_earliest_signal_activation_times():
    s = load("13-contests/4122-earliest-signal-activation-times.py")
    assert s.earliestActivationTimes(3, [[0, 1, 1], [0, 2, 1]], [1, 1, 2]) == [
        0,
        1,
        -1,
    ]
    assert s.earliestActivationTimes(
        4, [[0, 1, 1], [0, 2, 1], [1, 3, 2], [2, 3, 2]], [3, 1, 1, 2]
    ) == [0, 1, 1, 3]
    assert s.earliestActivationTimes(
        4, [[0, 1, 2], [1, 2, 3], [0, 2, 5], [2, 3, 1]], [3, 1, 2, 1]
    ) == [0, 2, 5, 6]


def test_min_cost_even_xor_parity():
    s = load("13-contests/4100-minimum-cost-path-with-even-xor-parity.py")
    assert s.minActivationCost(
        [[0, 1, 4], [0, 2, 6], [0, 3, 3], [3, 4, 5]], [3, 1, 7, 1, 3]
    ) == 7
    assert s.minActivationCost([[0, 1, 5], [1, 2, 10]], [1, 7, 3]) == 5
    assert s.minActivationCost([[0, 1, 5], [0, 2, 7], [0, 3, 9]], [1, 3, 5, 9]) == -1


def test_count_dominant_elements():
    s = load("13-contests/4120-count-dominant-elements.py")
    assert s.countDominantElements([1, 10, 2]) == 1
    assert s.countDominantElements([6, 4, 2]) == 2
    assert s.countDominantElements([7]) == 1


def test_find_the_mirror_exception():
    s = load("13-contests/4125-find-the-mirror-exception.py")
    assert s.findMirrorException([19, 18, 18, 18, 91]) == 18
    assert s.findMirrorException([7]) == -1


def test_count_valid_k_distance_strings():
    s = load("13-contests/4126-count-valid-k-distance-strings.py")
    assert s.countValidStrings(3, 1) == 16250
    assert s.countValidStrings(3, 2) == 16900


def test_min_range_after_sum_ops():
    s = load("13-contests/4117-minimum-range-after-sum-operations.py")
    assert s.minRange(9, 2, 5) == 5
    assert s.minRange(5, 7, 6) == 2
    assert s.minRange(3, 3, 3) == 0


def test_min_cost_make_equal():
    s = load("13-contests/4121-minimum-cost-to-make-all-array-elements-equal.py")
    assert s.minCost([1, 2, 3]) == 4
    assert s.minCost([3, 3, 3, 6, 3, 3]) == 9
    assert s.minCost([3, 4, 4, 5, 4, 4, 3]) == 20


def test_min_cost_delete_array():
    s = load("13-contests/4123-minimum-cost-to-delete-array.py")
    assert s.minCost([2, -7, 3, -5]) == -7
    assert s.minCost([4, 0, -5, 2]) == 1
    assert s.minCost([7, -8, 1]) == 8


def test_max_billboard_revenue():
    s = load("13-contests/4127-maximum-billboard-revenue.py")
    assert s.maxRevenue([1, 5, 9], [2, 3, 4], 4, 2) == 10
    assert s.maxRevenue([1, 3, 5], [2, 6, 3], 2, 2) == 12
    assert s.maxRevenue([1, 3, 5], [2, 3, 2], 2, 2) == 7


def test_weighted_range_sum_queries():
    s = load("13-contests/4128-weighted-range-sum-queries.py")
    assert s.rangeWeightedSum(
        [1, 2, 3, 4, 5], [[2, 0, 2], [1, 2, 6], [2, 1, 3], [2, 3, 4]]
    ) == [14, 26, 14]
    assert s.rangeWeightedSum([10, 20], [[1, 0, 5], [1, 1, 15]]) == []


def test_time_needed_to_receive_candy():
    s = load("13-contests/4130-time-needed-to-receive-candy.py")
    assert s.candyDistribution(9, 15) == 5
    assert s.candyDistribution(6, 16) == 5
    assert s.candyDistribution(7, 3) == 0


def test_valid_prefix_sum_rearrangement():
    s = load("13-contests/4132-valid-prefix-sum-rearrangement.py")
    assert s.rearrangeArray([3, 1, 4, 2], 5) == [1, 2, 3, 4]
    assert s.rearrangeArray([1, 2, 3], 6) == []


def test_longest_mirror_subsequence():
    s = load("13-contests/4133-longest-mirror-subsequence.py")
    assert s.longestMirrorSubsequence([4, -5, 9, 2, 3, -4]) == 5
    assert s.longestMirrorSubsequence([1, 2, 1, 2]) == 4
    assert s.longestMirrorSubsequence([1, 2, 3]) == 1


def test_min_ops_array_palindromic():
    s = load("13-contests/4136-minimum-operations-to-make-array-palindromic.py")
    assert s.minOperations([1, 2, 3, 3, 1, 4]) == 2
    assert s.minOperations([1, 2, 3, 4, 5]) == 2
    assert s.minOperations([3, 4, 3]) == 0


def test_sort_prefix_reversals_ii():
    s = load("13-contests/4137-sort-array-using-prefix-reversals-ii.py")
    assert s.sortArray([3, 2, 0, 1], [2, 3, 4], [2, 3, 7]) == 9
    assert s.sortArray([2, 1, 0], [2, 1], [5, 8]) == -1
    assert s.sortArray([0, 1, 3, 2], [2, 3, 4], [1, 1, 9]) == 12


def test_prime_diff_subsequence_i():
    s = load("13-contests/4139-longest-subsequence-with-prime-differences-i.py")
    assert s.longestGoodSubsequence([5, 20, 11]) == 2
    assert s.longestGoodSubsequence([12, 5, 10, 13, 15, 6]) == 3


def test_count_pairs_digit_sum_gap():
    s = load("13-contests/4140-count-pairs-with-equal-digit-sum-and-index-gap.py")
    assert s.countPairs([12, 21, 30, 3], 1) == 6
    assert s.countPairs([13, 23, 5, 31], 2) == 1
    assert s.countPairs([5], 1) == 0


def test_prime_diff_subsequence_ii():
    s = load("13-contests/4141-longest-subsequence-with-prime-differences-ii.py")
    assert s.longestGoodSubsequence([1, 4, 6, 10]) == 3
    assert s.longestGoodSubsequence([1, 4, 10, 9, 6]) == 4


def test_smallest_balanced_split_queries():
    s = load("13-contests/4142-smallest-balanced-split-queries.py")
    assert s.balancedSplits("abcba", ["ac", "aa", "bb", "yz"]) == [-1, 0, 1, 0]
    assert s.balancedSplits("aabbc", ["ac", "ab", "cc", "dz"]) == [2, 1, -1, 0]
    assert s.balancedSplits("ab", ["ab", "aa", "yz"]) == [0, -1, 0]


def test_total_character_score():
    s = load("13-contests/4148-total-character-score.py")
    assert s.calculateScore("aabbc", "abc", [2, 1, 3]) == 4
    assert s.calculateScore("aba", "abc", [1, 2, 5]) == 2
    assert s.calculateScore("leetcode", "etc", [2, 1, 2]) == 4


def test_sum_of_subarray_extremum_ratios_iii():
    s = load("13-contests/4149-sum-of-subarray-extremum-ratios-iii.py")
    assert s.extremumRatioSum([2, 2, 5]) == 4
    assert s.extremumRatioSum([4, 8]) == 2
    assert s.extremumRatioSum([1]) == 1


def test_count_good_arrays():
    s = load("13-contests/4150-count-good-arrays.py")
    assert s.countGoodArrays([1, 100, 3]) == 5
    assert s.countGoodArrays([100, 1, 2]) == 4
    assert s.countGoodArrays([2, 100, 2]) == 9


def test_sum_of_subarray_extremum_ratios_iv():
    s = load("13-contests/4151-sum-of-subarray-extremum-ratios-iv.py")
    assert s.extremumRatioSum([2, 5, 3]) == 8
    assert s.extremumRatioSum([2, 10]) == 7
    assert s.extremumRatioSum([1]) == 1


def _count_right_down_paths(grid):
    m, n = len(grid), len(grid[0])
    if grid[0][0] != "." or grid[m - 1][n - 1] != ".":
        return 0
    ways = [[0] * n for _ in range(m)]
    ways[0][0] = 1
    for i in range(m):
        for j in range(n):
            if grid[i][j] != ".":
                continue
            if i:
                ways[i][j] += ways[i - 1][j]
            if j:
                ways[i][j] += ways[i][j - 1]
    return ways[m - 1][n - 1]


def test_sum_of_primes_between_number_and_its_reverse():
    s = load("13-contests/3918-sum-of-primes-between-number-and-its-reverse.py")
    assert s.sumOfPrimesInRange(13) == 132
    assert s.sumOfPrimesInRange(10) == 17
    assert s.sumOfPrimesInRange(8) == 0


def test_minimum_cost_to_divide_array_into_subarrays():
    s = load("13-contests/3500-minimum-cost-to-divide-array-into-subarrays.py")
    assert s.minimumCost([3, 1, 4], [4, 6, 6], 1) == 110
    assert s.minimumCost([4, 8, 5, 1, 14, 2, 2, 12, 1], [7, 2, 8, 4, 2, 2, 1, 1, 2], 7) == 985


def test_smallest_stable_index_ii():
    s = load("13-contests/3904-smallest-stable-index-ii.py")
    assert s.firstStableIndex([5, 0, 1, 4], 3) == 3
    assert s.firstStableIndex([3, 2, 1], 1) == -1
    assert s.firstStableIndex([0], 0) == 0


def test_elevator_requests_i():
    s = load("13-contests/4020-elevator-requests-i.py")
    assert s.elevatorRequests(5, [2, 1, 4, 3]) == 7
    assert s.elevatorRequests(3, [2, 0, 0]) == 4


def test_maximum_area_rectangle_with_point_constraints_ii():
    s = load("13-contests/3382-maximum-area-rectangle-with-point-constraints-ii.py")
    assert s.maxRectangleArea([1, 1, 3, 3], [1, 3, 1, 3]) == 4
    assert s.maxRectangleArea([1, 1, 3, 3, 2], [1, 3, 1, 3, 2]) == -1
    assert s.maxRectangleArea([1, 1, 3, 3, 1, 3], [1, 3, 1, 3, 2, 2]) == 2


def test_count_digit_appearances():
    s = load("13-contests/3895-count-digit-appearances.py")
    assert s.countDigitOccurrences([12, 54, 32, 22], 2) == 4
    assert s.countDigitOccurrences([1, 34, 7], 9) == 0


def test_count_connected_components_in_lcm_graph():
    s = load("13-contests/3378-count-connected-components-in-lcm-graph.py")
    assert s.countComponents([2, 4, 8, 3, 9], 5) == 4
    assert s.countComponents([2, 4, 8, 3, 9, 12], 10) == 2


def test_sum_of_gcd_of_formed_pairs():
    s = load("13-contests/3867-sum-of-gcd-of-formed-pairs.py")
    assert s.gcdSum([2, 6, 4]) == 2
    assert s.gcdSum([3, 6, 2, 8]) == 5


def test_maximize_the_number_of_target_nodes_after_connecting_trees_ii():
    s = load(
        "13-contests/3373-maximize-the-number-of-target-nodes-after-connecting-trees-ii.py"
    )
    assert s.maxTargetNodes(
        [[0, 1], [0, 2], [2, 3], [2, 4]],
        [[0, 1], [0, 2], [0, 3], [2, 7], [1, 4], [4, 5], [4, 6]],
    ) == [8, 7, 7, 8, 8]
    assert s.maxTargetNodes(
        [[0, 1], [0, 2], [0, 3], [0, 4]],
        [[0, 1], [1, 2], [2, 3]],
    ) == [3, 6, 6, 6, 6]


def test_minimum_cost_to_split_into_ones():
    s = load("13-contests/3857-minimum-cost-to-split-into-ones.py")
    assert s.minCost(3) == 3
    assert s.minCost(4) == 6


def test_create_grid_with_exactly_one_path():
    s = load("13-contests/3963-create-grid-with-exactly-one-path.py")
    assert _count_right_down_paths(s.createGrid(2, 3)) == 1
    assert _count_right_down_paths(s.createGrid(3, 3)) == 1
    assert _count_right_down_paths(s.createGrid(1, 4)) == 1
    assert _count_right_down_paths(["..#", "#.."]) == 1
    assert _count_right_down_paths(["..#", "#..", "##."]) == 1
    assert _count_right_down_paths(["...."]) == 1


def test_maximize_sum_of_weights_after_edge_removals():
    s = load("13-contests/3367-maximize-sum-of-weights-after-edge-removals.py")
    assert s.maximizeSumOfWeights([[0, 1, 4], [0, 2, 2], [2, 3, 12], [2, 4, 6]], 2) == 22
    assert (
        s.maximizeSumOfWeights(
            [[0, 1, 5], [1, 2, 10], [0, 3, 15], [3, 4, 20], [3, 5, 5], [0, 6, 10]],
            3,
        )
        == 65
    )


def test_maximum_substrings_with_distinct_start():
    s = load("13-contests/3760-maximum-substrings-with-distinct-start.py")
    assert s.maxDistinct("abab") == 2
    assert s.maxDistinct("abcd") == 4
    assert s.maxDistinct("aaaa") == 1


def test_find_the_maximum_number_of_fruits_collected():
    s = load("13-contests/3363-find-the-maximum-number-of-fruits-collected.py")
    assert s.maxCollectedFruits([[1, 2, 3, 4], [5, 6, 8, 7], [9, 10, 11, 12], [13, 14, 15, 16]]) == 100
    assert s.maxCollectedFruits([[1, 1], [1, 1]]) == 4


def test_total_waviness_of_numbers_in_range_i():
    s = load("13-contests/3751-total-waviness-of-numbers-in-range-i.py")
    assert s.totalWaviness(120, 130) == 3
    assert s.totalWaviness(198, 202) == 3
    assert s.totalWaviness(4848, 4848) == 2


def test_check_good_integer():
    s = load("13-contests/3959-check-good-integer.py")
    assert s.checkGoodInteger(1000) is False
    assert s.checkGoodInteger(19) is True


def test_minimize_the_maximum_adjacent_element_difference():
    s = load("13-contests/3357-minimize-the-maximum-adjacent-element-difference.py")
    assert s.minDifference([1, 2, -1, 10, 8]) == 4
    assert s.minDifference([-1, -1, -1]) == 0
    assert s.minDifference([-1, 10, -1, 8]) == 1


def test_minimum_string_length_after_balanced_removals():
    s = load("13-contests/3746-minimum-string-length-after-balanced-removals.py")
    assert s.minLengthAfterRemovals("aabbab") == 0
    assert s.minLengthAfterRemovals("aaaa") == 4
    assert s.minLengthAfterRemovals("aaabb") == 1


def test_count_k_reducible_numbers_less_than_n():
    s = load("13-contests/3352-count-k-reducible-numbers-less-than-n.py")
    assert s.countKReducibleNumbers("111", 1) == 3
    assert s.countKReducibleNumbers("1000", 2) == 6
    assert s.countKReducibleNumbers("1", 3) == 0


def test_count_subarrays_with_majority_element_i():
    s = load("13-contests/3737-count-subarrays-with-majority-element-i.py")
    assert s.countMajoritySubarrays([1, 2, 2, 3], 2) == 5
    assert s.countMajoritySubarrays([1, 1, 1, 1], 1) == 10
    assert s.countMajoritySubarrays([1, 2, 3], 4) == 0


def test_digit_frequency_score():
    s = load("13-contests/3945-digit-frequency-score.py")
    assert s.digitFrequencyScore(122) == 5
    assert s.digitFrequencyScore(101) == 2


def test_sum_of_good_subsequences():
    s = load("13-contests/3351-sum-of-good-subsequences.py")
    assert s.sumOfGoodSubsequences([1, 2, 1]) == 14
    assert s.sumOfGoodSubsequences([3, 4, 5]) == 40


def test_maximum_alternating_sum_of_squares():
    s = load("13-contests/3727-maximum-alternating-sum-of-squares.py")
    assert s.maxAlternatingSum([1, 2, 3]) == 12
    assert s.maxAlternatingSum([1, -1, 2, -2, 3, -3]) == 16


def test_concatenate_array_with_reverse():
    s = load("13-contests/3925-concatenate-array-with-reverse.py")
    assert s.concatWithReverse([1, 2, 3]) == [1, 2, 3, 3, 2, 1]
    assert s.concatWithReverse([1]) == [1, 1]


def test_maximum_frequency_of_an_element_after_performing_operations_ii():
    s = load("13-contests/3347-maximum-frequency-of-an-element-after-performing-operations-ii.py")
    assert s.maxFrequency([1, 4, 5], 1, 2) == 2
    assert s.maxFrequency([5, 11, 20, 20], 5, 1) == 2


def test_longest_balanced_substring_i():
    s = load("13-contests/3713-longest-balanced-substring-i.py")
    assert s.longestBalanced("abbac") == 4
    assert s.longestBalanced("zzabccy") == 4
    assert s.longestBalanced("aba") == 2


def test_smallest_divisible_digit_product_ii():
    s = load("13-contests/3348-smallest-divisible-digit-product-ii.py")
    assert s.smallestNumber("1234", 256) == "1488"
    assert s.smallestNumber("12355", 50) == "12355"
    assert s.smallestNumber("11111", 26) == "-1"


def test_longest_balanced_substring_ii():
    s = load("13-contests/3714-longest-balanced-substring-ii.py")
    assert s.longestBalanced("abbac") == 4
    assert s.longestBalanced("aabcc") == 3
    assert s.longestBalanced("aba") == 2


def test_count_number_of_balanced_permutations():
    s = load("13-contests/3343-count-number-of-balanced-permutations.py")
    assert s.countBalancedPermutations("123") == 2
    assert s.countBalancedPermutations("112") == 1
    assert s.countBalancedPermutations("12345") == 0


def test_bulb_switcher():
    s = load("13-contests/319-bulb-switcher.py")
    assert s.bulbSwitch(3) == 1
    assert s.bulbSwitch(0) == 0
    assert s.bulbSwitch(1) == 1


def test_longest_fibonacci_subarray():
    s = load("13-contests/3708-longest-fibonacci-subarray.py")
    assert s.longestSubarray([1, 1, 1, 1, 2, 3, 5, 1]) == 5
    assert s.longestSubarray([5, 2, 7, 9, 16]) == 5
    assert s.longestSubarray([1000000000, 1000000000, 1000000000]) == 2


def test_find_the_degree_of_each_vertex():
    s = load("13-contests/3898-find-the-degree-of-each-vertex.py")
    assert s.findDegrees([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) == [2, 2, 2]
    assert s.findDegrees([[0, 1, 0], [1, 0, 0], [0, 0, 0]]) == [1, 1, 0]
    assert s.findDegrees([[0]]) == [0]


def test_total_characters_in_string_after_transformations_ii():
    s = load("13-contests/3337-total-characters-in-string-after-transformations-ii.py")
    assert s.lengthAfterTransformations("abcyy", 2, [1] * 25 + [2]) == 7
    assert s.lengthAfterTransformations("azbk", 1, [2] * 26) == 8


def test_remove_k_balanced_substrings():
    s = load("13-contests/3703-remove-k-balanced-substrings.py")
    assert s.removeSubstring("(())", 1) == ""
    assert s.removeSubstring("(()(", 1) == "(("
    assert s.removeSubstring("((()))()()()", 3) == "()()()"


def test_find_the_number_of_subsequences_with_equal_gcd():
    s = load("13-contests/3336-find-the-number-of-subsequences-with-equal-gcd.py")
    assert s.subsequencePairCount([1, 2, 3, 4]) == 10
    assert s.subsequencePairCount([10, 20, 30]) == 2
    assert s.subsequencePairCount([1, 1, 1, 1]) == 50


def test_longest_subsequence_with_non_zero_bitwise_xor():
    s = load("13-contests/3702-longest-subsequence-with-non-zero-bitwise-xor.py")
    assert s.longestSubsequence([1, 2, 3]) == 2
    assert s.longestSubsequence([2, 3, 4]) == 3


def test_traffic_signal_color():
    s = load("13-contests/3894-traffic-signal-color.py")
    assert s.trafficSignal(60) == "Red"
    assert s.trafficSignal(5) == "Invalid"


def test_find_the_original_typed_string_ii():
    s = load("13-contests/3333-find-the-original-typed-string-ii.py")
    assert s.possibleStringCount("aabbccdd", 7) == 5
    assert s.possibleStringCount("aabbccdd", 8) == 1
    assert s.possibleStringCount("aaabbb", 3) == 8


def test_split_array_with_minimum_difference():
    s = load("13-contests/3698-split-array-with-minimum-difference.py")
    assert s.splitArray([1, 3, 2]) == 2
    assert s.splitArray([1, 2, 4, 3]) == 4
    assert s.splitArray([3, 1, 2]) == -1


def test_check_if_dfs_strings_are_palindromes():
    s = load("13-contests/3327-check-if-dfs-strings-are-palindromes.py")
    assert s.findAnswer([-1, 0, 0, 1, 1, 2], "aababa") == [True, True, False, True, True, True]
    assert s.findAnswer([-1, 0, 0, 0, 0], "aabcb") == [True, True, True, True, True]


def test_distinct_points_reachable_after_substring_removal():
    s = load("13-contests/3694-distinct-points-reachable-after-substring-removal.py")
    assert s.distinctPoints("LUL", 1) == 2
    assert s.distinctPoints("UDLR", 4) == 1
    assert s.distinctPoints("UU", 1) == 1


def test_first_matching_character_from_both_ends():
    s = load("13-contests/3884-first-matching-character-from-both-ends.py")
    assert s.firstMatchingIndex("abcacbd") == 1
    assert s.firstMatchingIndex("abc") == 1
    assert s.firstMatchingIndex("abcdab") == -1


def test_find_x_sum_of_all_k_long_subarrays_ii():
    s = load("13-contests/3321-find-x-sum-of-all-k-long-subarrays-ii.py")
    assert s.findXSum([1, 1, 2, 2, 3, 4, 2, 3], 6, 2) == [6, 10, 12]
    assert s.findXSum([3, 8, 7, 8, 7, 5], 2, 2) == [11, 15, 15, 15, 12]


def test_climbing_stairs_ii():
    s = load("13-contests/3693-climbing-stairs-ii.py")
    assert s.climbStairs(4, [1, 2, 3, 4]) == 13
    assert s.climbStairs(4, [5, 1, 6, 2]) == 11
    assert s.climbStairs(3, [9, 8, 3]) == 12


def test_count_the_number_of_winning_sequences():
    s = load("13-contests/3320-count-the-number-of-winning-sequences.py")
    assert s.countWinningSequences("FFF") == 3
    assert s.countWinningSequences("FWEFW") == 18


def test_split_and_merge_array_transformation():
    s = load("13-contests/3690-split-and-merge-array-transformation.py")
    assert s.minSplitMerge([3, 1, 2], [1, 2, 3]) == 1
    assert s.minSplitMerge([1, 1, 2, 3, 4, 5], [5, 4, 3, 2, 1, 1]) == 3


def test_construct_uniform_parity_array_i():
    s = load("13-contests/3875-construct-uniform-parity-array-i.py")
    assert s.uniformArray([2, 3]) is True
    assert s.uniformArray([4, 6]) is True


def test_find_the_number_of_possible_ways_for_an_event():
    s = load("13-contests/3317-find-the-number-of-possible-ways-for-an-event.py")
    assert s.numberOfWays(1, 2, 3) == 6
    assert s.numberOfWays(5, 2, 1) == 32
    assert s.numberOfWays(3, 3, 4) == 684


def test_maximum_total_subarray_value_i():
    s = load("13-contests/3689-maximum-total-subarray-value-i.py")
    assert s.maxTotalValue([1, 3, 2], 2) == 4
    assert s.maxTotalValue([4, 2, 5, 1], 3) == 12


def test_sorted_gcd_pair_queries():
    s = load("13-contests/3312-sorted-gcd-pair-queries.py")
    assert s.gcdValues([2, 3, 4], [0, 2, 2]) == [1, 2, 2]
    assert s.gcdValues([4, 4, 2, 1], [5, 3, 1, 0]) == [4, 2, 1, 1]
    assert s.gcdValues([2, 2], [0, 0]) == [2, 2]


def test_subsequence_sum_after_capping_elements():
    s = load("13-contests/3685-subsequence-sum-after-capping-elements.py")
    assert s.subsequenceSumAfterCapping([4, 3, 2, 4], 5) == [False, False, True, True]
    assert s.subsequenceSumAfterCapping([1, 2, 3, 4, 5], 3) == [True, True, True, True, True]


def test_weighted_word_mapping():
    s = load("13-contests/3838-weighted-word-mapping.py")
    weights = [5, 3, 12, 14, 1, 2, 3, 2, 10, 6, 6, 9, 7, 8, 7, 10, 8, 9, 6, 9, 9, 8, 3, 7, 7, 2]
    assert s.mapWordWeights(["abcd", "def", "xyz"], weights) == "rij"
    assert s.mapWordWeights(["a", "b", "c"], [1] * 26) == "yyy"
    assert s.mapWordWeights(["abcd"], [7, 5, 3, 4, 3, 5, 4, 9, 4, 2, 2, 7, 10, 2, 5, 10, 6, 1, 2, 2, 4, 1, 3, 4, 4, 5]) == "g"


def test_construct_2d_grid_matching_graph_layout():
    s = load("13-contests/3311-construct-2d-grid-matching-graph-layout.py")

    def valid(n, edges, grid):
        flat = [x for row in grid for x in row]
        if sorted(flat) != list(range(n)):
            return False
        rows, cols = len(grid), len(grid[0])
        if rows * cols != n or any(len(row) != cols for row in grid):
            return False
        got = set()
        for r in range(rows):
            for c in range(cols):
                if c + 1 < cols:
                    a, b = grid[r][c], grid[r][c + 1]
                    got.add((min(a, b), max(a, b)))
                if r + 1 < rows:
                    a, b = grid[r][c], grid[r + 1][c]
                    got.add((min(a, b), max(a, b)))
        want = {(min(a, b), max(a, b)) for a, b in edges}
        return got == want

    cases = [
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]]),
        (5, [[0, 1], [1, 3], [2, 3], [2, 4]]),
        (9, [[0, 1], [0, 4], [0, 5], [1, 7], [2, 3], [2, 4], [2, 5], [3, 6], [4, 6], [4, 7], [6, 8], [7, 8]]),
    ]
    for n, edges in cases:
        assert valid(n, edges, s.constructGridLayout(n, edges))


def test_generate_schedule():
    s = load("13-contests/3680-generate-schedule.py")
    assert s.generateSchedule(3) == []
    sched = s.generateSchedule(5)
    assert len(sched) == 20
    seen = set()
    for i, (home, away) in enumerate(sched):
        assert home != away
        assert (home, away) not in seen
        seen.add((home, away))
        if i:
            assert set(sched[i - 1]).isdisjoint((home, away))
    assert len(seen) == 20


def test_find_the_k_th_character_in_string_game_ii():
    s = load("13-contests/3307-find-the-k-th-character-in-string-game-ii.py")
    assert s.kthCharacter(5, [0, 0, 0]) == "a"
    assert s.kthCharacter(10, [0, 1, 0, 1]) == "b"


def test_minimum_discards_to_balance_inventory():
    s = load("13-contests/3679-minimum-discards-to-balance-inventory.py")
    assert s.minArrivalsToDiscard([1, 2, 1, 3, 1], 4, 2) == 0
    assert s.minArrivalsToDiscard([1, 2, 3, 3, 3, 4], 3, 2) == 1


def test_reverse_letters_then_special_characters_in_a_string():
    s = load("13-contests/3823-reverse-letters-then-special-characters-in-a-string.py")
    assert s.reverseByType(")ebc#da@f(") == "(fad@cb#e)"
    assert s.reverseByType("z") == "z"
    assert s.reverseByType("!@#$%^&*()") == ")(*&^%$#@!"


def test_find_the_occurrence_of_first_almost_equal_substring():
    s = load("13-contests/3303-find-the-occurrence-of-first-almost-equal-substring.py")
    assert s.minStartingIndex("abcdefg", "bcdffg") == 1
    assert s.minStartingIndex("ababbababa", "bacaba") == 4
    assert s.minStartingIndex("abcd", "dba") == -1
    assert s.minStartingIndex("dde", "d") == 0


def test_count_bowl_subarrays():
    s = load("13-contests/3676-count-bowl-subarrays.py")
    assert s.bowlSubarrays([2, 5, 3, 1, 4]) == 2
    assert s.bowlSubarrays([5, 1, 2, 3, 4]) == 3
    assert s.bowlSubarrays([1000000000, 999999999, 999999998]) == 0


def test_count_substrings_that_can_be_rearranged_to_contain_a_string_ii():
    s = load("13-contests/3298-count-substrings-that-can-be-rearranged-to-contain-a-string-ii.py")
    assert s.validSubstringCount("bcca", "abc") == 1
    assert s.validSubstringCount("abcabc", "abc") == 10
    assert s.validSubstringCount("abcabc", "aaabc") == 0


def test_minimum_operations_to_transform_string():
    s = load("13-contests/3675-minimum-operations-to-transform-string.py")
    assert s.minOperations("yz") == 2
    assert s.minOperations("a") == 0


def test_reverse_string_prefix():
    s = load("13-contests/3794-reverse-string-prefix.py")
    assert s.reversePrefix("abcd", 2) == "bacd"
    assert s.reversePrefix("xyz", 3) == "zyx"
    assert s.reversePrefix("hey", 1) == "hey"


def test_minimum_amount_of_damage_dealt_to_bob():
    s = load("13-contests/3273-minimum-amount-of-damage-dealt-to-bob.py")
    assert s.minDamage(4, [1, 2, 3, 4], [4, 5, 6, 8]) == 39
    assert s.minDamage(1, [1, 1, 1, 1], [1, 2, 3, 4]) == 20
    assert s.minDamage(8, [40], [59]) == 320


def test_partition_array_into_k_distinct_groups():
    s = load("13-contests/3659-partition-array-into-k-distinct-groups.py")
    assert s.partitionArray([1, 2, 3, 4], 2) is True
    assert s.partitionArray([3, 5, 2, 2], 2) is True
    assert s.partitionArray([1, 5, 2, 3], 3) is False


def test_find_the_count_of_good_integers():
    s = load("13-contests/3272-find-the-count-of-good-integers.py")
    assert s.countGoodIntegers(3, 5) == 27
    assert s.countGoodIntegers(1, 4) == 2
    assert s.countGoodIntegers(5, 6) == 2468


def test_xor_after_range_multiplication_queries_i():
    s = load("13-contests/3653-xor-after-range-multiplication-queries-i.py")
    assert s.xorAfterQueries([1, 1, 1], [[0, 2, 1, 4]]) == 4
    assert s.xorAfterQueries([2, 3, 1, 5, 4], [[1, 4, 2, 3], [0, 2, 1, 2]]) == 31


def test_maximum_xor_score_subarray_queries():
    s = load("13-contests/3277-maximum-xor-score-subarray-queries.py")
    assert s.maximumSubarrayXor([2, 8, 4, 32, 16, 1], [[0, 2], [1, 4], [0, 5]]) == [12, 60, 60]
    assert s.maximumSubarrayXor([0, 7, 3, 2, 8, 5, 1], [[0, 3], [1, 5], [2, 4], [2, 6], [5, 6]]) == [7, 14, 11, 14, 5]


def test_twisted_mirror_path_count():
    s = load("13-contests/3665-twisted-mirror-path-count.py")
    assert s.uniquePaths([[0, 1, 0], [0, 0, 1], [1, 0, 0]]) == 5
    assert s.uniquePaths([[0, 0], [0, 0]]) == 2
    assert s.uniquePaths([[0, 1, 1], [1, 1, 0]]) == 1


def test_length_of_the_longest_increasing_path():
    s = load("13-contests/3288-length-of-the-longest-increasing-path.py")
    assert s.maxPathLength([[3, 1], [2, 2], [4, 1], [0, 0], [5, 3]], 1) == 3
    assert s.maxPathLength([[2, 1], [7, 0], [5, 6]], 2) == 2


def test_mirror_distance_of_an_integer():
    s = load("13-contests/3783-mirror-distance-of-an-integer.py")
    assert s.mirrorDistance(25) == 27
    assert s.mirrorDistance(10) == 9
    assert s.mirrorDistance(7) == 0


def test_find_the_maximum_sequence_value_of_array():
    s = load("13-contests/3287-find-the-maximum-sequence-value-of-array.py")
    assert s.maxValue([2, 6, 7], 1) == 5
    assert s.maxValue([4, 2, 5, 6, 7], 2) == 2


def test_bulb_switcher_ii():
    s = load("13-contests/672-bulb-switcher-ii.py")
    assert s.flipLights(1, 1) == 2
    assert s.flipLights(2, 1) == 3
    assert s.flipLights(3, 1) == 4


def test_jump_game_ix():
    s = load("13-contests/3660-jump-game-ix.py")
    assert s.maxValue([2, 1, 3]) == [2, 2, 3]
    assert s.maxValue([2, 3, 1]) == [3, 3, 3]


def test_maximum_number_of_moves_to_kill_all_pawns():
    s = load("13-contests/3283-maximum-number-of-moves-to-kill-all-pawns.py")
    assert s.maxMoves(1, 1, [[0, 0]]) == 4
    assert s.maxMoves(0, 2, [[1, 1], [2, 2], [3, 3]]) == 8
    assert s.maxMoves(0, 0, [[1, 2], [2, 4]]) == 3


def test_minimum_moves_to_equal_array_elements_iii():
    s = load("13-contests/3736-minimum-moves-to-equal-array-elements-iii.py")
    assert s.minMoves([2, 1, 3]) == 3
    assert s.minMoves([4, 4, 5]) == 2


def test_select_cells_in_grid_with_maximum_score():
    s = load("13-contests/3276-select-cells-in-grid-with-maximum-score.py")
    assert s.maxScore([[1, 2, 3], [4, 3, 2], [1, 1, 1]]) == 8
    assert s.maxScore([[8, 7, 6], [8, 3, 2]]) == 15


def test_find_missing_elements():
    s = load("13-contests/3731-find-missing-elements.py")
    assert s.findMissingElements([1, 4, 2, 5]) == [3]
    assert s.findMissingElements([7, 8, 6, 9]) == []
    assert s.findMissingElements([5, 1]) == [2, 3, 4]


def test_maximum_value_sum_by_placing_three_rooks_i():
    s = load("13-contests/3256-maximum-value-sum-by-placing-three-rooks-i.py")
    assert s.maximumValueSum([[-3, 1, 1, 1], [-3, 1, -3, 1], [-3, 2, 1, 1]]) == 4
    assert s.maximumValueSum([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == 15
    assert s.maximumValueSum([[1, 1, 1], [1, 1, 1], [1, 1, 1]]) == 3


def test_minimum_sum_after_divisible_sum_deletions():
    s = load("13-contests/3654-minimum-sum-after-divisible-sum-deletions.py")
    assert s.minArraySum([1, 1, 1], 2) == 1
    assert s.minArraySum([3, 1, 4, 1, 5], 3) == 5


def test_count_substrings_that_satisfy_k_constraint_ii():
    s = load("13-contests/3261-count-substrings-that-satisfy-k-constraint-ii.py")
    assert s.countKConstraintSubstrings("0001111", 2, [[0, 6]]) == [26]
    assert s.countKConstraintSubstrings("010101", 1, [[0, 5], [1, 4], [2, 3]]) == [15, 9, 3]


def test_best_time_to_buy_and_sell_stock_using_strategy():
    s = load("13-contests/3652-best-time-to-buy-and-sell-stock-using-strategy.py")
    assert s.maxProfit([4, 2, 8], [-1, 0, 1], 2) == 10
    assert s.maxProfit([5, 4, 3], [1, 1, 0], 2) == 9


def test_find_the_count_of_monotonic_pairs_ii():
    s = load("13-contests/3251-find-the-count-of-monotonic-pairs-ii.py")
    assert s.countOfPairs([2, 3, 2]) == 4
    assert s.countOfPairs([5, 5, 5, 5]) == 126


def test_number_of_perfect_pairs():
    s = load("13-contests/3649-number-of-perfect-pairs.py")
    assert s.perfectPairs([0, 1, 2, 3]) == 2
    assert s.perfectPairs([-3, 2, -1, 4]) == 4
    assert s.perfectPairs([1, 10, 100, 1000]) == 0


def test_find_the_largest_palindrome_divisible_by_k():
    s = load("13-contests/3260-find-the-largest-palindrome-divisible-by-k.py")
    assert s.largestPalindrome(3, 5) == "595"
    assert s.largestPalindrome(1, 4) == "8"
    assert s.largestPalindrome(5, 6) == "89898"


def test_minimum_sensors_to_cover_grid():
    s = load("13-contests/3648-minimum-sensors-to-cover-grid.py")
    assert s.minSensors(5, 5, 1) == 4
    assert s.minSensors(2, 2, 2) == 1


def test_compute_alternating_sum():
    s = load("13-contests/3701-compute-alternating-sum.py")
    assert s.alternatingSum([1, 3, 5, 7]) == -4
    assert s.alternatingSum([100]) == 100


def test_final_array_state_after_k_multiplication_operations_ii():
    s = load("13-contests/3266-final-array-state-after-k-multiplication-operations-ii.py")
    assert s.getFinalState([2, 1, 3, 5, 6], 5, 2) == [8, 4, 6, 5, 6]
    assert s.getFinalState([100000, 2000], 2, 1000000) == [999999307, 999999993]


def test_two_letter_card_game():
    s = load("13-contests/3664-two-letter-card-game.py")
    assert s.score(["aa", "ab", "ba", "ac"], "a") == 2
    assert s.score(["aa", "ab", "ba"], "a") == 1
    assert s.score(["aa", "ab", "ba", "ac"], "b") == 0


def test_count_almost_equal_pairs_ii():
    s = load("13-contests/3267-count-almost-equal-pairs-ii.py")
    assert s.countPairs([1023, 2310, 2130, 213]) == 4
    assert s.countPairs([1, 10, 100]) == 3


def test_maximum_product_of_two_integers_with_no_common_bits():
    s = load("13-contests/3670-maximum-product-of-two-integers-with-no-common-bits.py")
    assert s.maxProduct([1, 2, 3, 4, 5, 6, 7]) == 12
    assert s.maxProduct([5, 6, 4]) == 0
    assert s.maxProduct([64, 8, 32]) == 2048
