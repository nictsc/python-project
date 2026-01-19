#how to import a function from a file in another location
from weather import format_temperature
from weather import convert_date
from weather import convert_f_to_c
from weather import calculate_mean
from weather import load_data_from_csv
from weather import find_min
from weather import find_max
from datetime import datetime

#calling the format_temperature function
#output_temp = format_temperature(150)
#print(output_temp)

#output_date = convert_date("2007-07-21T07:00:00+08:00")
#print(output_date)

#output_temp_in_celcius = convert_f_to_c(64.4)
#print(type(output_temp_in_celcius))

#output_mean = calculate_mean([-51, -58, -59, -52, -52, -48, -47, -53])
#print(output_mean)

output_data = load_data_from_csv("tests/data/example_one.csv")
print(output_data)

#output_min = find_min([-10, -8, 2, -16, 4])
#print(output_min)

#output_max = find_max([49, 57, 56, 55, 53])
#print(output_max)