import pandas
data=pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
color=data.Primary_Fur_Color
red=0
grey=0
black=0
for colors in color:
    if colors=="Cinnamon":
        red+=1
    elif colors=="Gray":
        grey+=1
    elif colors=="Black":
        black+=1
color_dict={"fur_color":["red","grey","black"],"count":[red,grey,black]}
color_data=pandas.DataFrame(color_dict)
color_data.to_csv("count_color")
print(color_data)
