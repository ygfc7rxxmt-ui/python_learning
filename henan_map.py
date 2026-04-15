import json
from pyecharts.charts import Map
from pyecharts.options import*
f = open('D:/疫情.txt', 'r', encoding='UTF-8')
data = f.read()
f.close()
data_dict = json.loads(data)
henan_data_list = data_dict['areaTree'][0]['children'][3]['children']
henan_city_data = []
for cities in henan_data_list:
    city_name = cities['name'] + '市'
    city_confirm = cities['total']['confirm']
    henan_city_data.append((city_name,city_confirm))
print(henan_city_data)
henan_map = Map()
henan_map.add('各城市确诊人数', henan_city_data, '河南')
henan_map.set_global_opts(
    title_opts=TitleOpts(title = '河南疫情地图'),
    visualmap_opts=VisualMapOpts(
        is_show=True,
        is_piecewise=True,
        pieces=[
            {'min':1, 'max':9, 'lable':'1-9人', 'color':'#CCFFFF'},
            {'min':10, 'max':99, 'lable':'10-99人', 'color':'#FFFF99'},
            {'min':100, 'max':199, 'lable':'100-199人', 'color':'#FF9966'},
            {'min':200, 'max':299, 'lable':'200-299人', 'color':'#FF6666'},
            {'min':300,  'lable':'300人以上', 'color':'#CC3333'},
        ]
    )
)
henan_map.render('henan_map.html')