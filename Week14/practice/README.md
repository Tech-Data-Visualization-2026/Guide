# 데이터 시각화 14주차 실습 — 팁 표 데이터 질문 다섯 개의 그림 PNG 6개와 재실행 검산

식당 관리자(팁 표로 질문하는 사용자)에게 데이터 질문 다섯 개의 답 그림을 전달하는 실습. 수업과 같은 순서(데이터 질문 → pandas 요약 → 질문별 차트 → 모델 결과 그림 → PNG 저장과 검산)를 `main.py` 한 개로 만들고, 수업과 다른 열(`total_bill`·`smoker`)로 답하는 PNG 6개를 만든 뒤 다시 실행해도 같은 숫자가 나오는지 확인함.

## 제출 마감 및 push 권한 안내

- 2026년 12월 2일(수) 16:50 한국시간(KST) 전에 GitHub에 제출하세요. push 권한은 16:50부터 차단되며, 일괄 push 권한 회수는 16:50에 실행합니다.
- 마감 후 push 권한은 다시 열리지 않습니다. 마감 시점까지 GitHub에 push한 코드가 채점의 기준입니다.

## 입력과 실행 방법

- 제공 파일: 이 README만 제공, 별도 데이터 파일 없음
- 입력: Seaborn 예제 `tips` 표 244행 × 7열(`sns.load_dataset('tips')`가 첫 실행 때 내려받음, 인터넷 연결 필요)
- 한 행 = 계산 1건
- 열: `total_bill`(계산 금액, 달러) · `tip`(팁, 달러) · `sex` · `smoker`(흡연 여부 `Yes`·`No`) · `day`(`Thur`·`Fri`·`Sat`·`Sun`) · `time`(`Lunch`·`Dinner`) · `size`(인원)
- 파생 열 `tip_pct` = 팁 ÷ 계산 금액 × 100(%), 스크립트에서 직접 추가

```csv
total_bill,tip,sex,smoker,day,time,size
16.99,1.01,Female,No,Sun,Dinner,2
10.34,1.66,Male,No,Sun,Dinner,3
```

- 위 2행 = 내려받는 표의 첫 두 행(문자열 값의 따옴표 생략, 전체 244행)
- 사용 도구: Python 3, NumPy, pandas, Matplotlib, Seaborn, scikit-learn
- 예시 구현 검증 환경: Python 3.12.3, scikit-learn 1.9.1, seaborn 0.13.2, matplotlib 3.10.9, pandas 3.1.0, numpy 2.5.4, scipy 1.18.1
- `requirements.txt`: 위 검증 환경의 패키지 6개를 `이름==버전` 한 줄씩 직접 작성(예: `seaborn==0.13.2`)
- 실행 위치: 본인 저장소의 `Week14/` 폴더(`main.py`가 있는 폴더)

| 명령 | 읽는 대상과 목적 | 바뀌는 파일·확인 결과 |
|---|---|---|
| `python -c "import sklearn, seaborn; print(sklearn.__version__, seaborn.__version__)"` | 설치된 scikit-learn·Seaborn 버전 확인 | 파일 변경 없음, 버전을 `requirements.txt`와 대조 |
| `python main.py` | 팁 표를 읽어 요약·그림·모델 학습, PNG 저장, 검산 | `output/figures/`에 PNG 6개 생성 또는 덮어쓰기, 터미널에 확인 숫자 출력 |
| `python main.py`(두 번째) | 다시 실행해도 같은 결과인지 확인 | 터미널 출력이 첫 실행과 같음 |

- AI로 코드 초안 작성 허용, 실제 출력과 기대값의 대조는 직접 수행
- GUI 창 없이 파일 저장(`savefig`)만으로 완료 가능

## 데이터 질문과 그림 규칙

관리자의 데이터 질문 다섯 개에 수업과 같은 차트 선택 규칙(답의 모양 → 차트)으로 답함. 수업과 바꾼 것은 질문 1–4에 쓰는 열과 질문 5의 학습용 비율(수업 0.75 → 0.8).

| 데이터 질문 | 답의 모양 | 파일과 그림 규칙 |
|---|---|---|
| 1 계산 금액은 보통 얼마인가? | 분포 | `q1_bill.png`: `total_bill`의 확률밀도 히스토그램(구간 폭 2.5, 회색) 위 KDE 곡선 |
| 2 흡연 여부에 따라 평균 팁 비율이 다른가? | 범주 비교 | `q2_smoker.png`: `smoker`별 평균 `tip_pct` 가로 막대, 가로축 0–20 고정 |
| 3 요일·흡연 여부별 계산은 몇 건인가? | 두 범주 조합 | `q3_day_smoker.png`: `pivot_table`(행 `day`, 열 `smoker`, 건수, 빈 조합 0) 히트맵, 컬러바 `count` |
| 4 계산 금액이 크면 팁 비율도 큰가? | 두 수의 관계 | `q4_bill_pct.png`: 가로 `total_bill`·세로 `tip_pct` 산점도, `alpha=0.5` |
| 5 팁을 예측하면 얼마나 맞는가? | 예측과 실제의 차이 | `pred.png`: 예측값-실제값 산점도 + 대각선 · `resid.png`: 잔차 그림 + 0의 가로선 + 예측 3달러의 회색 점선 세로선 |

- 범주 비교에 선 그래프를 쓰지 않음(범주 사이 추세로 읽힘), 막대는 0에서 시작
- 그림의 세부 모양(크기·색)은 자유, 위 표의 차트 종류·축의 열·고정 범위는 지킴

## 처리 순서

1. 스크립트 시작에서 `tips`를 읽고 `tip_pct` 열 추가, `Path('output/figures').mkdir(parents=True, exist_ok=True)`
2. **요약**: `total_bill` 평균·중앙값, `groupby('smoker').agg(n=('tip_pct', 'count'), avg=('tip_pct', 'mean'))`, `pivot_table(index='day', columns='smoker', values='tip', aggfunc='count', fill_value=0)`
3. **질문 1–4 차트**: 위 그림 규칙대로 그림 4개
4. **질문 5 모델 결과**: 정답 `y` = `tip`, 특징 `X` = `tip`·`tip_pct`를 뺀 표의 `pd.get_dummies(..., dtype=int)`, `train_test_split(X, y, train_size=0.8, random_state=0)`, `LinearRegression()` 학습 → 평가용 예측값 → 잔차 = 실제 − 예측 → 그림 2개, 예측 3달러 미만·이상 두 묶음의 잔차 표준편차
5. **저장과 검산**: PNG 6개를 `savefig`로 저장, `assert`로 전체 244행·흡연 여부 건수 합·히트맵 칸 건수 합이 244인지 확인
6. 터미널에 아래 확인 숫자 출력

## 기대 출력

```text
bill mean/median: 19.79 17.8
          n    avg
smoker            
Yes      93  16.32
No      151  15.93
smoker  Yes  No
day            
Thur     17  45
Fri      15   4
Sat      42  45
Sun      19  57
test n, R2: 49 0.555
pred<3 n, resid std: 36 0.6 1.45
PNG: 6
```

| 확인값 | 기대값 | 의미 |
|---|---:|---|
| 계산 금액 평균·중앙값 | 19.79, 17.8 | 평균 > 중앙값 → 큰 금액 쪽으로 긴 꼬리 |
| 흡연 여부별 평균 팁 비율 | Yes 16.32, No 15.93 | 차이 0.39%p, 막대 길이 거의 같음 |
| 요일·흡연 여부 건수 | 금 No 4건, 일 No 57건 | 칸마다 건수가 크게 다름 |
| 평가용 건수·R² | 49, 0.555 | `train_size=0.8`의 평가용 49건에서의 결정계수 |
| 예측 3달러 미만 건수·잔차 표준편차(미만, 이상) | 36, 0.6, 1.45 | 예측 3달러 이상 13건의 잔차 퍼짐이 약 2.4배 |

| 그림 | 반드시 보이는 요소 |
|---|---|
| `q1_bill.png` | 회색 막대 위 곡선 1개, 봉우리가 15달러 근처, 오른쪽(큰 금액)으로 긴 꼬리 |
| `q2_smoker.png` | 가로 막대 2개(Yes·No), 가로축 0–20, 두 막대가 16 근처에서 끝남 |
| `q3_day_smoker.png` | 4행(Thur·Fri·Sat·Sun) × 2열(Yes·No) 칸, Fri-No 칸이 가장 옅고 Sun-No 칸이 가장 진함, 컬러바 `count` |
| `q4_bill_pct.png` | 점 244개, 계산 금액이 커져도 팁 비율이 커지지 않음 |
| `pred.png` | 0–10 정사각 범위의 점과 검은 대각선 |
| `resid.png` | 0의 검은 가로선과 3의 회색 점선 세로선, 예측값이 큰 오른쪽에서 점이 위아래로 더 넓게 퍼짐 |

- 해석 범위: 이 식당 244건과 지정 분할(`random_state=0`)의 결과, 다른 식당·다른 분할의 R²에 대한 주장 아님
- 확인 숫자만으로 완료 판정 불가 → PNG 6개의 실제 내용을 함께 확인
- 검산값의 적용 범위: 위 검증 환경에서의 값, 다른 버전에서는 R² 등이 달라질 수 있음

## 재실행 확인

- 같은 폴더에서 `python main.py`를 두 번 실행 → 두 번의 터미널 출력이 같음
- 출력이 달라지면 `train_test_split`의 `random_state=0` 누락 확인

## 제출 형식

- 위치: 본인 수업 저장소의 `Week14/`
- 필수 파일: 안내문 `README.md`, 작성한 `main.py`·`requirements.txt`, `output/figures/` 안 PNG 6개
- 제출 방식: 위 파일을 commit해 push
- 제출 완료 확인: GitHub 웹에서 `Week14/output/figures/`의 PNG 6개 열람, 최신 commit에 `main.py`·`requirements.txt` 포함 확인

## 전체 작성량 기준

- 직접 작성한 Python 소스·설정·문서·제출 주소 파일을 모두 합쳐 빈 줄·주석 포함 100줄 이내
- 집계 대상: `main.py`·`requirements.txt`
- 제외 대상: 제공 README·내려받은 데이터·자동 생성 파일(`output/` 안 PNG)·외부 라이선스 원문
- 템플릿과 생성 결과는 중복 집계하지 않고 직접 작성한 틀 원본만 집계
- Python 소스는 한 개 유지, 줄 수를 줄이기 위한 읽기 어려운 압축은 불필요
- 검증한 예시 구현: `main.py` 81줄, `requirements.txt` 6줄, 합계 87줄

## 평가기준

| 평가기준 | 제출물의 직접 증거 |
|---|---|
| 제출한 Python 소스가 .py 파일 한 개이고, 직접 작성한 소스·설정·문서의 합계가 100줄 이내인가? | 소스 파일 개수와 `main.py`·`requirements.txt`의 빈 줄·주석을 포함한 전체 줄 수 |
| 질문마다 답의 모양에 맞는 차트와 모델 결과 그림 2개를 한 번의 실행으로 만드는가? | `main.py`의 `histplot`·`kdeplot`, 0부터의 `barh`, `pivot_table`·`imshow`·`colorbar`, `scatter`, 예측값-실제값 산점도·잔차 그림, 위 표의 그림 요소가 보이는 PNG 6개 |
| 확인 숫자가 기대 출력과 같고, 다시 실행해도 같은가? | 채점자가 제출 commit의 `main.py`를 두 번 실행한 터미널 출력과 위 기대 출력의 대조 |
