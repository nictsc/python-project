import csv
from datetime import datetime

DEGREE_SYMBOL = u"\N{DEGREE SIGN}C"


def format_temperature(temp):
    """Takes a temperature and returns it in string format with the degrees
        and Celcius symbols.

    Args:
        temp: A string representing a temperature.
    Returns:
        A string contain the temperature and "degrees Celcius."
    """
    return f"{temp}{DEGREE_SYMBOL}"

def convert_date(iso_string):
    """Converts and ISO formatted date into a human-readable format.

    Args:
        iso_string: An ISO date string.
    Returns:
        A date formatted like: Weekday Date Month Year e.g. Tuesday 06 July 2021
    """
    ## call the library then the method
    date = datetime.fromisoformat(iso_string)
    return f"{date.strftime("%A %d %B %Y")}"
    


def convert_f_to_c(temp_in_fahrenheit):
    """Converts a temperature from Fahrenheit to Celcius.

    Args:
        temp_in_fahrenheit: float representing a temperature.
    Returns:
        A float representing a temperature in degrees Celcius, rounded to 1 decimal place.
    """
    return round(((float(temp_in_fahrenheit) - 32) * 5 / 9), 1)


def calculate_mean(weather_data):
    """Calculates the mean value from a list of numbers.

    Args:
        weather_data: a list of numbers.
    Returns:
        A float representing the mean value.

    """
    total = 0
    float_list = []
    for i in weather_data:
        float_list.append(float(i)) ## convert existing elements to float, append them to float_list
        total = sum(float_list)

    return total/len(weather_data)


def load_data_from_csv(csv_file):
    """Reads a csv file and stores the data in a list.

    Args:
        csv_file: a string representing the file path to a csv file.
    Returns:
        A list of lists, where each sublist is a (non-empty) line in the csv file.
    """

    with open(csv_file) as the_file:
        to_read = csv.reader(the_file, delimiter=',')
       
        next(to_read) # skip header row
        
        list_of_lists = []
        for row in to_read:
            if not row: # check the row is blank. if it is blank, then continue
                continue
            
            list = []
            list.append(str(row[0]))
            list.append(int(row[1]))
            list.append(int(row[2]))
            # adding list to list_of_lists
            list_of_lists.append(list)
        return list_of_lists
        

def find_min(weather_data):
    """Calculates the minimum value in a list of numbers.

    Args:
        weather_data: A list of numbers.
    Returns:
        The minimum value and it's position in the list. (In case of multiple matches, return the index of the *last* example in the list.)
    """
    if (weather_data == []):
        return ()
    
    result_list = []

    # creating a list of floats
    for i in weather_data: 
        number = float(i)
        result_list.append(number)
    
    min_value = min(result_list)
    index_list = []

    for index, element in enumerate(result_list): # use enumerate to find the index
        if (element == min_value):
            index_list.append(index)
    
    ind = index_list[-1]

    return min_value, ind
    

def find_max(weather_data):
    """Calculates the maximum value in a list of numbers.

    Args:
        weather_data: A list of numbers.
    Returns:
        The maximum value and it's position in the list. (In case of multiple matches, return the index of the *last* example in the list.)
    """
    if (weather_data == []):
        return ()
    
    result_list = []

    # creating a list of floats
    for i in weather_data: 
        number = float(i)
        result_list.append(number)
    
    max_value = max(result_list)
    index_list = []

    for index, element in enumerate(result_list): # use enumerate to find the index
        if (element == max_value):
            index_list.append(index)
    
    ind = index_list[-1]

    return max_value, ind
    


def generate_summary(weather_data):
    """Outputs a summary for the given weather data.
  
    Args:
        weather_data: A list of lists, where each sublist represents a day of weather data.
    Returns:
        A string containing the summary information.
    """
   
    min_list = []
    max_list = []
    date_list= []

    # splitting weather data into lists of dates, min temperatures and max temperatures
    for i in weather_data:
        dates = convert_date(i[0])
        date_list.append(dates)
        min_temp = convert_f_to_c(i[1])
        min_list.append(min_temp)
        max_temp = convert_f_to_c(i[2])
        max_list.append(max_temp)

  
       
    number_of_days = len(date_list)
    
    # manipulating low temperatures
    lowest_temp_info = find_min(min_list) # returns tuple
    lowest_temp = lowest_temp_info[0]
    lowest_temp_index = lowest_temp_info[1]
    lowest_date_string = date_list[lowest_temp_index]
    average_low_temp = round(calculate_mean(min_list),1)
    formatted_low_temp = format_temperature(lowest_temp)
    formatted_average_low_temp = format_temperature(average_low_temp)
   
    # manipulating high temperatures
    highest_temp_info = find_max(max_list) # returns tuple
    highest_temp = highest_temp_info[0]
    highest_temp_index = highest_temp_info[1]
    highest_date_string = date_list[highest_temp_index]
    average_high_temp = round(calculate_mean(max_list),1)
    formatted_high_temp = format_temperature(highest_temp)
    formatted_average_high_temp = format_temperature(average_high_temp)


    final_result = f'''{number_of_days} Day Overview
  The lowest temperature will be {formatted_low_temp}, and will occur on {lowest_date_string}.
  The highest temperature will be {formatted_high_temp}, and will occur on {highest_date_string}.
  The average low this week is {formatted_average_low_temp}.
  The average high this week is {formatted_average_high_temp}.
'''
    return final_result


def generate_daily_summary(weather_data):
    """Outputs a daily summary for the given weather data.

    Args:
        weather_data: A list of lists, where each sublist represents a day of weather data.
    Returns:
        A string containing the summary information.
    """

    nested_formatted_row =[]
   
    for row in weather_data:
        # process data
        formatted_row =[] 
        date = convert_date(row[0])
        min_temp = format_temperature(convert_f_to_c(row[1]))
        max_temp  =  format_temperature(convert_f_to_c(row[2]))
        # chuck processed data into another list
        formatted_row.append(date)
        formatted_row.append(min_temp)
        formatted_row.append(max_temp)
        # chuck list into a list
        nested_formatted_row.append(formatted_row)  


    daily_summary = ''
    for formatted_row in nested_formatted_row:
        daily_summary += f'---- {formatted_row[0]} ----\n  Minimum Temperature: {formatted_row[1]}\n  Maximum Temperature: {formatted_row[2]}\n\n'
    return daily_summary