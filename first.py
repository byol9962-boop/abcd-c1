import pandas as pd

# 엑셀 파일 읽기
df = pd.read_excel(r"C:\jingyun\abcd_c\파일명.xlsx")

# 데이터 확인
print("데이터 크기:", df.shape)
print("컬럼명:", df.columns.tolist())
print("\n데이터 미리보기:")
print(df.head())

# 기본 정보
print("\n데이터 정보:")
print(df.info())

# 기본 통계
print("\n기본 통계:")

print(df.describe())
12312321231
