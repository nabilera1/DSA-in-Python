# 12. 참고 자료

## 이 책의 바탕 자료

- 「[개정판] 파이썬과 함께하는 자료구조의 이해」의 Part별 파이썬 프로그램, 강의 PPT, 연습문제 해답. 이 책의 코드는 원본 프로그램을 바탕으로 변수명, 주석, 오류를 고쳐 다시 작성했다. 원본과 달라진 점은 [원본 코드 검토 노트](https://github.com/nabilera1/DSA-in-Python/blob/main/teacher/original_code_review.md)에 있다.
- VisuAlgo (visualgo.net, Steven Halim 외, 싱가포르 국립대학교): 단계별 시각화의 아이디어를 참고했다. 화면과 코드는 이 책을 위해 새로 만들었다.

## 교재와 고전

- D. E. Knuth, The Art of Computer Programming, Vol. 1, 3. Addison-Wesley.
- T. H. Cormen, C. E. Leiserson, R. L. Rivest, C. Stein, Introduction to Algorithms, 4th ed., MIT Press, 2022.
- R. Sedgewick, K. Wayne, Algorithms, 4th ed., Addison-Wesley, 2011.

## 단원별 논문과 기사

| 단원 | 자료 |
|---|---|
| Part 1 | D. E. Knuth, "Big Omicron and Big Omega and Big Theta", SIGACT News, 1976. / A. Vaswani 외, "Attention Is All You Need", NeurIPS 2017. |
| Part 2 | A. Newell, H. A. Simon, "The Logic Theory Machine", IRE Trans. Information Theory, 1956. / J. Shrager, "Executable Archaeology: Reanimating the Logic Theorist from its IPL-V Source", arXiv:2603.13514, 2026. |
| Part 3 | K. Samelson, F. L. Bauer, "Sequential Formula Translation", CACM 3(2), 1960. |
| Part 4 | D. A. Huffman, "A Method for the Construction of Minimum-Redundancy Codes", Proc. IRE, 1952. / J. W. J. Williams, "Algorithm 232: Heapsort", CACM, 1964. |
| Part 5 | G. M. Adelson-Velsky, E. M. Landis, 1962. / R. Bayer, E. McCreight, Acta Informatica, 1972. / L. J. Guibas, R. Sedgewick, "A Dichromatic Framework for Balanced Trees", FOCS 1978. / J. L. Bentley, CACM 1975 (k-d 트리). |
| Part 6 | H. Stevens, "Hans Peter Luhn and the Birth of the Hashing Algorithm", IEEE Spectrum, 2018. / P. Indyk, R. Motwani, STOC 1998 (LSH). |
| Part 7 | C. A. R. Hoare, "Quicksort", The Computer Journal, 1962. / J. I. Munro, S. Wild, "Nearly-Optimal Mergesorts", ESA 2018. / D. J. Mankowitz 외, "Faster sorting algorithms discovered using deep reinforcement learning", Nature 618, 2023. |
| Part 8 | E. W. Dijkstra, "A note on two problems in connexion with graphs", Numerische Mathematik 1, 1959. / P. Frana, "An Interview with Edsger W. Dijkstra", CACM, 2010. / B. Haeupler 외, "Universal Optimality of Dijkstra via Beyond-Worst-Case Heaps", FOCS 2024. / R. Duan 외, "Breaking the Sorting Barrier for Directed Single-Source Shortest Paths", STOC 2025. / P. E. Hart, N. J. Nilsson, B. Raphael, 1968 (A*). |

## 파이썬 공식 문서

- collections.deque, heapq, bisect, functools.lru_cache, functools.cmp_to_key: docs.python.org
- 파이썬의 정렬 알고리즘 설명: CPython 저장소의 `Objects/listsort.txt`

## 삽화에 대하여

각 단원의 삽화는 일화의 장면과 아이디어를 단순한 선으로 다시 그린 것이다. 실존 인물의 얼굴은 그리지 않았다. 원본은 `tools/make_illustrations.py`로 다시 만들 수 있다.
