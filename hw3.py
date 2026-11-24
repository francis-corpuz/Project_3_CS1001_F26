#function 1: takes in the counties dataset list and returns the sum of 2014 populations for every county
def population_total(counties: list) -> int:
    population_sum = 0
    for county in counties:
        population_sum += county.population["2014 Population"]
    return population_sum

#===============================================================================================================


#function 2: takes in list of county objects and returns whose state attribute matches two-letter state abbreviation
def filter_by_state(counties: list, state: str) -> list:
    county_list = []
    for county in counties:
        if county.state == state:
            county_list.append(county)
    return county_list

#===============================================================================================================

