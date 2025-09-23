# NumPy 완전 학습 가이드

## 📖 목차
1. [NumPy 소개](#numpy-소개)
2. [환경 설정 및 기본 문법](#환경-설정-및-기본-문법)
3. [배열 생성과 기본 속성](#배열-생성과-기본-속성)
4. [배열 생성 함수들](#배열-생성-함수들)
5. [배열 인덱싱과 슬라이싱](#배열-인덱싱과-슬라이싱)
6. [배열 연산](#배열-연산)
7. [통계 함수](#통계-함수)
8. [실습 예제 완전 분석](#실습-예제-완전-분석)
9. [핵심 개념 정리](#핵심-개념-정리)
10. [자주 하는 실수와 해결법](#자주-하는-실수와-해결법)

---

## NumPy 소개

**NumPy(Numerical Python)**는 파이썬에서 과학 계산을 위한 핵심 라이브러리입니다.

### 왜 NumPy를 사용하는가?

| 비교 항목 | 파이썬 리스트 | NumPy 배열 |
|----------|--------------|------------|
| **속도** | 느림 | 빠름 (C 구현) |
| **메모리** | 많이 사용 | 효율적 |
| **연산** | 반복문 필요 | 벡터화 |
| **타입** | 혼합 가능 | 동일 타입 |

```python
# 속도 비교 예제
import time
import numpy as np

# 파이썬 리스트로 백만 개 원소 더하기
python_list = list(range(1000000))
start = time.time()
result = [x * 2 for x in python_list]
python_time = time.time() - start

# NumPy 배열로 같은 작업
numpy_array = np.arange(1000000)
start = time.time()
result = numpy_array * 2
numpy_time = time.time() - start

print(f"파이썬 리스트: {python_time:.4f}초")
print(f"NumPy 배열: {numpy_time:.4f}초")
print(f"NumPy가 {python_time/numpy_time:.1f}배 빠름!")
```

---

## 환경 설정 및 기본 문법

### NumPy 설치 및 가져오기

```bash
# 설치
pip install numpy
```

```python
# 한글 인코딩 선언 (파일 맨 위에)
# -*- coding: utf-8 -*-

# NumPy 가져오기 (관례적으로 np 별칭 사용)
import numpy as np
```

### 기본 데이터 타입

NumPy는 다양한 데이터 타입을 지원합니다:

```python
# 정수형
int_array = np.array([1, 2, 3], dtype=np.int32)
print("정수 배열:", int_array.dtype)  # int32

# 실수형  
float_array = np.array([1.0, 2.0, 3.0], dtype=np.float64)
print("실수 배열:", float_array.dtype)  # float64

# 불린형
bool_array = np.array([True, False, True], dtype=np.bool_)
print("불린 배열:", bool_array.dtype)  # bool

# 문자열
str_array = np.array(['a', 'b', 'c'], dtype='U1')
print("문자 배열:", str_array.dtype)  # <U1
```

---

## 배열 생성과 기본 속성

### 1. 리스트에서 NumPy 배열로 변환 (numpy_study.py 기반)

```python
# -*- coding: utf-8 -*-
import numpy as np

# 2차원 리스트 생성
a = [[1,2,3], [4,5,6]]  # 파이썬 리스트
b = np.array(a)         # NumPy 배열로 변환

print("파이썬 리스트:")
print(a)                # [[1, 2, 3], [4, 5, 6]]
print("타입:", type(a))  # <class 'list'>

print("\nNumPy 배열:")
print(b)                # [[1 2 3]
                        #  [4 5 6]]
print("타입:", type(b))  # <class 'numpy.ndarray'>
```

### 2. 배열의 기본 속성

```python
b = np.array([[1,2,3], [4,5,6]])

print("차원 수 (ndim):", b.ndim)        # 2
print("형태 (shape):", b.shape)         # (2, 3) - 2행 3열
print("전체 크기 (size):", b.size)       # 6
print("데이터 타입 (dtype):", b.dtype)   # int64 (환경에 따라 다름)
print("원소 크기 (itemsize):", b.itemsize, "바이트")  # 8
print("총 바이트 (nbytes):", b.nbytes)   # 48
```

### 3. 배열 원소 접근

```python
b = np.array([[1,2,3], [4,5,6]])

# 개별 원소 접근
print("b[0,0] =", b[0,0])  # 1 (첫 번째 행, 첫 번째 열)
print("b[0,1] =", b[0,1])  # 2 (첫 번째 행, 두 번째 열)
print("b[1,2] =", b[1,2])  # 6 (두 번째 행, 세 번째 열)

# 행/열 전체 접근
print("첫 번째 행:", b[0])     # [1 2 3]
print("첫 번째 열:", b[:,0])   # [1 4]
```

---

## 배열 생성 함수들

### 1. 영행렬과 일행렬 (numpy_study.py 기반)

```python
# 영행렬 (0으로 채워진 배열)
c = np.zeros((2,2))      # 2x2 영행렬
print("2x2 영행렬:")
print(c)
# [[0. 0.]
#  [0. 0.]]

d = np.zeros((5))        # 1차원 영배열
print("1차원 영배열:")
print(d)                 # [0. 0. 0. 0. 0.]

# 일행렬 (1로 채워진 배열)
e = np.ones((2,2))       # 2x2 일행렬
print("2x2 일행렬:")
print(e)
# [[1. 1.]
#  [1. 1.]]

# 특정 값으로 채우기
f = np.full((2,3), 5)    # 2x3 배열을 5로 채움
print("2x3 배열 (값: 5):")
print(f)
# [[5 5 5]
#  [5 5 5]]
```

### 2. 기타 유용한 생성 함수들

```python
# 단위 행렬 (대각선이 1)
identity = np.eye(3)
print("3x3 단위 행렬:")
print(identity)
# [[1. 0. 0.]
#  [0. 1. 0.]
#  [0. 0. 1.]]

# 대각 행렬
diagonal = np.diag([1, 2, 3])
print("대각 행렬:")
print(diagonal)
# [[1 0 0]
#  [0 2 0]
#  [0 0 3]]

# 범위 배열
range_array = np.arange(0, 10, 2)  # 시작, 끝, 간격
print("범위 배열:", range_array)    # [0 2 4 6 8]

# 균등 분할
linspace_array = np.linspace(0, 1, 5)  # 0부터 1까지 5등분
print("균등 분할:", linspace_array)     # [0.   0.25 0.5  0.75 1.  ]

# 랜덤 배열
random_array = np.random.random((2, 3))
print("2x3 랜덤 배열:")
print(random_array)
```

---

## 배열 인덱싱과 슬라이싱

### 1. 기본 슬라이싱 (numpy_study2.py 기반)

```python
# -*- coding: utf-8 -*-
import numpy as np

# 3x3 배열 생성
lst = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
arr = np.array(lst)
print("원본 배열:")
print(arr)
# [[1 2 3]
#  [4 5 6]
#  [7 8 9]]
```

#### 슬라이싱 예제들

```python
# 첫 2행, 첫 2열 추출
a = arr[0:2, 0:2]
print("arr[0:2, 0:2]:")
print(a)
# [[1 2]
#  [4 5]]

# 2-3행(인덱스 1,2), 2-3열(인덱스 1,2) 추출
b = arr[1:3, 1:3]
print("arr[1:3, 1:3]:")
print(b)
# [[5 6]
#  [8 9]]

# 2행부터 끝까지, 2열부터 끝까지
a = arr[1:, 1:]
print("arr[1:, 1:]:")
print(a)
# [[5 6]
#  [8 9]]
```

### 2. 고급 슬라이싱 패턴

```python
arr = np.array([
    [10, 11, 12, 13],
    [14, 15, 16, 17],
    [18, 19, 20, 21]
])

# 전체 행, 특정 열들
print("모든 행의 1,3번째 열:")
print(arr[:, [0, 2]])
# [[10 12]
#  [14 16]
#  [18 20]]

# 역순으로 출력
print("행 역순:")
print(arr[::-1])
# [[18 19 20 21]
#  [14 15 16 17]
#  [10 11 12 13]]

print("열 역순:")
print(arr[:, ::-1])
# [[13 12 11 10]
#  [17 16 15 14]
#  [21 20 19 18]]

# 2칸씩 건너뛰기
print("2칸씩 건너뛰며 선택:")
print(arr[::2, ::2])
# [[10 12]
#  [18 20]]
```

---

## 배열 연산

### 1. 원소별(Element-wise) 연산 (numpy_study3.py 기반)

```python
# -*- coding: utf-8 -*-
import numpy as np

# 1차원 배열 연산
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("배열 a:", a)  # [1 2 3]
print("배열 b:", b)  # [4 5 6]

# 덧셈
c = a + b
print("a + b =", c)  # [5 7 9]
# 주석: c = np.add(a, b)와 동일

# 곱셈 (원소별 곱셈, 주의: 행렬곱이 아님!)
c = np.multiply(a, b)
print("a * b =", c)  # [4 10 18]
# 주석: c = a * b와 동일

# 나눗셈
c = np.divide(a, b)
print("a / b =", c)  # [0.25 0.4 0.5]
# 주석: c = a / b와 동일
```

**⚠️ 주의사항**: 파일에서 주석이 `# [-3 -3 -3]`로 되어 있는데, 실제 결과는 `[5 7 9]`입니다.

### 2. 행렬 곱셈 (numpy_study3.py 기반)

```python
# 2차원 배열 행렬 곱셈
arr1 = [[1,2], [3,4]]
arr2 = [[5,6], [7,8]]
a = np.array(arr1)
b = np.array(arr2)

print("행렬 a:")
print(a)
# [[1 2]
#  [3 4]]

print("행렬 b:")
print(b)
# [[5 6]
#  [7 8]]

# 행렬 곱셈
c = np.dot(a, b)
print("행렬 곱셈 결과:")
print(c)
# [[19 22]
#  [43 50]]
```

#### 행렬 곱셈 계산 과정 설명

```
c = a × b 계산:

c[0,0] = a[0,0]×b[0,0] + a[0,1]×b[1,0] = 1×5 + 2×7 = 5 + 14 = 19
c[0,1] = a[0,0]×b[0,1] + a[0,1]×b[1,1] = 1×6 + 2×8 = 6 + 16 = 22
c[1,0] = a[1,0]×b[0,0] + a[1,1]×b[1,0] = 3×5 + 4×7 = 15 + 28 = 43
c[1,1] = a[1,0]×b[0,1] + a[1,1]×b[1,1] = 3×6 + 4×8 = 18 + 32 = 50

결과: [[19, 22], [43, 50]]
```

### 3. 다양한 행렬 곱셈 방법

```python
# 방법 1: np.dot() 함수
result1 = np.dot(a, b)

# 방법 2: @ 연산자 (Python 3.5+)
result2 = a @ b

# 방법 3: matmul 함수
result3 = np.matmul(a, b)

print("모든 결과가 같음:", np.array_equal(result1, result2) and np.array_equal(result2, result3))
```

---

## 통계 함수

### 1. 기본 통계 함수들 (numpy_matrix.py 기반)

```python
# -*- coding: utf-8 -*-
import numpy as np

# 2x3 배열 생성
a = np.array([[-1, 2, 3], [3, 4, 8]])
print("원본 배열:")
print(a)
# [[-1  2  3]
#  [ 3  4  8]]

# 전체 통계
s = np.sum(a)  # 변수에 저장 (실제로는 사용 안 함)
print('전체 합계 =', a.sum())           # 19
print('평균 =', a.mean())               # 3.1666666666666665
print('표준편차 =', a.std())            # 3.0912061651652345  
print('전체 곱 =', a.prod())            # -576
```

### 2. axis 매개변수를 활용한 축별 통계

```python
# 열별 합계 (axis=0: 행 방향으로 연산)
print('열별 합계 =', a.sum(axis=0))     # [ 2  6 11]

# 행별 합계 (axis=1: 열 방향으로 연산)  
print('행별 합계 =', a.sum(axis=1))     # [ 4 15]
```

#### 계산 검증

```
원본 배열: [[-1, 2, 3], [3, 4, 8]]

전체 합계: (-1) + 2 + 3 + 3 + 4 + 8 = 19

열별 합계 (axis=0):
- 첫 번째 열: (-1) + 3 = 2
- 두 번째 열: 2 + 4 = 6  
- 세 번째 열: 3 + 8 = 11
결과: [2, 6, 11]

행별 합계 (axis=1):
- 첫 번째 행: (-1) + 2 + 3 = 4
- 두 번째 행: 3 + 4 + 8 = 15
결과: [4, 15]

전체 곱: (-1) × 2 × 3 × 3 × 4 × 8 = -576
```

### 3. 기타 유용한 통계 함수들

```python
data = np.array([[1, 5, 2], [8, 3, 7]])

# 최대값과 최소값
print("최대값:", np.max(data))          # 8
print("최소값:", np.min(data))          # 1
print("행별 최대값:", np.max(data, axis=1))  # [5, 8]
print("열별 최소값:", np.min(data, axis=0))  # [1, 3, 2]

# 최대값과 최소값의 위치
print("최대값 위치:", np.argmax(data))   # 3 (평면화된 인덱스)
print("최소값 위치:", np.argmin(data))   # 0

# 중간값과 분위수
print("중간값:", np.median(data))        # 4.0
print("75% 분위수:", np.percentile(data, 75))  # 6.5

# 분산과 표준편차
print("분산:", np.var(data))            # 7.25
print("표준편차:", np.std(data))         # 2.693...

# 누적 통계
print("누적 합:", np.cumsum(data.flatten()))
# [ 1  6  8 16 19 26] (평면화 후 누적 합)
```

---

## 실습 예제 완전 분석

### 📁 1. numpy_study.py - NumPy 기초

**학습 목표**: 파이썬 리스트와 NumPy 배열의 차이, 배열 속성 이해

```python
# -*- coding: utf-8 -*-
import numpy as np

# 1단계: 리스트에서 배열로 변환
a = [[1,2,3], [4,5,6]]  # 2차원 리스트
b = np.array(a)         # NumPy 배열로 변환

# 2단계: 타입 비교
print(a)          # [[1, 2, 3], [4, 5, 6]]
print(type(a))    # <class 'list'>
print(b)          # [[1 2 3]
                  #  [4 5 6]]
print(type(b))    # <class 'numpy.ndarray'>

# 3단계: 배열 속성 확인
print(b.ndim)     # 2 (차원 수)
print(b.shape)    # (2, 3) (2행 3열)

# 4단계: 원소 접근
print(b[0,0])     # 1
print(b[0,1])     # 2

# 5단계: 다양한 배열 생성
c = np.zeros((2,2))      # 영행렬
d = np.zeros((5))        # 1차원 영배열  
e = np.ones((2,2))       # 일행렬
f = np.full((2,3), 5)    # 특정 값으로 채우기
```

**핵심 포인트**:
- 리스트와 배열의 출력 형태 차이 (콤마 유무)
- `ndim`과 `shape`으로 배열 구조 파악
- 다양한 초기화 함수들

---

### 📁 2. numpy_study2.py - 슬라이싱

**학습 목표**: 2차원 배열에서의 슬라이싱 기법

```python
# -*- coding: utf-8 -*-
import numpy as np

# 1단계: 3x3 배열 생성
lst = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
arr = np.array(lst)

# 2단계: 다양한 슬라이싱
a = arr[0:2, 0:2]  # 좌상단 2x2
print(a)           # [[1 2]
                   #  [4 5]]

b = arr[1:3, 1:3]  # 우하단 2x2
print(b)           # [[5 6]
                   #  [8 9]]

a = arr[1:, 1:]    # 인덱스 1부터 끝까지
print(a)           # [[5 6]
                   #  [8 9]]
```

**시각적 이해**:
```
원본 배열:        arr[0:2, 0:2]:     arr[1:3, 1:3]:
[1 2 3]          [1 2]              [5 6]
[4 5 6]    →     [4 5]        →     [8 9]
[7 8 9]
```

---

### 📁 3. numpy_study3.py - 배열 연산

**학습 목표**: 원소별 연산과 행렬 곱셈의 차이

```python
# -*- coding: utf-8 -*-
import numpy as np

# 1단계: 1차원 배열 원소별 연산
a = np.array([1,2,3])
b = np.array([4,5,6])

c = a + b                    # [5 7 9] (실제 결과)
c = np.multiply(a, b)        # [4 10 18]  
c = np.divide(a, b)          # [0.25 0.4 0.5]

# 2단계: 2차원 배열 행렬 곱셈
arr1 = [[1,2],[3,4]]
arr2 = [[5,6],[7,8]]
a = np.array(arr1)
b = np.array(arr2)
c = np.dot(a, b)             # [[19 22], [43 50]]
```

**연산 비교**:
```
원소별 곱셈:    행렬 곱셈:
[1 2] * [5 6]   [1 2] dot [5 6]
[3 4]   [7 8]   [3 4]     [7 8]
    ↓               ↓
[5  12]         [19 22]
[21 32]         [43 50]
```

---

### 📁 4. numpy_matrix.py - 통계 함수

**학습 목표**: 다양한 통계 함수와 축(axis) 개념

```python
# -*- coding: utf-8 -*-
import numpy as np

# 1단계: 배열 생성과 기본 통계
a = np.array([[-1,2,3],[3,4,8]])
s = np.sum(a)  # 전체 합을 변수에 저장

# 2단계: 다양한 통계값 출력
print('sum=', a.sum())              # 19
print('sum by row=', a.sum(axis=0)) # [2 6 11] (열별)
print('sum by row=', a.sum(axis=1)) # [4 15] (행별)
print('mean=', a.mean())            # 3.1666...
print('sd=', a.std())               # 3.0912...
print('product=', a.prod())         # -576
```

**주석 오류 수정**:
- 파일에서 `#행방향`, `#가로방향` 주석이 있지만
- `axis=0`은 **열별** 연산 (각 열의 합)
- `axis=1`은 **행별** 연산 (각 행의 합)

---

## 핵심 개념 정리

### 💡 axis 매개변수 완전 정복

axis는 NumPy에서 가장 헷갈리는 개념 중 하나입니다.

```python
arr = np.array([[1, 2, 3],
                [4, 5, 6]])

# axis=0: 첫 번째 차원(행)을 따라 연산 → 열별 결과
print("axis=0 (열별):", arr.sum(axis=0))  # [5 7 9]

# axis=1: 두 번째 차원(열)을 따라 연산 → 행별 결과  
print("axis=1 (행별):", arr.sum(axis=1))  # [6 15]
```

**기억법**: 
- axis=N → N번째 차원이 **사라짐**
- axis=0 → 행이 사라짐 → 열별 결과
- axis=1 → 열이 사라짐 → 행별 결과

### 🔄 연산자 vs 함수

| 연산 | 연산자 | 함수 | 언제 사용? |
|------|--------|------|-----------|
| 덧셈 | `a + b` | `np.add(a, b)` | 연산자가 간편 |
| 곱셈 | `a * b` | `np.multiply(a, b)` | 원소별 곱셈 |
| 행렬곱 | `a @ b` | `np.dot(a, b)` | 선형대수 |
| 거듭제곱 | `a ** 2` | `np.power(a, 2)` | 지수 연산 |

### 📊 브로드캐스팅 규칙

서로 다른 크기의 배열도 연산 가능합니다:

```python
# 스칼라와 배열
arr = np.array([1, 2, 3])
result = arr + 10      # [11, 12, 13]

# 서로 다른 크기 배열
arr2d = np.array([[1, 2, 3],
                  [4, 5, 6]])   # 2x3
arr1d = np.array([10, 20, 30])  # 1x3

result = arr2d + arr1d          # 2x3
# [[11 22 33]
#  [14 25 36]]
```

---

## 자주 하는 실수와 해결법

### ❌ 실수 1: 원소별 곱셈과 행렬 곱셈 혼동

```python
# 잘못된 생각
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
result = a * b  # 이게 행렬 곱셈이라고 생각 ❌

# 올바른 이해
element_wise = a * b      # 원소별 곱셈: [[5, 12], [21, 32]]
matrix_mult = np.dot(a, b)  # 행렬 곱셈: [[19, 22], [43, 50]]
```

### ❌ 실수 2: axis 매개변수 혼동

```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

# 헷갈리는 부분
print(arr.sum(axis=0))  # [5 7 9] - 각 열의 합
print(arr.sum(axis=1))  # [6 15] - 각 행의 합

# 기억법: axis=N이면 N번째 차원이 사라진다!
```

### ❌ 실수 3: 슬라이싱에서 끝 인덱스는 포함되지 않음

```python
arr = np.array([0, 1, 2, 3, 4])

print(arr[1:3])   # [1 2] - 3은 포함되지 않음!
print(arr[1:4])   # [