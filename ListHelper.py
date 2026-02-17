

class ListHelper:
    @classmethod
    def greatest_frequency(cls,my_list: list):
       my_val = {}
       for num in my_list:
           if not num in my_val.keys():
               my_val[num] = 1
           else:
               my_val[num] +=1
       max_value = max(my_val.items(), key = lambda item: item[1])
       return max_value[0]

    @classmethod
    def doubles(cls, my_list: list):
        my_val = {}
        for num in my_list:
            if not num in my_val.keys():
                my_val[num] = 1
            else:
                my_val[num] += 1
        doubles= {key: value for key, value in my_val.items() if value > 1}
        return len(doubles)



if __name__ == "__main__":
    numbers = [1, 1, 2, 1, 3, 3, 4, 5, 5, 5, 6, 5, 5, 5]
    print(ListHelper.greatest_frequency(numbers))
    print(ListHelper.doubles(numbers))