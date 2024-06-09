# TODO здесь писать код


def new_zip_function(iter_obj_1, iter_obj_2):
    zip_f = ((iter_obj_1[i], iter_obj_2[i])
             for i in range(min(len(iter_obj_1), len(iter_obj_2))))
    return zip_f


text = 'abcde'
num_tpl = (10, 20, 30, 40)

union = new_zip_function(text, num_tpl)

print(union)
for i_union in union:
    print(i_union)
