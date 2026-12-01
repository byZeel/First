print("Hello world")
print('You can also type in this way, not in the way belove but its ok for nums')
print({12}, "print({Not This way})")

#* Hello world
#* You can also type in this way, not in the way belove but its ok for nums
#* {12} print({Not This way})

#! print({Not This way})

write = "Hello World"
print(write)
n = 10
print(n+10)


empty_dict = {}
a = {"one": 1, "two": 2, "three": 3}
print(a["one"])
print(a.keys())
# dict_keys(['one', 'two', 'three'])

print(a.values())
# dict_values([1, 2, 3])

a.update({"four": 4})
print(a.keys())
# dict_keys(['one', 'two', 'three', 'four'])

print(a['four'])
# 4

i= 10
j= 20.00
k= "Hello"
l= True
m= [1, 2, 3]
n= (1, 2, 3)
o= {1, 2, 3}
p= {"one": 1, "two": 2, "three": 3}
q= None
r= 10 + 20j
s= b"Hello"
t= bytearray(b"Hello")
u= memoryview(b"Hello")
v= range(10)
w= frozenset({1, 2, 3})
x= complex(10, 20)
y= lambda x: x + 10
z= iter([1, 2, 3])
a= slice(1, 10, 2)
b= property(lambda self: self._x)
c= type("MyClass", (object,), {"x": 10})
d= super()
e= object()
f= staticmethod(lambda x: x + 10)
g= classmethod(lambda cls: cls.__name__)
h= enumerate([1, 2, 3])
ai= zip([1, 2, 3], ["a", "b", "c"])
aj= reversed([1, 2, 3])
ak= all([True, True, False])
al= any([True, True, False])
am= divmod(10, 3)
an= pow(2, 3)

print(type(i)/n, type(j)/n, type(k)/n, type(l)/n, type(m)/n, type(n)/n, type(o)/n, type(p)/n, type(q)/n, type(r)/n, type(s)/n, type(t)/n, type(u)/n, type(v)/n, type(w)/n, type(x)/n, type(y)/n, type(z)/n, type(a)/n, type(b)/n, type(c)/n, type(i)/n, type(j)/n, type(f)/n, type(g)/n, type(h)/n )

class counter:
    def __init__(self):
        self.value = 1
    def count_up(self):
        self.value += 1
    def count_down(self):
        self.value -= 1

    def __str__(self):
        return f"count={self.value}"

count1 = counter()
count2 = counter()

count1.count_up()
count2.count_down()

print(count1, count2)

t = (1,2,3,4)

t += (5, 6)

print(t)

class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]


if __name__ == "__main__":
    solver = Solution()
    print(solver.twoSum([2, 7, 11, 15], 9))  # Output: [0, 1]
    print(solver.twoSum([3, 2, 4], 6))       # Output: [1, 2]

a = {1 : "a", 2 : "b", 3 : "c", 4 : "d" }
a = set((a))

print(a.value())
nums1 = [1,3]
nums2 = [2]
i = nums1+nums2
j = len(i)
a = 0.000000
float(a)
for k in range(j):
    a += i[k]

print(len(str(a)))

name = "John"
age = 23
print("%s is %d years old." % (name, age))

print("{} is {} years old.".format(name, age))

y=filter(lambda x: x > 5, [3, 4, 5, 6, 7])
print(set(y))

def add(x, y):
    print("x is %s, y is %s" %(x, y))
    return x + y
add(5, 6)           #x is 5, y is 6
print(add(5, 6))    # => x is 5, y is 6 
                    # 11

def add_with_return(a, b):
    return a + b

def add_with_print(a, b):
    print(a + b)

x = add_with_return(2, 3)  # x is 5
y = add_with_print(2, 3)   # Prints 5 on screen, but y is None

print("x:", x)  # Output: x: 5
print("y:", y)  # Output: y: None

a = 10
b = 20

a = a ^ b
b = a ^ b
a = a ^ b

print(a, b)  # Output: 20 10
