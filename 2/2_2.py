from collections import defaultdict

input = 'gogvbvbrgbbrrovogvgovgoboobbooogrvogoovbgvvrbbgbgoovrbbvgobgrgbgrvorbovvbbbbbvobgrovoggbvogbgvggggorovbggbogovrrrogvbroovgvoobbgbgoobbggvbgoooggooboobgoorrrovobgbrvogvoggrbogrbovboooborvggvovrbobvooobvbgorobrbgvgobbogbbvvbooobooggobggobovoogvogobobbggbbbbobbbvboovrobrrvgovgrggobvvobrbvvvorbobvoboovrgrobvvoobvbrrbobvooobobovobrovobvvrbbbgvbbrvrovbobgrgvovoobrovrboogggvbboobbvgbbobrvvvorgooogbbggbbrggovgbrrvvrboggbbrbrrvovrbggogvvvvooogobovvggvrboggrgbrbogrvggbbbbbrroogobbgbovrbovovbboggboborbvrvrbgoobbbbobrbvvvgvrbvrvrgbvoobvvvvvbgvbbvbobvgbgvoroborrborrbrbgvobgobrborogbovrorgvgobogvrbvgvbbvgbvorogvobbggbrogooboobrgrbovvbbovgbbrrbgogoorrgbvovvogovogvbggggbbbvogobbgoorbvgvbvrvbbrgggbbrgvoovvgobbbvbogbvbovrgooboogvvbrbovoggrbooogrorgogbrgorrrorvovoovovoogrbgbgvbbbvrvgvobbbvrbgobboovrgvbooooovgboorogbbbbrrvgvgovbogroggbooorvvooovbboobrbbvoobrgbobovvvobooboogbrvvbbbrogrbobrggvborbbogboovoovbovrrobgovgbbbbrbvgrroobovbbrrboorvogobvoovrbbobbgbovbogbgovbrobrgooogrgrbrvvvgobbggorggvrobvgbbvvooogoovrbbvoogvooorv'



color_count = defaultdict(int)
for c in input:
    color_count[c] += 1


colors_opt = [
    'r',
    'v',
    'b',
    'g',
    'y',
    'o',
]

colors = [
    'r',
    'o',
    'y',
    'g',
    'b',
    'v',
]

colors_ind_map = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

color_dist_map = []

for o_i, origin in enumerate(colors):
    tmp = []
    for d_i, destination in enumerate(colors):
       dist = d_i - o_i
       tmp.append(dist + 6 if dist <= 0 else dist) 
    color_dist_map.append(tmp)

solution = 0
current = 'r'
for color in colors_opt:
    if color_count[color] > 0:
        solution += (6 * (color_count[color] - 1))
        solution += color_dist_map[colors_ind_map[current]][colors_ind_map[color]]
        current = color

print(solution)
    
    