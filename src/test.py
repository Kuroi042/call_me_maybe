from input_loader import load_json


prompt =  load_json('../data/input_function/function_calling_tests.json')
total =0


for i in prompt:
    total+=len(i[])
    print(i)
print(total)