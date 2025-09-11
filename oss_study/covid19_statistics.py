# 함수 정의: 각 지역의 확진자 수를 인구 대비 특정 단위로 정규화
def normalize_data(n_case, n_people, scale):
    norm_cases = []  # 계산된 값을 담을 빈 리스트
    # n_covid 리스트를 반복하면서 인덱스(idx)와 값(n) 동시에 가져오기
    for idx, n in enumerate(n_case):
        # 백만 명당 확진자 수 계산
        value = n / n_people[idx] * scale
        norm_cases.append(value)  # 계산 결과를 리스트에 추가
    return norm_cases  # 모든 지역 계산값 반환

# 지역 이름 리스트
regions  = ['Seoul', 'Gyeongi', 'Busan', 'Gyeongnam', 'Incheon', 'Gyeongbuk', 
            'Daegu', 'Chungnam', 'Jeonnam', 'Jeonbuk', 'Chungbuk', 'Gangwon', 
            'Daejeon', 'Gwangju', 'Ulsan', 'Jeju', 'Sejong']

# 각 지역 인구 수
n_people = [9550227, 13530519, 3359527, 3322373, 2938429, 2630254, 2393626, 
            2118183, 1838353, 1792476, 1597179, 1536270, 1454679, 1441970, 
            1124459, 675883, 365309]

# 각 지역 신규 확진자 수
n_covid  = [644, 529, 38, 29, 148, 28, 41, 62, 23, 27, 27, 33, 16, 40, 20, 5, 4]

# 전국 총 인구 계산
sum_people = sum(n_people)

# 전국 신규 확진자 총합 계산
sum_covid  = sum(n_covid)

# 백만 명당 확진자 계산 (정규화)
norm_covid = normalize_data(n_covid, n_people, 1000000)

# -------------------------
# 인구 통계 출력 (마크다운 형식)
# -------------------------
print("# Korean Population by Region\n")  # 큰 제목
print(" - Total population:", sum_people, "\n")  # 총 인구 소제목
# 테이블 헤더
print("| Region | Population | Ratio (%) |")
print("| ------ | ---------- | --------- |")
# 각 지역 인구 및 비율 출력
for idx, pop in enumerate(n_people):
    ratio = pop / sum_people * 100  # 전체 인구 대비 비율 계산
    print("| %s | %d | %.1f |" % (regions[idx], pop, ratio))
print()  # 빈 줄

# -------------------------
# 코로나 신규 확진자 통계 출력 (마크다운 형식)
# -------------------------
print("# Korean COVID-19 New Cases by Region\n")  # 큰 제목
print(" - Total new cases:", sum_covid, "\n")  # 총 신규 확진자 소제목
# 테이블 헤더
print("| Region | New Cases | Cases per 1M people |")
print("| ------ | --------- | ------------------- |")
# 각 지역 신규 확진자 및 백만 명당 확진자 수 출력
for idx, cases in enumerate(n_covid):
    print("| %s | %d | %.2f |" % (regions[idx], cases, norm_covid[idx]))
