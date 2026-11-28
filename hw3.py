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


#function 3: takes in list of county objects and returns population of the specified education dictionary key
def population_by_education(counties: list, key: str) -> float:
    population_total = 0
    for county in counties:
        if key == "Bachelor's Degree or Higher":
            population_total += (county.population["2014 Population"] * county.education["Bachelor's Degree or Higher"] / 100)
        elif key == "High School or Higher":
            population_total += (county.population["2014 Population"] * county.education["High School or Higher"] / 100)
    return population_total


#===============================================================================================================