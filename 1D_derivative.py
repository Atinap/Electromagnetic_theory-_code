def First_derivative(start,end):

    def my_func(x):
        return x**2 
    
    h = 0.0001 

    for x in range(start,end + 1):
        f_xplus_h = my_func(x+h)
        fx = my_func(x)

        x_prime = (f_xplus_h - fx)/h

        print(f"at x = {x},the derivative is {x_prime}")
              
First_derivative(1,5)




    
    

        


    
    

    

            






    
