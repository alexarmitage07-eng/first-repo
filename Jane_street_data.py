import random
import price_simulation as functions
import pandas as pd

if __name__ == "__main__":

    simulation_part_1 = functions.price_simulation(46000, 30, (30*1000/75)*1.25, 30*1000/75, 0, 2000, (30*1000/75)*0.25)

    price_1 = simulation_part_1[30]

    simulation_part_2 = functions.price_simulation(price_1, 10, 10*1000/75, 10*1000/75 + ((30*1000/75)*0.25), 30, 2000, -(30*1000/75)*0.25)

    price_2 = simulation_part_2[40]

    simulation_part_3 = functions.price_simulation(price_2, 35, 35*1000/75, 35*1000/75, 40, 2000, 0)

    combined_simulation = functions.merging_dictionary(simulation_part_1, simulation_part_2, simulation_part_3)

    print(combined_simulation[30])
    print(combined_simulation[40])
    print(combined_simulation[75])
    print(combined_simulation["money_difference"]*1000)



    df = pd.DataFrame([combined_simulation])
    df.to_csv("/Users/alexanderarmitage/Desktop/output3.csv", index=False)




''' 
modeling jane streets manipution on jan 17 2024 
daily volitility = yearly volitilty / sq(tradings days in a year) = 16%/sq(252) = 1%

arvg daily volume = 200
constant = 1 

impact = constant * daily volitlity * sq(ordersize / avrg daily volume)

stable market volume = avergae daily * time periods / time periods in a day
'''

