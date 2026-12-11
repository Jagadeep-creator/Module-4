class cse:
    def mech(self, r):
        area = 3.14 * r * r
        print("Area of circle:", area)

r = float(input("Enter the radius: "))
obj = cse()
obj.mech(r)
