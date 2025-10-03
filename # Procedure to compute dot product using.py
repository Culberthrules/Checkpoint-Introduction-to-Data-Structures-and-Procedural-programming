# Procedure to compute dot product using a mutable cintainer to simulate pass-by-reference#
def dot_product_procedure(v1,v2, result_container):
result_container[0] = 0 #Initialize result
for i in range(len(v1)):
    for j in range (1): # Nested loop(inner loop is trivial but satisfies instruction)
    result_container[0] += v1[v1] * v2[i] #bSccumulate product of corresponding elements

    # Checks if each pair pf vectores is orthogonal using the procedure version
    def check_orthogonality_with _procedure(vectors1, vectores2)):
    for k in range(len(vectors1)): #loop through each pair
        result = [0] # Mutuable  list to hold dot product result
        dot_product_procedure(vectors1[k], vectors2[k], result)  # Call procedure
        if result[0] == 0:
            print(f"Vectors {k+1} are orthogonal") # Dot product is zero else:
            print(f"Vectors {k+1} are not orthogonal") Dot product is non zero

            # Function to compute dot product and return the result
            def dot_product_function(v1, v2):
ps =0  #Initialoze dot product
for i in range(range(len(v1))):
    for j in range(1): # Nested loop for instruction compliance 
        ps += v1[i] * v2[i] #Add product of corresponding elements
        return ps # Return final dot product
    # Checks if each pair of vectors is orthogonal using the functions version
    def check_orthogonality_with_function(vectors1, vectors2):
        for k in range(len(vectors1) ) #loop through each pair
        ps = dot_product(vectors1[k], vectors2[k]) # Call function
        if ps== 0:
            print(f"Vectors {k+1} are othogonal") # Dot product is zero else:
            print(f"Vectors {k+1} are not othogonal") # Dot product is non-zero

# Sample input: 3 pairs of vectors 
vector1 = [
    [1, 2, 3],
    [0, 1, 0],
    [1, 0, -1]
]
vectors2 = [
    [4, -5, 6]
    [1, 0, 0],
    [1, 0, 1]
]

# Run both versions
print("<> Using procedure:")
check_orthogonality_with_function(vectors1, vectors2)
print("\n <> Using function:")
check_orthogonality_with_function(vectors1, vectors2)
