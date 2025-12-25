def is_leap(year):
    if year % 4 != 0:
        return False
    
    elif year % 4 == 0 and year % 100 == 0 and year % 400 != 0:
        return False
    
    elif year % 4 == 0 and year % 100 == 0 and year % 400 == 0:
        return True
    
    else:
        return True

year = int(input())
print(is_leap(year))