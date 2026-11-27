from classes.customers import Customer, Video

class Customer_px(Customer):
    
    def __init__(self, id,
                 account_type,
                 first_name,
                 last_name,
                 current_video_rentals=None,
                 max_rent = 3
                 ):
        super().__init__(id,
                         account_type,
                         first_name,
                         last_name,
                         current_video_rentals
                         )
        self.max_rent = max_rent
        
    def can_rent(self, video):
        return self._account_type == 'px' and len(self.current_video_rentals) < self.max_rent
            
            
class Customer_pf(Customer):

    def __init__(self, id,
                 account_type,
                 first_name,
                 last_name,
                 current_video_rentals=None,
                 max_rent = 3
                 ):
        super().__init__(id,
                         account_type,
                         first_name,
                         last_name,
                         current_video_rentals)
        self.max_rent = max_rent

    def can_rent(self, video):
        if video.rating == 'R':
            return False
        return len(self.current_video_rentals) < self.max_rent


class Customer_sx(Customer):

    def __init__(self, id,
                 account_type,
                 first_name,
                 last_name,
                 current_video_rentals=None,
                 max_rent = 1
                 ):
        super().__init__(id,
                         account_type,
                         first_name,
                         last_name,
                         current_video_rentals)
        self.max_rent = max_rent


class Customer_sf(Customer):

    def __init__(self, id,
                 account_type,
                 first_name,
                 last_name,
                 current_video_rentals=None,
                 max_rent = 1
                 ):
        super().__init__(id,
                         account_type,
                         first_name,
                         last_name,
                         current_video_rentals)
        self.max_rent = max_rent

    def can_rent(self, video):
        if video.rating == 'R':
            return False
        return len(self.current_video_rentals) < self.max_rent

