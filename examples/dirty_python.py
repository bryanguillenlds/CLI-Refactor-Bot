import json

def calc(l):
    t = 0
    for i in l:
        if i > 0:
            t = t + i * 1.08
    if t > 100:
        t = t * 0.9
    return t

def proc(d):
    r = []
    for x in d:
        if x["a"] == True and x["s"] != "inactive":
            n = x["fn"] + " " + x["ln"]
            e = x["em"]
            r.append({"name": n, "email": e, "total": calc(x["orders"])})
    f = open("output.json", "w")
    json.dump(r, f)
    f.close()
    return r

data = [
    {"fn": "John", "ln": "Doe", "em": "john@test.com", "a": True, "s": "active", "orders": [10, 20, -5, 30]},
    {"fn": "Jane", "ln": "Smith", "em": "jane@test.com", "a": False, "s": "inactive", "orders": [50, 60]},
    {"fn": "Bob", "ln": "Wilson", "em": "bob@test.com", "a": True, "s": "active", "orders": [200, 150]},
]

result = proc(data)
print(result)
