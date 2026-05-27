saved_username = None
saved_password = None

username = input("Enter your username : ")
password = input("Enter your password : ")

if(username == saved_username and password == saved_password):
    print("glad u're back! ")

else:
    print("something went wrong")

print(f"hey, {username} kindly choose a plan from below three !! " \
" basic just at 199₹ . " \
" ulitmate just at 299₹ . " \
" enthusiast just at 399₹ . ")

basic = 199
ulitmate = 299
enthusiast = 399

def basic_user(username, basic ):
    print(f"Dear,{username} you have choosen the {basic}₹ it includues hd quality, 1 device, 24*7 support : ")

def ultimate_user(username, ultimate):
    print(f"Dear,{username} you have choosen the {ulitmate}₹ it includues 2k quality, 3 device, Ultimate discount on rent movies, 24*7 support : ")

def enthusiast_user(username, enthusiast):
    print(f"Dear,{username} you have choosen the {enthusiast}₹ it includues 4k quality, 5 device, rent movies are free, better recomandtion engine, 24*7 support : ")

plan = int(input("choose a plan ammount : "))

if(plan == basic):
    basic_user(username, basic) 

elif(plan == ulitmate):
    ultimate_user(username, ulitmate)

elif(plan == enthusiast):
    enthusiast_user(username, enthusiast)

else:
    print("Kindly choose a plan!! ")

print('''This system is build by:
-Rudransh Goswami ''')