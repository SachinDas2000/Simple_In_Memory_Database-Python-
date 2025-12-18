import time
class Database:
    def __init__(self):
        self.database={}
        self.Recycle_bin={}
        self.auto=1
    def coloumns(self,s_name,s_age,s_roll):
        student_name=s_name
        student_age=s_age
        student_roll=s_roll
        self.database["SI"]=[student_name,student_age,student_roll]
    def insert(self,name,age,roll):
        self.auto+=1
        self.database[self.auto]=[name,age,roll]
    def delete(self,key):
        if key in self.database:
            self.Recycle_bin[key]=self.database[key]
            del(self.database[key])
            print("Your data deleted")
            time.sleep(5.0)
            del(self.Recycle_bin[key])
            print("Now the data has been deleted from recycle_bin too")
    def update(self,key,val):
        if key in self.database:
            self.database[key]=val
    def select(self):
        return self.database
obj=Database()
obj.coloumns("student_name","student_age","student_roll")
obj.insert("Jay",29,101)
obj.insert("Sachin",25,100)
obj.insert("Mayur",25,100)
print(obj.select())
obj.update(2,["Aryan",23,100])
print(obj.select())
obj.delete(2)
print(obj.select())