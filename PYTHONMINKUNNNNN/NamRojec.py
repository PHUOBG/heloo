from datetime import datetime

class User:

    def __init__(self, name, password):
        self.name = name
        self.password = password
    
    def _welcome(self):
        print("Welcome, {}".format(self.name))
    
    def _check_password(self, password):
        if(password == self.password):
            return True
        return False
    
class SubsribeUser(User):
    def __init__(self, name, password, dtime):
        self.dtime = dtime
        User.__init__(self, name, password)
    
    def __is_expired(self):
        current_datetime = datetime.now()
        return current_datetime > self.dtime
    
    def is_expired(self):
        return self.__is_expired()
    

s_user = SubsribeUser('lll', '1234', datetime(2021, 2, 1))

s_user._welcome()

print(s_user._check_password('123'))
print(s_user.is_expired())



