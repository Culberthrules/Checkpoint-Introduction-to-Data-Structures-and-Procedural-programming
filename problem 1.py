def sum_of_distinct(arr1, arrr2):
    sum= 0

    #Check elements in arr1 not in arr2

    for i in range(len(arr1)):
        found= False
        for j in range(len(arr2)):
            if arr1[i] == arr2[j]:
                found = True
                break
            if not found:
                sum += arr1[i]

                # Check elements in arr2 not in arr1
                for i in range(len(arr2)):
                    found = False
                    for j in range(len(arr1)):
                        if arr2[i] ==arr1[j]:
                            found = True
                            break
                        if not found:
                            sum += arr2[i]
                            return sum 

                        # Example
                        set1 = [3,1,7,9]
                        set2 = [2,4,1,9,3]
                        print("Sum of distinct elements:",sum_of_distinct(set1, set2)) # Output: 13
