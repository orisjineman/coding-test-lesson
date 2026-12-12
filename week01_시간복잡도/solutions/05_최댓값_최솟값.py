"""
문제: 최댓값 최솟값
링크: https://school.programmers.co.kr/learn/courses/30/lessons/12939
난이도: Lv.1

# 시간복잡도: O(n log n)
# - numbers.sort()가 팀소트(Timsort) 사용 -> 정렬 자체가 O(n log n)
# - 사실 최댓값/최솟값만 필요하면 min()/max()로 각각 한 번씩 훑는 게 더 빠름 (O(n) + O(n) = O(n))
#   -> 정렬(O(n log n))은 "전체 순서"까지 필요할 때 쓰는 거고,
#      최댓값/최솟값처럼 "1등만 필요"할 땐 min()/max()가 더 적합 (과하게 정렬할 필요 없음)
"""


def solution(s: str) -> str:
    str_numbers = s.split(" ")
    numbers = [int(i) for i in str_numbers]
    numbers.sort()

    minimum = numbers[0]
    maximum = numbers[-1]
    return str(minimum) + " " + str(maximum)


if __name__ == "__main__":
    print(solution("1 2 3 4"))     # 예상 결과: "1 4"
    print(solution("-1 -2 -3 -4"))  # 예상 결과: "-4 -1"
