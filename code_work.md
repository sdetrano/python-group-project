# hello this is the code
### copy paste this into pycharm to see if it works
#### i love you


# ok code for real:

officer_count = 910

star_count = [1, 5]

district = [1, 5]

time_start = "8:00 A.M."

__

print(" ")

print("Today is January 1st, 2026")

print("There are 910 officers on duty.")

__

disorderly_conduct = 1

narcotics = 2

family_domestic = 3

assault = 4

property_crimes = 5

__

input("input 1-5 for type of crime: ")

input("star count: ")


star1 = 1

star2 = 2

star3 = 3

star4 = 4

star5 = 5

__

input("input district: ")

district1 = 1

district2 = 2

district3 = 3

district4 = 4

district5 = 5


file_name = "baltimore_crime_2025.csv"
with open(file_name) as file_pointer:
    file_content = file_pointer.read()


target_month = input("Enter month (Ex, 04, 08): ")
target_day = input("Enter day (Ex, 07, 12): ")
target_date = "2025-" + target_month + "-" + target_day

crime_dictionary = {}
crimes = file_content.split("\n")

crime_count = 0
for crime_index, crime_value in enumerate(crimes):

    date_start = crime_value.find(",")
    date_end = crime_value.find(",", date_start + 1)
    crime_date = crime_value[date_start + 1:date_end].strip()

    if crime_date[:10] == target_date:


        type_start = crime_value.find(",", date_end + 1)
        type_end = crime_value.find(",", type_start + 1)
        crime_type = crime_value[type_start + 1 : type_end].strip()

        comma_5 = crime_value.find(",", type_end + 1)
        comma_6 = crime_value.find(",", comma_5 + 1)
        comma_7 = crime_value.find(",", comma_6 + 1)
        comma_8 = crime_value.find(",", comma_7 + 1)
        comma_9 = crime_value.find(",", comma_8 + 1)
        comma_10 = crime_value.find(",", comma_9 + 1)
        comma_11 = crime_value.find(",", comma_10 + 1)
        comma_12 = crime_value.find(",", comma_11 + 1)
        comma_13 = crime_value.find(",", comma_12 + 1)
        location_start = crime_value.find(",", comma_13 + 1)
        location_end = crime_value.find(",", location_start + 1)
        crime_location = crime_value[location_start + 1: location_end].strip()


        print(crime_date, "|", crime_type, "|", crime_location)
        crime_count = crime_count + 1
        print(crime_count)



#    CRIME TYPES
# 1 Star - Larceny
# 2 Star - Robbery
# 3 Star - Common Assault
# 4 Star - Agg. Assault
# 5 Star - Homicide

#    DISTRICTS
# 1 - Central
# 2 - Eastern
# 3 - Northeast
# 4 - Northern
# 5 - Northwest
# 6 - Southeast
# 7 - Southern
# 8 - Southwest
# 9 - Western

