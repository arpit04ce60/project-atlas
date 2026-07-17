from app.minitasks.stock_profile import myintro,stock_profile

def welcome():
    print("=" * 60)
    print("Project Atlas")
    print("AI Investment Research Platform")
    print("=" * 60)

def main():
    myintro()
    welcome()
    stock_profile()
     

if __name__=="__main__":
    main()
 
 