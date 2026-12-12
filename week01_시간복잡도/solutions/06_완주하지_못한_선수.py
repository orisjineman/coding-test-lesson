"""
문제: 완주하지 못한 선수
링크: https://school.programmers.co.kr/learn/courses/30/lessons/42576
난이도: Lv.1

이번 주 핵심 문제! 아래 3가지 방식을 전부 구현해보자.
  1) solution_brute_force : 완전탐색 (이중 반복) -> O(n*m)
  2) solution_sort        : 정렬 후 비교          -> O(n log n)
  3) solution_hash        : 해시맵(Counter) 이용   -> O(n)

세 방식의 핵심 차이:
  - brute_force: 매번 completion 전체를 다시 뒤져서 "있나 없나" 확인 (미리 정리 안 함)
  - sort       : 양쪽을 미리 정렬해두면, 같은 인덱스끼리 바로 1:1 비교 가능 (다시 안 뒤짐)
  - hash       : 이름별 등장 횟수를 미리 세어두면(Counter), 하나씩 카운트만 차감 (다시 안 뒤짐)
  => "미리 정리해두고 재활용"하면 매번 처음부터 다시 찾지 않아도 돼서 더 빨라짐
"""

from collections import Counter


def solution_brute_force(participant: list, completion: list) -> str:
    # 시간복잡도: O(n*m)  (n=참가자 수, m=완주자 수)
    # - "in" 연산 자체가 리스트 순회라 O(m), 그걸 참가자 n명마다 반복 -> O(n*m)
    completion_copy = completion.copy()
    for name in participant:
        if name in completion_copy:        # O(m)
            completion_copy.remove(name)   # O(m), 같은 이름이어도 "맨 앞 1개만" 지워져서
                                            # 1:1 매칭이 정확히 맞춰짐 (중복 이름 처리의 핵심)
        else:
            return name


def solution_sort(participant: list, completion: list) -> str:
    # 시간복잡도: O(n log n)
    # - sorted()가 팀소트(Timsort) 사용 -> 정렬 자체가 O(n log n)
    # - 정렬 후 비교하는 for문 자체는 O(n)이지만, 정렬 비용이 더 커서 전체는 O(n log n)
    # 주의: list.sort()는 반환값이 None이라 participant.copy().sort() 처럼 한 줄로 쓰면 안 됨
    #       (sorted(participant)처럼 새 리스트를 반환하는 함수를 써야 함)
    participant_sorted = sorted(participant)
    completion_sorted = sorted(completion)

    for i in range(len(completion_sorted)):
        if participant_sorted[i] != completion_sorted[i]:
            return participant_sorted[i]

    return participant_sorted[-1]   # 끝까지 다 같았다면, 맨 뒤에 남는 한 명이 완주 못 한 선수


def solution_hash(participant: list, completion: list) -> str:
    # 시간복잡도: O(n)
    # - Counter(completion) 만드는 데 O(m), participant 순회하며 카운트 차감 O(n) -> 합쳐서 O(n+m) = O(n)
    # 주의: 조건은 반드시 "< 0" 이어야 함 ("<= 0"으로 하면 버그)
    #   - 카운트가 정확히 0이 되는 건 "완주자와 1:1로 딱 맞게 매칭된 정상 상황"
    #   - 0보다 더 내려가야(-1 이하) "짝이 없어서 초과됐다 = 완주 못 했다"는 뜻
    completion_count = Counter(completion)
    for name in participant:
        completion_count[name] -= 1
        if completion_count[name] < 0:
            return name


if __name__ == "__main__":
    p1 = ["leo", "kiki", "eden"]
    c1 = ["eden", "kiki"]
    print(solution_brute_force(p1, c1))   # 예상 결과: "leo"
    print(solution_sort(p1, c1))          # 예상 결과: "leo"
    print(solution_hash(p1, c1))          # 예상 결과: "leo"

    # 참가자 순서를 바꿔도(완주자 쪽에 정확히 1번만 있는 이름이 먼저 나와도) 틀리지 않는지 확인용
    p2 = ["kiki", "leo", "eden"]
    print(solution_hash(p2, c1))          # 예상 결과: "leo"

    # 이름이 중복되는 경우 확인용
    p3 = ["mislav", "stanko", "mislav", "ana"]
    c3 = ["stanko", "ana", "mislav"]
    print(solution_brute_force(p3, c3))   # 예상 결과: "mislav"
    print(solution_sort(p3, c3))          # 예상 결과: "mislav"
    print(solution_hash(p3, c3))          # 예상 결과: "mislav"
