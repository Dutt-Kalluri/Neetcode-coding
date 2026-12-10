from typing import Dict, List

def get_dict_values(age_dict: Dict[str, int]) -> List[int]:
    age=[]
    for keys in age_dict.values():
        age.append(keys)
    return age


# do not modify below this line
print(get_dict_values({"Alice": 25, "Bob": 30, "Charlie": 35}))
print(get_dict_values({"Alice": 25, "Bob": 30, "Charlie": 35, "David": 40}))
