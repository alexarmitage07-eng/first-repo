import random

def random_entry(private_traded, time_periods):
    money_difference = 0

    # if more time periods than trades at some time periods there will be no change    
    if abs(private_traded) < time_periods:
        empty_order = True
        quanity_empty_order = time_periods - (private_traded)
    
    # if more trades than time peroids there will be 1 or more trades for any given time
    else:
        empty_order = False
        total_actions = private_traded

    # list where 1 is purchase and -1 is sell
    if empty_order == True:
        ordered_list = []
        for num in range(abs(private_traded)):
            ordered_list.append(1)
        for num in range(time_periods - abs(private_traded)):
            ordered_list.append(0)

    # for 1 or more actions per time period this determines amount of actions in order list
    if empty_order == False:
        ordered_list = []
        current_time_period = time_periods
        private_traded_left = abs(private_traded)
        for time in range(time_periods):
            if (private_traded_left % current_time_period) >= 1:
                current_trade_amount = (private_traded_left // current_time_period) + 1
                ordered_list.append(current_trade_amount)
                private_traded_left = private_traded_left - current_trade_amount
                current_time_period = current_time_period - 1
            else:
                current_trade_amount = private_traded_left // current_time_period
                ordered_list.append(current_trade_amount)
                private_traded_left = private_traded_left - current_trade_amount
                current_time_period = current_time_period - 1

    randomised_list = ordered_list
    random.shuffle(randomised_list)
    return randomised_list

