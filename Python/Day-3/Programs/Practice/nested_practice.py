def outer_function(name):

    def inner_function():
        print("Hello,", name)

    print("Welcome to the program!")
    inner_function()

outer_function("Sandeep")