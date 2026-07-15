import os
import re
import json
import random
import string

# Define the set of real names found in the directory
REAL_NAMES = {
    "栗莫涵", "李昊", "徐一欣", "姜博伟", "罗泽恩", "熊锋", "郭俊杰", "方滕浩", 
    "任欣菡", "张杭铭", "姚一", "余因惠", "盛铭", "邹子屹", "丁洁婷", "沈展", 
    "余雨欣", "罗利利", "徐潇婷", "沈潇楠", "周锦泰", "邵周涛", "丁燕玲", "杨昊", 
    "王柳君", "王琼玉", "凌辰", "罗婷", "程思莹", "孙平辉", "郑亚东", "来汉捷", 
    "颜栋杰", "陆阳铭", "陶曼泽", "袁渡", "丁悦", "洪浩楠", "陈梁波", "戚祖宁", 
    "董寒烟", "沈彬", "任毅", "郑乾", "陈晓旖", "何雨轩", "杨奕淇"
}

def generate_random_string(length=8):
    """Generate a random alphanumeric string."""
    chars = string.ascii_letters + string.digits
    return "".join(random.choice(chars) for _ in range(length))

def main():
    directory = "/Users/lllzt/Temporary/agent/renamed_assets"
    
    # 1. Get all .jpg files
    files = [f for f in os.listdir(directory) if f.endswith(".jpg")]
    
    # 2. Extract base names (excluding extension)
    base_names = [os.path.splitext(f)[0] for f in files]
    
    # We will map each core name to its generated random string
    core_to_random = {}
    used_randoms = set()
    
    # 3. Create the mapping dictionary
    mapping = {}
    
    # Helper to parse core name and suffix (e.g. "丁悦_2" -> "丁悦", "_2")
    def parse_name(name):
        match = re.match(r"^(.+?)(_\d+)?$", name)
        if match:
            return match.group(1), match.group(2) or ""
        return name, ""

    # Sort the base names to process them deterministically (e.g. "丁悦" before "丁悦_2")
    # This ensures "丁悦" gets assigned a random string first, which "丁悦_2" then reuses.
    for name in sorted(base_names):
        core, suffix = parse_name(name)
        
        if core in REAL_NAMES:
            # If the core name hasn't been assigned a random string yet, generate one
            if core not in core_to_random:
                while True:
                    rand_str = generate_random_string(8)
                    if rand_str not in used_randoms:
                        used_randoms.add(rand_str)
                        core_to_random[core] = rand_str
                        break
            
            # Form the new base name
            new_name = core_to_random[core] + suffix
            mapping[name] = new_name
        else:
            # Not a real name, remains unchanged
            mapping[name] = name

    # 4. Perform the file renaming
    for orig_name in sorted(base_names):
        new_name = mapping[orig_name]
        if orig_name != new_name:
            old_path = os.path.join(directory, f"{orig_name}.jpg")
            new_path = os.path.join(directory, f"{new_name}.jpg")
            print(f"Renaming: {orig_name}.jpg -> {new_name}.jpg")
            os.rename(old_path, new_path)
        else:
            print(f"Keeping: {orig_name}.jpg")

    # 5. Save the mapping to mapping.json
    mapping_path = os.path.join(directory, "mapping.json")
    # Sort mapping keys alphabetically to make the JSON clean
    sorted_mapping = {k: mapping[k] for k in sorted(mapping.keys())}
    
    with open(mapping_path, "w", encoding="utf-8") as f:
        json.dump(sorted_mapping, f, ensure_ascii=False, indent=2)
    
    print(f"\nMapping successfully saved to {mapping_path}")

if __name__ == "__main__":
    main()
