from classes.customers import Customer, Video

class Customer_px(Customer):

    def __init__(self, id,
                 account_type,
                 first_name,
                 last_name,
                 current_video_rentals,
                 can_rent,
                 max_rent = 3
                 ):
        super().__init__(id,
                         account_type,
                         first_name,
                         last_name,
                         current_video_rentals)
        self.can_rent = can_rent
        self.max_rent = max_rent
        
        
class Customer_pf(Customer):

    def __init__(self, id,
                 account_type,
                 first_name,
                 last_name,
                 current_video_rentals):
        super().__init__(id,
                         account_type,
                         first_name,
                         last_name,
                         current_video_rentals)
class Customer_sx(Customer):

    def __init__(self, id,
                 account_type,
                 first_name,
                 last_name,
                 current_video_rentals):
        super().__init__(id,
                         account_type,
                         first_name,
                         last_name,
                         current_video_rentals)

class Customer_sf(Customer):

    def __init__(self, id,
                 account_type,
                 first_name,
                 last_name,
                 current_video_rentals):
        super().__init__(id,
                         account_type,
                         first_name,
                         last_name,
                         current_video_rentals)
