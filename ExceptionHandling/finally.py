
def prices():
    prices=[12,55,69.5]
    try:
        total=sum(prices)
    except: 
        print("Error") 
    else:
        print("Total: ",total)  
prices()

print("   def __books__()   ")
def __books__():
    books=['Harry potter','Dune','Emma']
    try:
        print(books[5])
    except IndexError:
        print("Out of Range")
    finally:
        print("Happy reading")
__books__()   

print(" ")
def books2():
    books=['Harry potter','Dune','Emma']
    
    try:
        choice=books[1]
        
    except IndexError:
           print("Out of range")
    
    else:
        print(f'{choice} is a great choice! ')
books2()               

print("\nProducts ")
def products():
    products=['ball','toy','paper']
    try:
        count=len(products)
    except:
        print("Error")
    else:
        print("Count of products: ",count)
products()        

print("\nPrices ")
def prices2():
    prices = [12, 55, 69.5]
    try :
        total = sum(prices)
    
    except:
        print("Error")
    
    else:
        print("Total:", total)
prices2()

def ValueErr():
    print("Rate from o to 10")
    rate=15
    if rate>10 and rate<0:
        raise ValueError
ValueErr()

def valueErrr2():
    price = 995
    if price > 500:
        raise ValueError("Hello reupsh ")

valueErrr2()


def valueerr3():
    year_born = 23
    try:
        if year_born != 4:
            raise ValueError("Year must have 4 digits")
    except ValueError as e:
        print(e)
valueerr3()


def rating():
    rating = 15
    try:
        if rating > 10 or rating < 0:
            raise ValueError("Rate from 0 to 10")
    except ValueError as e:
        print(e)
rating()


def check_temp():
    temp = -15
    try:
        if temp > 50 or temp < -10:
            raise ValueError("Invalid range")
    except ValueError as e:
        print(e)


check_temp()
def check_tempr(temp):
    if temp > 50 or temp < -10:
        raise ValueError("Invalid range")

# Call the function
check_tempr(-15)



def check_temp2(temp):
    try:
        if temp>50 or temp<-10:
            raise ValueError("Invalid Range: ")
        
        else:
            print("Temprature is withing range. ")
    except ValueError as e: 
        print(e)
        
#call this function
check_temp2(-15)


