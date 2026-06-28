import random
import math
import random_entry

def price_simulation(item_price, time_periods, purchase_orders, sell_orders, time_of_simulation=0, average_daily_quanity=2000, private_traded=0):
    time_periods = int(time_periods)
    purchase_orders = int(purchase_orders)
    sell_orders = int(sell_orders)
    average_daily_quanity = int(average_daily_quanity)
    private_traded = int(private_traded)

    money_difference = 0

    # if more time periods than trades at some time periods there will be no change    
    if (purchase_orders + sell_orders) < time_periods:
        empty_order = True
        quanity_empty_order = time_periods - (purchase_orders + sell_orders)
    
    # if more trades than time peroids there will be 1 or more trades for any given time
    else:
        empty_order = False
        total_actions = purchase_orders + sell_orders

    # list where 1 is purchase and -1 is sell
    if empty_order == False:
        ordered_list = []
        for num in range(sell_orders):
            ordered_list.append(-1)
        for num in range(purchase_orders):
            ordered_list.append(1)

    # for less trades than time periods 0 represents no action
    if empty_order == True:
        ordered_list = []
        for num in range(sell_orders):
            ordered_list.append(-1)
        for num in range(quanity_empty_order):
            ordered_list.append(0)
        for num in range(purchase_orders):
            ordered_list.append(1)

    # for 1 or more actions per time period this determines amount of actions in order list
    if empty_order == False:
        amount_actions_ordered = []
        current_time_period = time_periods
        total_actions_left = total_actions
        for time in range(time_periods):
            if (total_actions_left % current_time_period) >= 1:
                current_action = (total_actions_left // current_time_period) + 1
                amount_actions_ordered.append(current_action)
                total_actions_left = total_actions_left - current_action
                current_time_period = current_time_period - 1
            else:
                current_action = total_actions_left // current_time_period
                amount_actions_ordered.append(current_action)
                total_actions_left = total_actions_left - current_action
                current_time_period = current_time_period - 1
    
    # for exactly 1 trade per time period list is just filled with 1's
    else:
        amount_actions_ordered = []
        for time in range(time_periods):
            amount_actions_ordered.append(1)

    # randomising the amount of actions at any given time 
    amount_actions_simulated = amount_actions_ordered
    random.shuffle(amount_actions_simulated) 

    # randomising the amount order of sell and purhase orders
    traded_list_simulated = ordered_list
    random.shuffle(traded_list_simulated)

    # price dictionary for simulation
    price_dictionary = {}
    price_dictionary[time_of_simulation] = item_price
    
    timestamp = 1
    order_number = 0
    current_item_price = item_price

    for quantity_actions in amount_actions_simulated:
        
        if quantity_actions == 0:
            price_dictionary[timestamp + time_of_simulation] = current_item_price
        
        else:
            total_difference = 0
            
            for actions in range(quantity_actions):
                total_difference = total_difference + traded_list_simulated[order_number]
                order_number += 1
            
            if total_difference < 0:
                current_item_price = current_item_price / (1 + trade_impact(current_item_price, total_difference, average_daily_quanity))
            
            if total_difference > 0:
                current_item_price = current_item_price * (1 + trade_impact(current_item_price, total_difference, average_daily_quanity))


            price_dictionary[timestamp + time_of_simulation] = current_item_price
        timestamp += 1
            
    
    list_of_private_trades = random_entry.random_entry(private_traded, time_periods)
    for nums in range(time_periods):
        if private_traded > 0:
            money_difference = money_difference - list_of_private_trades[nums] * price_dictionary[nums + time_of_simulation]
        if private_traded < 0:
            money_difference = money_difference + list_of_private_trades[nums] * price_dictionary[nums + time_of_simulation]
    
    price_dictionary["money_difference"] = money_difference
    
    return price_dictionary
  
    # print(amount_actions_ordered)
    # print(ordered_list)
    # print(len(ordered_list))

def trade_impact(current_item_price, total_difference, average_daily_quanity, stock_ticker="NIFTY_BANK"):
    if stock_ticker == "NIFTY_BANK":
        constant = 4
    else:
        constant = 1
    impact = constant * 0.01 * ((abs(total_difference) / average_daily_quanity) ** 0.5)
    return impact

def merging_dictionary(*args):
    new_dictionary = {}
    for arg in args:
        if "money_difference" in new_dictionary:
            arg["money_difference"] = arg["money_difference"] + new_dictionary["money_difference"]
        new_dictionary = new_dictionary | arg
    
    return new_dictionary


if __name__ == "__main__":
    purchase_orders = 1180
    sell_orders = 1000
    item_price = 100
    time_periods = 2000
    p = 1000
    time_of_simulation = 0
    average_daily_quanity = 2000
    private_traded = 180

    simulation1 = price_simulation(item_price, time_periods, purchase_orders, sell_orders, time_of_simulation, average_daily_quanity, private_traded)
    print(simulation1["money_difference"])
    print(simulation1[time_periods])

