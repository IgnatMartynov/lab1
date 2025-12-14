import requests
url = 'https://dfedorov.spb.ru/python3/sport.txt'
response = requests.get(url)
response.encoding = 'cp1251'
data = response.text
sport_count = {}
all_lines = data.strip().split('\n')
for line in all_lines[1:]:
    columns = line.split('\t')
    if len(columns) >= 4:
        sports_info = columns[3]
        for sport in sports_info.split(','):
            clean_sport = sport.strip().lower()
            if clean_sport:
                if clean_sport in sport_count:
                    sport_count[clean_sport] += 1
                else:
                    sport_count[clean_sport] = 1
sorted_sports = sorted(sport_count.items(), key=lambda item: item[1], reverse=True)
top_3_sports = sorted_sports[:3]
print("Топ 3 вида спорта:")
for place, (sport_name, sport_count) in enumerate(top_3_sports, start=1):
    print(f"{place}. {sport_name}: {sport_count} объектов")