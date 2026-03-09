import os
# Custom pseudorandom number generator with a random initial seed
class PRNG:
    def __init__(self, seed=None):
        # Use a truly random seed if no seed is provided
        if seed is None:
            seed = int.from_bytes(os.urandom(4), 'big')  # Generate a random 32-bit integer
        self.state = seed

    def randint(self, low, high):
        # Simple linear congruential generator (LCG)
        self.state = (1103515245 * self.state + 12345) % (2**31)
        return low + (self.state % (high - low + 1))

# Generate logistics dataset
def generate_logistics_dataset(num_warehouses=100, max_packages=1000, seed=None):
    """Generates a logistics dataset with a random or specified seed."""
    prng = PRNG(seed)  # Initialize PRNG with the seed or a random one
    data = []
    for i in range(1, num_warehouses + 1):
        warehouse_id = f"WH-{str(i).zfill(3)}"
        priority_level = prng.randint(1, 5)
        package_count = prng.randint(0, max_packages)
        data.append([warehouse_id, priority_level, package_count])
    return data

# Save dataset to a CSV file
def save_to_csv(data, file_name):
    """Saves the dataset to a CSV file."""
    with open(file_name, "w") as file:
        # Write the header
        file.write("Warehouse_ID,Priority_Level,Package_Count\n")
        # Write each row
        for row in data:
            file.write(",".join(map(str, row)) + "\n")


######### YOUR CODE GOES HERE ---  You should define here two_level_sorting and the 3 sorting functions

### Your three sorting functions should have global variable named as counter. So do not return it.
counter=0
def bubble_sort(array):
    global counter
    counter=0
    def bubble(array):
        global counter
        n = len(array)
        for i in range(n - 1):
            for j in range(n - 1 - i):#sort from the last to the previous element in each loop.
                counter += 1
                if array[j] > array[j + 1]:
                    array[j], array[j + 1] = array[j + 1], array[j]#if the element on the right is smaller than the element on the left,swap.
        return array
    return bubble(array)

def merge_sort(array):
    global counter
    counter = 0
    def merge_sort1(array):#enclose the counter in merge_sort1 function to use nonlocal
        local_counter = 0
        def merge(left, right):
            nonlocal local_counter
            result = []
            (i, j) = (0, 0)
            if len(left) == 1 and len(right) == 1:#if it is a list with two elements,check the elements which one is bigger.
                if left[0] > right[0]:
                    local_counter += 1
            elif len(left) == 1 and len(right) > 1:#if the list on the left has one element and the list on the right has more than one element,for each element on the right,compare with the element on the left.
                for val in right:
                    if val < left[0]:
                        local_counter += 1
            elif len(left) > 1 and len(right) > 1:#if both lists have more than one element,increment the counter by the number of elements of the list on the right,
                max_left = left[-1]#that is less than the largest element of the list on the left.
                for val in right:
                    if val < max_left:
                        local_counter += 1
            while i < len(left) and j < len(right):#compare the elements of the left and right lists and add the smaller one to the result.
                if left[i] <= right[j]:
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1
            result.extend(left[i:])
            result.extend(right[j:])
            return result
        if len(array) <= 1:#if list length is less or equal to one,return list and local_counter.
            return array, local_counter
        left, left_counter = merge_sort1(array[:len(array) // 2])
        right, right_counter = merge_sort1(array[len(array) // 2:])
        sorted_array = merge(left, right)
        local_counter += left_counter + right_counter
        return sorted_array, local_counter
    counter+=merge_sort1(array)[1]#increase the counter by the local counter.
    return merge_sort1(array)[0]#return the list

def quick_sort(array):
    global counter
    counter=0
    def quick(array):
        if len(array) <= 1:#if list length is less or equal to one,return list
            return array
        else:
            pivot = array[len(array) // 2]#select the middle element as a pivot.
            global counter
            counter+=1
            greater = []
            equal = []
            lesser = []
            for i in array:
                if i > pivot:
                    greater.append(i)
                elif i == pivot:
                    equal.append(i)
                elif i < pivot:
                    lesser.append(i)
            return quick(lesser) + equal + quick(greater)#return lesser list,pivot and greater list.
    return quick(array)

def two_level_sorting(sort_func,database):
    for row in database:
        for j in range(1,3):
            if isinstance(row[j],str):#if there is non_integer element in the list,convert it to an integer.
                row[j]=int(row[j])
    if not database:
        print("No dataset")#if there is empty input.
        return [],0,0
    if len(database)==1:
        print("Single element")#if there is single_element.
        return database,0,0
    array=[]
    package=[]
    warehouse=[]
    package_count=0
    for i in database:
        array.append(i[1])#array=priority level elements
    line = -1
    for j in list(set(sort_func(array))):#remove the same elements.
        line += 1
        for i in database:
            if j == i[1]:#add warehouse and package list elements according to the sorted list.
                package.append(i[2])
                warehouse.append(i[0])
    sorted_package_list = []
    package_list_number = -1
    for i in list(set(sort_func(array))):#remove the same elements.
        temp_list = []
        for j in sort_func(array):
            if j == i:
                package_list_number += 1
                temp_list.append(package[package_list_number])#for identical elements in the list,add the elements from package list to temp_list.
        if len(temp_list) > 1:
            sorted_package_list.extend(sort_func(temp_list))#sort temp_list and add it to sorted_package_list.
            package_count += counter
        else:
            sorted_package_list.extend(temp_list)#if the number of elements is one,add it to the list without sorting.
    new_warehouse=[]
    pr_and_pc=[]
    for j in range(len(array)):
        pr_and_pc.append([sort_func(array)[j],sorted_package_list[j]])#combine two lists into one list.
    for j in pr_and_pc:
        for m in range(len(array)):
            if database[m][1]==j[0] and database[m][2]==j[1]:#if the second and third elements of the database are equal to the elements of list pr_and_pc,add the first element of the database to the list.
                if database[m][0] not in new_warehouse:
                    new_warehouse.append(database[m][0])
    sorted_list = []
    for line in range(len(array)):
        sorted_list.append([new_warehouse[line], sort_func(array)[line], sorted_package_list[line]])

    return sorted_list, counter, package_count

#########

def write_output_file(
    bubble_sorted, merge_sorted, quick_sorted,
    bubble_sort_pl_iterations, merge_sort_pl_counter, quick_sort_pl_counter,
    bubble_sort_pc_iterations, merge_sort_pc_counter, quick_sort_pc_counter,
    merge_check, quick_check
):
    """Write sorted results and comparisons to the output file."""
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as file:
        file.write("=== Bubble Sorted Results ===\n")
        # file.write(bubble_sorted.to_string() + "\n\n")
        file.write("Warehouse_ID  Priority_Level  Package_Count\n")
        file.write("-" * 40 + "\n")
        for row in bubble_sorted:
            file.write(f"{row[0]:<12}  {row[1]:<14}  {row[2]:<13}\n")
        file.write("\n")
        file.write("=== Comparison Results ===\n")
        if merge_check:
            file.write("Merge and Bubble sorts are identical.\n")
        else:
            file.write("Merge and Bubble sorts differ.\n")
        
        if quick_check:
            file.write("Quick and Bubble sorts are identical.\n")
        else:
            file.write("Quick and Bubble sorts differ.\n")
        
        file.write("\n=== Sort Performance Metrics ===\n")
        file.write(f"Bubble priority sort iteration count: {bubble_sort_pl_iterations}\n")
        file.write(f"Merge priority sort n_of right array is smaller than left: {merge_sort_pl_counter}\n")
        file.write(f"Quick priority sort recursive step count: {quick_sort_pl_counter}\n\n")
        
        file.write(f"Bubble package count sort iteration count: {bubble_sort_pc_iterations}\n")
        file.write(f"Merge package count n_of right array is smaller than left: {merge_sort_pc_counter}\n")
        file.write(f"Quick package count sort recursive step count: {quick_sort_pc_counter}\n")
    
    print(f"Results written to {OUTPUT_FILE}")
    
if __name__ == "__main__":
    # File paths and dataset size
    # Specify paths for input and output file
    INPUT_FILE = "hw05input.csv"   # Path where the generated dataset will be saved
    OUTPUT_FILE = "hw05_output.txt"  # Path where the sorted results and metrics will be saved
    SIZE = 100  # Number of warehouses in the dataset

    # Generate the dataset
    dataset = generate_logistics_dataset(SIZE, max_packages=100)  # Generate a dataset with SIZE warehouses and max_packages packages

    # Save the generated dataset to the input file
    save_to_csv(dataset, INPUT_FILE)

    #print(two_level_sorting(bubble_sort, dataset))
    ###############################################################################################################
    # Perform sorting and counting operations
    # Sort using Bubble Sort and count iterations for Priority Level (_pl_) and Package Count (_pc_)
    bubble_sorted, bubble_sort_pl_iterations, bubble_sort_pc_iterations = two_level_sorting(bubble_sort, dataset)
    
    # Sort using Merge Sort and count recursive steps for Priority Level and Package Count
    merge_sorted, merge_sort_pl_counter, merge_sort_pc_counter = two_level_sorting(merge_sort, dataset)
    
    # Sort using Quick Sort and count recursive steps for Priority Level and Package Count
    quick_sorted, quick_sort_pl_counter, quick_sort_pc_counter = two_level_sorting(quick_sort, dataset)
    ###############################################################################################################
    
    
    # Comparisons
    # Check if Merge Sort results match Bubble Sort results
    merge_check = merge_sorted == bubble_sorted

    # Check if Quick Sort results match Bubble Sort results
    quick_check = quick_sorted == bubble_sorted

    # Write results and metrics to the output file
    write_output_file(
        bubble_sorted, merge_sorted, quick_sorted,
        bubble_sort_pl_iterations, merge_sort_pl_counter, quick_sort_pl_counter,
        bubble_sort_pc_iterations, merge_sort_pc_counter, quick_sort_pc_counter,
        merge_check, quick_check
    )


   
