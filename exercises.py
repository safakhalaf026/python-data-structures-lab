def example_list_function():
  example_list = ['element1', 'element2', 'element3']
  for element in example_list:
      print(element)

example_list_function()

def manage_students():
   student_list= ['safa khalaf', 'marwa ali', 'salman hassan']
   first_student= student_list[1]
   last_student= student_list[2]
   return first_student, last_student
print('Exercise 1:', manage_students())

def combine_foods():
    food_tuple= ('tikka', 'indomi', 'burger')
    meal = ''
    for eachItem in food_tuple:
       meal = meal + ' ' + eachItem
    return meal  
print('Exercise 2:', combine_foods())

def slice_foods():
   food_tuple= ('tikka', 'indomi', 'burger')
   last_two_foods= food_tuple[1:]
   return last_two_foods
print('Exercise 3:', slice_foods())

def hometown_info():
    home_town = {
       'city': 'ras ruman', 
       'state' : 'the best',
       'population' : 1000000
    }
    return f'I was born in {home_town["city"]}, it is {home_town["state"]}, it has a population of {home_town["population"]}'
print('Exercise 4:', hometown_info())

def list_home_town_items():
    home_town = {
       'city': 'ras ruman', 
       'state' : 'the best',
       'population' : 1000000
    }
    home_town_items=[]
    for key, value in home_town.items():
       home_town_items.append(f'{key} = {value}')
    return home_town_items
print('Exercise 5:', list_home_town_items())