#function 1: takes in the counties dataset list and returns the sum of 2014 populations for every county
def population_total(counties: list) -> int:
    population_sum = 0
    for county in counties:
        population_sum += county.population["2014 Population"]
    return population_sum
